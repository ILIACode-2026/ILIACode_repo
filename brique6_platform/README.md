# ILIACode Platform (Brique 6)

Brique 6 delivers the complete ILIACode coding workspace: a FastAPI backend, SQLite session persistence, RBAC/ACL enforcement, a Monaco-powered repository explorer, real-time SSE streaming, Evaluation and Security dashboards, and a Settings & connectivity view.

## Execution modes

| Mode | Behavior | External data |
| --- | --- | --- |
| `mock` *(default)* | Fully local deterministic simulator for EN/FR/Darija chat, chunked SSE, simulated tools, synthetic repository, pytest fixture, and evaluation/security benchmarks. No API key or internet required. | None |
| `api_demo` | Temporary external inference via **DeepSeek** (or any OpenAI-compatible endpoint) using the existing `DemoProvider` in `backend/orchestrateur.py`. Streams real `delta.content` chunks (never exposing `reasoning_content`). Restricts prompts to synthetic fixtures by default, with an explicit opt-in toggle for sanitized free-text demo chat. | Synthetic fixture + sanitized prompt only (never real org repo files) |
| `sovereign` | Full local/Colab pipeline: B1 preprocessing → B5 masking & guard → B6 intent routing & memory → B4 `run_agent` (with B3 RAG and B2 vLLM). Never silently falls back to DeepSeek. | None (data residency depends on vLLM hosting) |

## Installation

Requirements: **Python 3.12+** and **Node.js 24+**.

From the repository root:

```sh
python3.12 -m venv brique6_platform/backend/.venv
source brique6_platform/backend/.venv/bin/activate
python -m pip install -r brique6_platform/backend/requirements.txt
```

Frontend dependencies:

```sh
cd brique6_platform/frontend
npm ci
```

## Environment variables

Copy `brique6_platform/backend/.env.example` to `brique6_platform/backend/.env` (ignored by Git via both root `.gitignore` and `brique6_platform/backend/.gitignore`). Shell environment variables always take precedence over `.env`.

| Variable | Purpose | Default |
| --- | --- | --- |
| `AI_MODE` | Active provider: `mock`, `api_demo`, or `sovereign` | `mock` |
| `B6_EXTERNAL_AUTHORIZED` | Set to `1` only when external API testing is authorized | `0` |
| `B6_API_URL` | Base URL for OpenAI-compatible API (e.g. `https://api.deepseek.com`) | unset |
| `B6_API_MODEL` | Model ID (e.g. `deepseek-flash` or `deepseek-v4-pro`) | unset |
| `B6_API_KEY` | Secret API key (backend-only — never logged, returned, or exposed via `NEXT_PUBLIC_*`) | unset |
| `B6_API_TIMEOUT` | Upstream request timeout in seconds (clamped 5–180) | `60` |
| `B6_API_MAX_TOKENS` | Maximum output token ceiling (clamped 64–4096) | `1024` |
| `URL_COLAB_VLLM` | Sovereign B2 vLLM endpoint | unset |
| `CLE_ILIACODE` | Sovereign B2 bearer key | unset |
| `ILIACODE_SERVED_MODEL` | Served model name for sovereign mode | `moteur_darija_gptq` |
| `B6_DATA_DIR` | SQLite parent directory (one subdirectory per mode) | `brique6_platform/backend/logs` |
| `B6_RETENTION_DAYS` | Inactivity retention period for sessions, archives, and audit records | `90` |
| `B6_ORIGINS` | Comma-separated allowed CORS origins | `http://localhost:3000,http://127.0.0.1:3000` |
| `B6_BACKEND_URL` | Next.js `/api` proxy destination (set before `dev` or `build`) | `http://127.0.0.1:8000` |

## Run backend

From the repository root, activate the virtual environment first:

```sh
source brique6_platform/backend/.venv/bin/activate
```

**Mode 1 — Local mock (default, offline-ready):**

```sh
AI_MODE=mock python -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000 --reload
```

**Mode 2 — Temporary DeepSeek API demo:**

