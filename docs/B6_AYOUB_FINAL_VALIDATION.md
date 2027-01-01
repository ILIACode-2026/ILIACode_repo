# ILIACode · Brique 6 · Validation finale SRE (Ayoub)

Date : 2026-12-31 · Branche : `brique6_crypto`

| Fonctionnalité | Fichier | Commande de vérification | Résultat attendu | Résultat observé | Statut | Preuve |
| --- | --- | --- | --- | --- | --- | --- |
| Classification centralisée des erreurs | `backend/operations/errors.py` | `pytest backend/tests/test_sre.py` | Codes/catégories bornés, distinction 429 | Tous les tests passent | **PASS** | `59 passed, 3 skipped` |
| Rate limiting fenêtre glissante | `backend/operations/resilience.py` | `pytest backend/tests/test_sre.py` | 429 + `Retry-After`, éviction mémoire, circuit intact | Conforme (`retry_after >= 1`, circuit `closed`) | **PASS** | `test_rate_limiter_sliding_window_and_eviction`, `test_rate_limit_http_429_does_not_open_circuit` |
| Admission control + hystérésis | `backend/operations/resilience.py` | `pytest backend/tests/test_sre.py` | `0 <= LOW < HIGH <= MAX_ACTIVE` (24/21/16) | Validation et hystérésis vérifiées | **PASS** | `test_capacity_hysteresis_and_validation` |
| Circuit breaker & retry sûr | `backend/operations/resilience.py` | `pytest` + `playwright upstream_matrix` | `CLOSED→OPEN→HALF_OPEN→CLOSED`, retry sonde seul | Vérifié bout-en-bout | **PASS** | `test_orchestration.py`, `upstream_matrix.spec.ts` |
| Request ID & logs JSON fermés | `request_context.py`, `technical_logging.py` | `pytest test_orchestration.py` | UUIDv4 serveur, zéro fuite PII/secret | Conforme | **PASS** | `test_request_id_propagation_and_log_privacy` |
| Métriques Prometheus bornées | `technical_metrics.py` | `pytest` + `GET /metrics` | `b6_request_errors_total`, `b6_rate_limit_rejections_total`, etc. | Présentes, `/metrics` exclu | **PASS** | `test_breaker_fast_reject_and_readiness_and_metrics` |
| Lint backend | `brique6_platform/backend/` | `ruff check brique6_platform/backend` | 0 erreur | `All checks passed!` | **PASS** | Sortie ruff |
| 4 Dashboards Grafana JSON | `ops/grafana/dashboards/*.json` | Validation `json.loads` | 4 fichiers valides | 4/4 valides (10, 4, 5, 6 panels) | **PASS** | Sortie Python JSON |
| 9 Règles d'alerte Prometheus/Grafana | `ops/prometheus/alerts.yml`, `ops/grafana/provisioning/alerting/rules.yml` | Relecture / provisioning | 9 alertes distinctes (`Provider` et `Catalogue`) | Fichiers créés, runtime Docker non relancé ici | **NOT TESTED** | `docker` absent du PATH de cette session |
| Configs scraping séparées | `ops/prometheus/{prometheus,local,sovereign}.yml` | Inspection | 1 cible effective par config | Configs séparées sans doublon | **PASS** | Fichiers YAML |
| QA API Playwright (mock + upstream) | `brique6_platform/qa/api/` | `npm run typecheck && npx playwright test tests/mock_matrix.spec.ts tests/upstream_matrix.spec.ts` | 9/9 passés | `9 passed (16.1s)` | **PASS** | `brique6_platform/qa/api/playwright-report/` |
| Rapport k6 CSV + HTML | `perf/k6/generate_report.py` | `python perf/k6/generate_report.py` | CSV + HTML générés | 5 scénarios exportés (`report.csv`, `report.html`) | **PASS** | `perf/k6/report.html` |
| Tests live souverain B2/B3/B4 | `test_sovereign_retrieval.py`, `sovereign_live.spec.ts` | `ILIACODE_LIVE_TESTS=1` | Index RAG + vLLM requis | 3 skipped (volontaire, hors CI) | **BLOCKED** | Dépendance B2/B3 |
| Envoi email SMTP réel | `ops/grafana/provisioning/alerting/contact-points.yml` | Config env `GF_SMTP_*` | Email livré | Configuré par variables d'env uniquement (aucun secret commité) | **NOT TESTED** | Validation manuelle requise |
