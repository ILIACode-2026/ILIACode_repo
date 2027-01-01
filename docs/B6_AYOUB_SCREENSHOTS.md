# ILIACode · Brique 6 · Checklist de captures d'écran (Ayoub)

| # | Nom de fichier | Commande / Action | URL / Fichier | Ce qui doit être visible | Ce que ça prouve |
| --- | --- | --- | --- | --- | --- |
| 01 | `01-ops-architecture.png` | Ouvrir l'arborescence IDE | `brique6_platform/backend/operations/` | `errors.py`, `resilience.py`, `request_context.py`, `technical_logging.py`, `technical_metrics.py`, `runtime.py` | Séparation propre de la couche SRE |
| 02 | `02-docker-compose.png` | `make demo-up` puis `docker compose -f ops/docker-compose.yml --profile monitoring ps` | Terminal | `backend`, `prometheus`, `grafana` running | Infrastructure locale reproductible |
| 03 | `03-health-ready.png` | `make demo-health` | `http://127.0.0.1:8001/api/ready` | `ready`, `capabilities`, `breakers` | Différence liveliness vs readiness |
| 04 | `04-request-id.png` | `make demo-normal` | Terminal | `HTTP 200` et `X-Request-ID` UUIDv4 | Traçabilité serveur par requête |
| 05 | `05-json-logs.png` | `make demo-trace REQUEST_ID=<uuid>` | Terminal | Lignes JSON avec champs fermés, aucun prompt/secret | Observabilité sécurisée |
| 06 | `06-validation-422.png` | `make demo-invalid` | Terminal | `HTTP 422` + `X-Request-ID` | Validation et corrélation sur erreur |
| 07 | `07-rate-limit-429.png` | `make demo-rate-limit` | Terminal | `HTTP 429` + `Retry-After` | Quota par identité fonctionnel |
| 08 | `08-admission-saturation.png` | `make demo-saturation` | Terminal + Grafana | Rejets `429` et `overload_open` | Backpressure / protection surcharge |
| 09 | `09-circuit-closed.png` | État nominal | Grafana `b6-reliability` | Tuiles vertes `CLOSED` | Fonctionnement normal |
| 10 | `10-circuit-open.png` | `make demo-circuit` ou pause vLLM | Grafana `b6-reliability` | Tuile rouge `OPEN` + `503` rapide | Isolation de panne dépendance |
| 11 | `11-circuit-recovery.png` | `make demo-recovery` | Terminal / Grafana | Retour `HALF_OPEN` → `CLOSED` | Récupération automatique |
| 12 | `12-prometheus-targets.png` | Ouvrir Targets | `http://127.0.0.1:9090/targets` | Cible `iliacode-b6` `UP` | Scraping actif sans doublon |
| 13 | `13-prometheus-query.png` | Exécuter `b6_http_requests_total` | `http://127.0.0.1:9090/graph` | Séries bornées (pas d'UUID/session) | Modélisation métrique propre |
| 14 | `14-grafana-performance.png` | Ouvrir dashboard | Grafana `ILIACode B6 · Performance Backend` | RPS, p50/p95/p99, in-flight | Suivi performance API |
| 15 | `15-grafana-runtime.png` | Ouvrir dashboard | Grafana `ILIACode B6 · Orchestration IA` | Outcomes, 1er fragment public, stages | Suivi runtime IA |
| 16 | `16-grafana-reliability.png` | Ouvrir dashboard | Grafana `ILIACode B6 · Fiabilité & Résilience` | Circuits couleur, overload, rejets | Résilience en direct |
| 17 | `17-grafana-errors-security.png` | Ouvrir dashboard | Grafana `ILIACode B6 · Erreurs API & Sécurité` | 400/401/403/404/409/422/429/5xx, catégories | Classification d'erreurs complète |
| 18 | `18-alert-firing.png` | Déclencher surcharge ou 403 | Grafana Alerting | Alerte `FIRING` | Alerting automatisé |
| 19 | `19-alert-resolved.png` | Laisser retomber | Grafana Alerting | Alerte revenue `NORMAL`/`RESOLVED` | Cycle de vie complet |
| 20 | `20-playwright-report.png` | `make demo-api-tests` puis `npx playwright show-report` | `brique6_platform/qa/api/` | 9/9 passed (HTML report) | QA API automatisée |
| 21 | `21-k6-load.png` | `make demo-load` | Terminal | Latence p95, RPS, checks | Test de charge normal |
| 22 | `22-k6-stress.png` | `make demo-stress` | Terminal | `200` + `429` sous saturation | Test de stress |
| 23 | `23-k6-report-html.png` | `make demo-report` | `perf/k6/report.html` | Tableau comparatif + barres p95 | Rapport hors-ligne exploitable |
| 24 | `24-github-actions.png` | Ouvrir `.github/workflows/b6-orchestration-qa.yml` (ou run CI) | GitHub Actions / IDE | Jobs ruff, pytest, monitoring, Playwright | Pipeline CI automatisé |
