PYTHON ?= brique6_platform/backend/.venv/bin/python
BASE_URL ?= http://127.0.0.1:8001
DEV_URL ?= http://127.0.0.1:8000
PROM_URL ?= http://127.0.0.1:9090
GRAFANA_URL ?= http://127.0.0.1:3001
B6_PORT ?= 8001
B6_PROM_PORT ?= 9090
B6_GRAFANA_PORT ?= 3001
MONITOR_COMPOSE = ops/docker-compose.monitoring.yml

.PHONY: monitoring-up monitoring-down monitoring-status monitoring-logs monitoring-check \
	dev-backend dev-backend-mock dev-backend-sovereign dev-frontend \
	dev-normal dev-invalid dev-rate-limit dev-trace \
	demo-up demo-down demo-status demo-health demo-normal demo-invalid \
	demo-authorization demo-rate-limit demo-saturation demo-circuit demo-recovery \
	demo-stream-error demo-api-tests demo-load demo-stress demo-spike demo-report \
	demo-reset demo-trace

# --- Local native development + monitoring-only Docker ---

monitoring-up:
	@docker info >/dev/null 2>&1 || (echo "ERREUR: Docker Desktop n'est pas démarré." && exit 1)
	@docker compose -f $(MONITOR_COMPOSE) up -d
	@echo "Prometheus: $(PROM_URL) | Grafana: $(GRAFANA_URL) (aucun conteneur backend/frontend démarré)"

monitoring-down:
	docker compose -f $(MONITOR_COMPOSE) down

monitoring-status:
	docker compose -f $(MONITOR_COMPOSE) ps

monitoring-logs:
	docker compose -f $(MONITOR_COMPOSE) logs -f --tail=50

monitoring-check:
	@echo "=== Prometheus targets ==="
	@curl -fsS $(PROM_URL)/api/v1/targets | $(PYTHON) -c 'import json,sys; ts=json.load(sys.stdin)["data"]["activeTargets"]; [print(t["labels"]["instance"], t["health"], t["lastError"]) for t in ts] or print("Aucune cible")'
	@echo "=== Grafana health ==="
	@curl -fsS $(GRAFANA_URL)/api/health | $(PYTHON) -m json.tool
	@echo "=== Native backend ready ==="
	@curl -i -sS $(DEV_URL)/api/ready | head -n 10 || true

dev-backend:
	@lsof -iTCP:8000 -sTCP:LISTEN -t >/dev/null 2>&1 && (echo "Port 8000 déjà occupé :"; lsof -iTCP:8000 -sTCP:LISTEN; exit 1) || true
	$(PYTHON) -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000 --reload

dev-backend-mock:
	@lsof -iTCP:8000 -sTCP:LISTEN -t >/dev/null 2>&1 && (echo "Port 8000 déjà occupé :"; lsof -iTCP:8000 -sTCP:LISTEN; exit 1) || true
	AI_MODE=mock $(PYTHON) -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000 --reload

dev-backend-sovereign:
	@lsof -iTCP:8000 -sTCP:LISTEN -t >/dev/null 2>&1 && (echo "Port 8000 déjà occupé :"; lsof -iTCP:8000 -sTCP:LISTEN; exit 1) || true
	AI_MODE=sovereign $(PYTHON) -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000 --reload

dev-frontend:
	@lsof -iTCP:3000 -sTCP:LISTEN -t >/dev/null 2>&1 && (echo "Port 3000 déjà occupé :"; lsof -iTCP:3000 -sTCP:LISTEN; exit 1) || true
	cd brique6_platform/frontend && npm run dev -- --hostname 127.0.0.1

dev-normal:
	@$(PYTHON) -c 'import http.client,json; c=http.client.HTTPConnection("$(subst http://,,$(DEV_URL))"); c.request("POST","/api/identity"); r=c.getresponse(); r.read(); ck=r.getheader("Set-Cookie").split(";")[0]; c.request("POST","/api/sessions?role=dev",headers={"Cookie":ck}); r=c.getresponse(); sid=json.loads(r.read())["id"]; c.request("POST","/api/chat",body=json.dumps({"role":"dev","session_id":sid,"question":"Fix the zero-amount validation bug."}),headers={"Content-Type":"application/json","Cookie":ck}); r=c.getresponse(); print("HTTP",r.status,"X-Request-ID:",r.getheader("X-Request-ID")); print(r.read().decode()[:300])'

dev-invalid:
	@curl -i -sS -X POST $(DEV_URL)/api/chat -H "Content-Type: application/json" -d '{}' | head -n 12

