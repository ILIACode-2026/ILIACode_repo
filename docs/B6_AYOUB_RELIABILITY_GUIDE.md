# ILIACode · Brique 6 · Guide Fiabilité, Observabilité, QA API & Performance (Ayoub)

Ce guide couvre **exclusivement** le périmètre d'ingénierie fiabilité / SRE de la Brique 6 :
résilience, traçabilité, journalisation structurée, classification d'erreurs, Prometheus, Grafana, alertes, Playwright API QA, tests de charge k6 et infrastructure Docker/CI.

*(Hors périmètre : NLP B1, modèle B2, RAG B3, agent B4, logique métier RBAC/ACL, mémoire conversationnelle, routage d'intention et frontend.)*

---

## 1. Architecture de fiabilité

### Problème résolu
Protéger un backend FastAPI **1 worker** contre les pannes de dépendances (vLLM/DeepSeek), les pics de trafic et l'absence de visibilité opérationnelle, sans ajouter Redis, Kubernetes, Loki ni Tempo.

### Diagramme global

```mermaid
flowchart LR
  C["Client HTTP / SSE"] --> RC["RequestContext (UUIDv4, métriques HTTP)"]
  RC --> RL["RateLimiter (429 + Retry-After)"]
  RL --> CB["Circuit Breaker (CLOSED/OPEN/HALF_OPEN)"]
  CB --> AD["Admission Control (Semaphore + hystérésis)"]
  AD --> APP["Système testé (API + Orchestration)"]
  RC --> LOG["Logs JSON structurés"]
  RC --> MET["Prometheus /metrics"]
  MET --> GRAF["4 Dashboards Grafana + 9 Alertes"]
```

---

## 2. Traçabilité (`X-Request-ID`) et logs JSON

- **Fichiers** : `brique6_platform/backend/operations/request_context.py`, `brique6_platform/backend/operations/technical_logging.py`
- **Principe** : un UUIDv4 généré côté serveur avant la validation FastAPI, stocké dans `ContextVar`, retourné dans l'en-tête `X-Request-ID` (y compris sur `422`, `401`, `403`, `404`, `503` et SSE) et réinitialisé dans `finally`. Tout `X-Request-ID` entrant forgé est ignoré.
- **Champs JSON fermés** : `timestamp`, `level`, `request_id`, `event`, `stage`, `outcome`, `duration_ms`, `mode`, `provider`, `intent`, `method`, `route`, `status_code`, `category`, `error_code`.
- **Jamais journalisé** : prompt brut, code généré, source privée, cookie, `session_id`, token, clé API, exception brute.

```mermaid
sequenceDiagram
  participant C as Client
  participant M as RequestContext
  participant A as FastAPI / Provider
  C->>M: POST /api/chat (X-Request-ID forgé)
  M->>M: Génère UUIDv4 serveur + ContextVar
  M->>A: Appelle handler
  A-->>M: Réponse HTTP / SSE
  M-->>C: En-tête X-Request-ID: <uuid serveur>
  M->>M: reset ContextVar dans finally
```

**Commande** : `make demo-trace REQUEST_ID=<uuid>`

---

## 3. Classification centralisée des erreurs

- **Fichier** : `brique6_platform/backend/operations/errors.py`
- **Classes** : `ErrorClassification(category, error_code, level, counts_as_provider_failure)`
- **Distinction clé** : un flux SSE peut retourner **HTTP 200** tout en contenant une erreur applicative (`event: error`). Le transport HTTP et l'issue applicative (`b6_chat_outcomes_total`) sont comptés séparément.
- **Extrait réel** :

```python
if status_code == 429:
    if "rate limit" in lower and "upstream" not in lower and "external api" not in lower:
        return ErrorClassification("rate_limit", "rate_limit_exceeded", "WARNING")
    if "external api" in lower or "upstream" in lower:
        return ErrorClassification("upstream_rate_limit", "upstream_rate_limit", "WARNING")
    return ErrorClassification("admission", "admission_capacity_exceeded", "WARNING")
```

---

## 4. Rate Limiting (fenêtre glissante in-process)

- **Fichier** : `brique6_platform/backend/operations/resilience.py` (`RateLimiter`)
- **Configuration** : `B6_RATE_LIMIT_ENABLED=true`, `B6_RATE_LIMIT_REQUESTS=30`, `B6_RATE_LIMIT_WINDOW_SECONDS=60`
- **Règles** : budget partagé entre `/api/chat` et `/api/chat/stream` par identité résolue, horloge monotone, nettoyage des clés expirées et borne mémoire (`max_keys=4096`), réponse `HTTP 429` + en-tête `Retry-After`, compteur `b6_rate_limit_rejections_total`. **Ne fait jamais ouvrir le circuit breaker fournisseur.**

```mermaid
flowchart TD
  R["Requête identifiée"] --> E{"Clés expirées ?"}
  E -->|"Purge"| W["Fenêtre glissante monotone"]
  W -->|"count < 30"| OK["Autorisé (append timestamp)"]
  W -->|"count >= 30"| KO["HTTP 429 + Retry-After + RATE_LIMIT_REJECTED"]
```

**Commande** : `make demo-rate-limit`

---

## 5. Admission Control & Hystérésis

- **Fichier** : `brique6_platform/backend/operations/resilience.py` (`Capacity`)
- **Configuration** : `B6_MAX_ACTIVE=24` (75 % de `--max-num-seqs 32` de B2 vLLM), `B6_OVERLOAD_HIGH=21`, `B6_OVERLOAD_LOW=16`, `B6_ADMISSION_SECONDS=1`
- **Validation** : `0 <= LOW < HIGH <= MAX_ACTIVE`. Des valeurs cohérentes sont dérivées automatiquement si `B6_MAX_ACTIVE` change.

```mermaid
stateDiagram-v2
  [*] --> NORMAL
  NORMAL --> OVERLOAD: active >= B6_OVERLOAD_HIGH (21)
  OVERLOAD --> NORMAL: active <= B6_OVERLOAD_LOW (16)
```

**Distinction jury indispensable** :
- `RATE_LIMIT_REJECTED` (`429`) : un utilisateur dépasse son quota individuel.
- `ADMISSION_REJECTED` (`429`) : le serveur protège sa capacité globale contre la saturation.
- `PROVIDER_CIRCUIT_OPEN` (`503`) : le fournisseur IA est en panne (3 erreurs consécutives).

**Commande** : `make demo-saturation`

---

## 6. Circuit Breaker & Retry sûr

- **Fichier** : `brique6_platform/backend/operations/resilience.py` (`Circuit`, `retry_idempotent_read`)
- **Configuration** : `B6_CIRCUIT_THRESHOLD=3`, `B6_CIRCUIT_COOLDOWN=30`
- **Retry** : backoff exponentiel + jitter **uniquement** sur les lectures idempotentes sûres (`GET /models` de santé). Jamais de rejeu sur génération, outils, écritures ni SSE partiel.

```mermaid
stateDiagram-v2
  [*] --> CLOSED
  CLOSED --> OPEN: 3 échecs dépendance (502/503/504/timeout)
  OPEN --> HALF_OPEN: cooldown écoulé (1 seule sonde)
  HALF_OPEN --> CLOSED: sonde réussie
  HALF_OPEN --> OPEN: sonde échouée
```

**Commandes** : `make demo-circuit`, `make demo-recovery`, `make demo-stream-error`

---

## 7. Prometheus, Grafana & Alerting

- **Fichiers** : `brique6_platform/backend/operations/technical_metrics.py`, `ops/prometheus/`, `ops/grafana/`
- **Configs de scraping séparées (zéro double scraping)** :
  - `ops/prometheus/prometheus.yml` : backend Docker mock (`backend:8000`)
  - `ops/prometheus/local.yml` : backend local `uvicorn` (`host.docker.internal:8000`)
  - `ops/prometheus/sovereign.yml` : backend souverain
- **4 Dashboards Grafana** (datasource `uid: Prometheus`) :
  1. `b6-performance.json` — API Performance
  2. `b6-orchestration.json` — AI Runtime Monitoring
  3. `b6-reliability.json` — Resilience & Reliability (0=Vert, 1=Orange, 2=Rouge)
  4. `b6-errors-security.json` — API Errors & Security Monitoring
- **9 Alertes** (`ops/prometheus/alerts.yml` & `ops/grafana/provisioning/alerting/rules.yml`) :
  `B6InstanceDown`, `B6ProviderCircuitOpen`, `B6CatalogueCircuitOpen`, `B6AdmissionOverload`, `B6HighValidationErrors`, `B6HighAuthorizationFailures`, `B6HighServerErrorRate`, `B6HighApplicationFailureRate`, `B6HighTimeoutRate`.

```mermaid
flowchart LR
  B6["FastAPI /metrics"] -->|"scrape 5s"| P["Prometheus (9090)"]
  P -->|"PromQL"| G["Grafana (3001)"]
  P -->|"Évaluation règles"| A["Alertes"]
  G -->|"Contact point SMTP env"| M["Email (manuel / env local)"]
```

```mermaid
stateDiagram-v2
  [*] --> NORMAL
  NORMAL --> PENDING: condition vraie
  PENDING --> FIRING: durée 'for' atteinte
  FIRING --> RESOLVED: condition redevenue fausse
  PENDING --> NORMAL: retour rapide
```

---

## 8. QA API Playwright & Performance k6

### Playwright API (`brique6_platform/qa/api/`)

```mermaid
flowchart LR
  PW["Playwright Test (TS)"] -->|"fetch + ReadableStream SSE"| B6["FastAPI (8107/8108/8109)"]
  B6 -->|"api_demo"| MU["mock_upstream.ts (barrière, UTF-8, 502, EOF)"]
```

- `tests/mock_matrix.spec.ts` (IDs 01–23, 42–43, 45, 55)
- `tests/upstream_matrix.spec.ts` (IDs 22, 24–25, 28–36, 44, 46, 49–51)
- `tests/sovereign_live.spec.ts` (opt-in `ILIACODE_LIVE_TESTS=1`)

### k6 (`perf/k6/`)

```mermaid
flowchart LR
  K6["k6 (loopback + mock)"] -->|"smoke / load / stress / spike / rate_limit"| B6["FastAPI"]
  K6 -->|"summary-*.json"| GEN["generate_report.py"]
  GEN --> OUT["report.csv + report.html"]
```

- **Attention** : un **VU k6 ≠ batch GPU vLLM**. Les mesures locales k6 évaluent l'orchestration FastAPI, jamais la vitesse GPU.

---

## 9. Questions probables du professeur & limites connues

- *Pourquoi pas Redis ou plusieurs workers ?* → Périmètre 1 worker imposé ; état in-process simple, testable et suffisant pour une démo locale. En multi-worker, il faudrait un store partagé.
- *Différence entre `429` et `503` ?* → `429` = protection locale (rate limit ou admission) ; `503` = fournisseur indisponible (circuit ouvert).
- *Pourquoi le backend ne réessaie-t-il pas une génération SSE coupée ?* → Pour éviter la duplication de texte/outils et la facturation double.
- *Limites* : compteurs/circuits/rate-limiter non partagés entre réplicas ; annulation non préemptive d'un outil B4 synchrone ; métriques GPU/vLLM internes non observables par B6 ; envoi email réel dépendant des variables SMTP locales (`GF_SMTP_ENABLED`, `GF_SMTP_USER`, `GF_SMTP_PASSWORD`).