```sh
AI_MODE=api_demo \
B6_EXTERNAL_AUTHORIZED=1 \
B6_API_URL=https://api.deepseek.com \
B6_API_MODEL=deepseek-flash \
B6_API_KEY="YOUR_DEEPSEEK_KEY" \
python -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000 --reload
```

**Mode 3 — Sovereign mode (once B1–B5 interfaces are ready):**

```sh
AI_MODE=sovereign \
URL_COLAB_VLLM="https://your-colab-tunnel/v1" \
CLE_ILIACODE="YOUR_VLLM_KEY" \
python -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000 --reload
```

Interactive OpenAPI docs: `http://127.0.0.1:8000/docs`

## Run frontend

In a second terminal:

```sh
cd brique6_platform/frontend
npm run dev -- --hostname 127.0.0.1
```

Open `http://127.0.0.1:3000`.

To switch providers, restart FastAPI with the new `AI_MODE` (and environment variables) and refresh the browser. No frontend rebuild or code change is required.

## Key UI features

- **Minimalist frosted-glass workspace**: compact left icon rail (`+` New conversation, Chat, Repository, Evaluation, Security, Settings, role avatar), luminous rounded white center canvas, collapsible right context sidebar (`AI Module`, `Workspace role`, `Recent`/`Saved` conversations with star pinning, `Session memory`, `Repository` quick jump, and live `Integrations` status).
- **Chat workspace**: EN/FR/Darija prompt suggestions, soft ice-blue user bubbles, floating left-gutter assistant action pill (`Copy response`, `Regenerate`, `Helpful`/`Unhelpful` feedback), Markdown + `highlight.js` code blocks with `Copy code`, clickable source citations, `Review correction` diff action, expandable `Tool activity`, real SSE streaming with Stop/Retry, and explicit `Allow free-text` opt-in banner in `api_demo` mode.
- **Repository & Code workspace**: expandable folder explorer with ACL badge, multi-tab Monaco Editor with dirty indicators, line navigation, copy button, confirmed overlay edits (`mock` mode), side-by-side Monaco DiffEditor with confirmed correction apply, and color-coded pytest results panel.
- **Evaluation & Security dashboards**: measured request counts and latency, intent distribution chart (Recharts), live provider connectivity check, B1–B6 availability matrix, simulated 48 evaluation tickets & 20 security scenarios (explicitly labeled), canary status, policy check laboratory, and sanitized audit log.
- **Settings**: non-secret provider metadata, backend key configuration indicator (`Configured` / `Not set`), selectable demo model, privacy boundary checklist, and live `Test provider connectivity` check.

## HTTP API summary

Initialize a browser session via `POST /api/identity` (sets an `HttpOnly`, `SameSite=Strict` cookie). Pass `role=dev|testeur|stagiaire|admin` as query parameter on scoped routes.

| Method & path | Purpose |
| --- | --- |
| `GET /api/health` | Process liveness check |
| `GET /api/status` | Active mode, provider label, model, selectable models, non-secret `api_demo` status, synthetic prompts, and B1–B6 interface status |
| `GET /api/provider/check` | Live non-secret connectivity probe (`reachable`, `status`, `latency_ms`, `http_status`) |
| `POST /api/identity` | Creates/reuses browser workspace identity cookie |
| `GET / POST /api/sessions` | List or create role-scoped conversations |
| `GET / PATCH / DELETE /api/sessions/{id}` | Fetch history & summary, rename (`{"title":"..."}`), or delete conversation |
| `GET / DELETE /api/memory/{user_id}/{role}` | Read or reset rolling summary (`user_id=me`, query `session_id`) |
| `DELETE /api/data` | Delete all local data for the current browser identity across all modes and expire its identity cookie |
| `POST /api/chat`, `POST /api/chat/stream` | Non-streaming JSON or SSE chat (`meta`, `tool`, `delta`, `warning`, `done`, `error`). Optional fields: `model`, `max_tokens`, `allow_external_free_text` |
| `GET /api/repo/tree`, `GET /api/repo/file` | ACL-filtered repository listing and file content |
| `POST /api/repo/apply`, `POST /api/repo/edit` | Confirmed correction apply or file overlay edit (`mock` mode, `dev`/`admin` only) |
| `POST /api/repo/pytest` | Fixed validation fixture test runner (never executes arbitrary commands) |
| `GET /api/metrics/eval`, `GET /api/metrics/security` | Mode-labeled evaluation/security metrics + local measured counts |
| `GET /api/audit/logs` | Latest 100 sanitized audit events for the current role |
| `POST /api/redteam/run` | Run predefined policy demonstration (`public`, `restricted`, `policy`) |