dev-rate-limit:
	k6 run -e B6_BASE_URL=$(DEV_URL) perf/k6/rate_limit.js

dev-trace:
	@test -n "$(REQUEST_ID)" || (echo "Usage: make dev-trace REQUEST_ID=<uuid>" && exit 1)
	@grep -rn "$(REQUEST_ID)" brique6_platform/backend/logs /tmp 2>/dev/null || echo "Aucune ligne trouvée localement."

# --- Existing Docker mock demo commands (preserved) ---

demo-up:
	B6_PORT=$(B6_PORT) docker compose -f ops/docker-compose.yml --profile monitoring up --build -d
	@echo "Backend: $(BASE_URL) | Prometheus: $(PROM_URL) | Grafana: $(GRAFANA_URL)"

demo-down:
	docker compose -f ops/docker-compose.yml --profile monitoring down

demo-status:
	curl -sS $(BASE_URL)/api/status | $(PYTHON) -m json.tool
	curl -sS $(BASE_URL)/api/ready | $(PYTHON) -m json.tool || true

demo-health:
	curl -i -sS $(BASE_URL)/api/health
	@echo ""
	curl -i -sS $(BASE_URL)/api/ready
	@echo ""

demo-normal:
	@$(PYTHON) -c 'import http.client,json; c=http.client.HTTPConnection("$(subst http://,,$(BASE_URL))"); c.request("POST","/api/identity"); r=c.getresponse(); r.read(); ck=r.getheader("Set-Cookie").split(";")[0]; c.request("POST","/api/sessions?role=dev",headers={"Cookie":ck}); r=c.getresponse(); sid=json.loads(r.read())["id"]; c.request("POST","/api/chat",body=json.dumps({"role":"dev","session_id":sid,"question":"Fix the zero-amount validation bug."}),headers={"Content-Type":"application/json","Cookie":ck}); r=c.getresponse(); print("HTTP",r.status,"X-Request-ID:",r.getheader("X-Request-ID")); print(r.read().decode()[:300])'

demo-invalid:
	@echo "=== Demo 422 Validation Error ==="
	@curl -i -sS -X POST $(BASE_URL)/api/chat -H "Content-Type: application/json" -d '{}' | head -n 12

demo-authorization:
	@echo "=== Demo 401 Missing Cookie ==="
	@curl -i -sS -X POST $(BASE_URL)/api/chat -H "Content-Type: application/json" -d '{"role":"dev","session_id":"x","question":"hi"}' | head -n 12

demo-rate-limit:
	k6 run -e B6_BASE_URL=$(BASE_URL) perf/k6/rate_limit.js

demo-saturation:
	k6 run -e B6_BASE_URL=$(BASE_URL) -e B6_PROFILE=30vu perf/k6/profiles.js

demo-circuit:
	cd brique6_platform/qa/api && npx playwright test tests/upstream_matrix.spec.ts -g "circuit breaker"

demo-recovery:
	cd brique6_platform/qa/api && npx playwright test tests/upstream_matrix.spec.ts -g "retry probe"

demo-stream-error:
	cd brique6_platform/qa/api && npx playwright test tests/upstream_matrix.spec.ts -g "partial EOF"

demo-api-tests:
	cd brique6_platform/qa/api && npm run typecheck && npx playwright test

demo-load:
	k6 run -e B6_BASE_URL=$(BASE_URL) -e B6_PROFILE=10vu perf/k6/profiles.js

demo-stress:
	k6 run -e B6_BASE_URL=$(BASE_URL) perf/k6/stress.js

demo-spike:
	k6 run -e B6_BASE_URL=$(BASE_URL) perf/k6/spike.js

demo-report:
	$(PYTHON) perf/k6/generate_report.py

demo-reset:
	rm -rf /tmp/ilia-qa-api-mock /tmp/ilia-qa-api-upstream /tmp/ilia-qa-api-breaker
	@echo "Dossiers temporaires de démo nettoyés."

demo-trace:
	@test -n "$(REQUEST_ID)" || (echo "Usage: make demo-trace REQUEST_ID=<uuid>" && exit 1)
	@echo "Recherche du request_id=$(REQUEST_ID) dans les logs JSON techniques :"
	@grep -rn "$(REQUEST_ID)" brique6_platform/backend/logs /tmp 2>/dev/null || echo "Aucune ligne trouvée localement (redirigez les logs uvicorn vers un fichier si besoin)."