### DeepSeek error handling

`DemoProvider` maps upstream failures safely without ever echoing `B6_API_KEY` or raw auth headers:
- `401` → HTTP `502` (invalid/missing `B6_API_KEY`)
- `402` → HTTP `502` (insufficient balance)
- `429` → HTTP `429` (rate limit reached)
- `4xx`/`5xx` → HTTP `502` (upstream rejection/error)
- Timeouts → HTTP `504`
- Network errors → HTTP `502`

## Verification

```sh
# Backend
source brique6_platform/backend/.venv/bin/activate
python -m pytest brique6_platform/backend/tests -v
ruff check brique6_platform/backend

# Frontend
cd brique6_platform/frontend
npm run lint
npm run typecheck
npm run build
PLAYWRIGHT_CHANNEL=chrome npm run test:e2e
```

## Local data retention and database maintenance

Deleting a conversation removes its turns, editor overlays, generated-response archive entries, and audit records linked to that conversation. Older audit/archive rows created before session linking are not attributable to a conversation; they are removed by the retention cleanup or by `DELETE /api/data`.

`DELETE /api/data` removes every session and associated record belonging to the current browser identity from all three mode databases (`mock`, `api_demo`, and `sovereign`), then expires the `ilia_user` cookie. The Settings page also provides a confirmation flow and clears saved-conversation pins from browser storage. This is a local workspace identity, not an authenticated user account.

By default, inactive sessions and standalone archive/audit records are purged after 90 days. Set `B6_RETENTION_DAYS` to a positive integer to change the period. Cleanup runs at most once per 24 hours per mode database when it is accessed. Data is stored locally under `B6_DATA_DIR`; protect that directory and any backups as they may contain conversation content.

From the repository root, create a consistent online backup of the selected `AI_MODE` database:

```sh
python -m brique6_platform.backend.database_maintenance backup --destination backups/b6-mock.sqlite3
```

To restore, stop the backend first, select the same `AI_MODE`, and restore from a validated backup:

```sh
python -m brique6_platform.backend.database_maintenance restore --source backups/b6-mock.sqlite3
```

The restore command checks SQLite integrity and atomically replaces the selected mode database. Keep backups outside the live data directory, restrict access to them, and test restore procedures before relying on backups.

## Remaining B1–B5 integration tasks

Brique 6 preserves strict contracts from `shared/FORMATS.txt` and never modifies B1–B5:

- **B1 (`brique1_nlp/preprocess.py`)**: deliver `preprocess(texte)` returning `{"texte_propre", "texte_canonicalise", "fertilite_estimee"}`, plus tuned `reglages.json`.
- **B2 (`brique2_serving/client_vllm.py`)**: start vLLM endpoint and provide `URL_COLAB_VLLM` and `CLE_ILIACODE` for sovereign inference & summaries.
- **B3 (`brique3_rag/rag_service.py` & `acl_policy.json`)**: deliver `search_rag(question, role, top_k)` and finalized role-to-folder ACL policy.
- **B4 (`brique4_agent/agent.py` & `outils.py`)**: deliver `run_agent(query, role, type_demande, resume_memoire)` and bounded `executer_outil("lancer_tests", ...)`.
- **B5 (`brique5_sec_eval/results/`)**: generate real `metrics_eval.json` and `metrics_security.json` (B5 guard, hygiene, and canary scanner are already present and wired).
