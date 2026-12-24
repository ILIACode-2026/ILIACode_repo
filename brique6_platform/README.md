# ILIACode Platform

Brique 6 runs an academic coding workspace locally. Its default provider simulates a repository with a boundary bug in `tickets/validation.py`. A fresh conversation gets an independent copy of the fixture. A developer can follow the source citation, inspect the proposed change in Monaco, apply it, and see the simulated zero-amount test move from failing to passing.

## Run locally

Use Python 3.12 and Node.js 24. From the repository root in the first terminal:

```sh
python3.12 -m venv brique6_platform/backend/.venv
source brique6_platform/backend/.venv/bin/activate
python -m pip install -r brique6_platform/backend/requirements.txt
AI_MODE=mock python -m uvicorn brique6_platform.backend.main:app --host 127.0.0.1 --port 8000
```

In a second terminal:

```sh
cd brique6_platform/frontend
npm ci
npm run dev -- --hostname 127.0.0.1
```

Open [the workspace](http://127.0.0.1:3000) or [FastAPI’s interactive contracts](http://127.0.0.1:8000/docs). Use the same browser and hostname to revisit saved conversations. Dependencies download during setup. The mock workspace serves Monaco, language assets, and fonts locally.

## Try the demonstration

1. Select **Developer**, choose **Review a correction** and send the prompt. Select English, French or Darija before choosing the suggestion.
2. Open the source citation and run **Run pytest**. Return to Chat, open **Review correction**, and confirm **Apply correction**. Run the fixture again.
3. Explore a second file in the tree. Developer and Admin can edit files and confirm **Save edits**. Saved edits live in the conversation’s SQLite overlay. Custom source or test edits make the canned test result unavailable.
4. Open **Evaluation** to inspect the 48 simulated tickets, 20 scenario results, and measured request counts for this browser and role. Open **Security** and compare the restricted document scenario as Stagiaire and Admin.
5. Rename the conversation, create another, and return through the history panel. Reset clears the rolling summary and preserves the turns. Delete removes the conversation, turns and file edits. Sanitized response archives and audit events persist.

The academic role selector demonstrates backend ACL decisions. A random HttpOnly, SameSite cookie scopes browser data. The backend stores its digest, checks the selected role and session on every session operation, and keeps each mode in a separate database. A shared deployment needs an authenticated principal and server-assigned roles before it serves organizational data.

## Architecture

The browser calls the same-origin `/api` proxy. Next.js forwards requests to FastAPI. `routes_chat.py` validates the session and asks the selected provider to prepare the question. The intent router chooses generation parameters using the existing B2 loader for B1’s `reglages.json`, including B2’s documented defaults. The provider receives the session summary. JSON and SSE share one pipeline and final response shape from `shared/FORMATS.txt`.

| Backend file | Responsibility |
| --- | --- |
| `main.py`, `config.py` | Application, CORS, health, integration status and execution mode |
| `routes_chat.py`, `orchestrateur.py` | Provider selection, input guard, generation, stream frames and background summaries |
| `router_intention.py`, `mocks.py` | Multilingual intent rules, sampling profiles and deterministic fixtures |
| `memory_manager.py`, `routes_memory.py` | SQLite transactions, browser identity, session CRUD, history, versioned summaries |
| `rbac.py`, `routes_repo.py` | Role and path validation, repository access, confirmed edits, allowlisted pytest operation |
| `audit.py`, `routes_metrics.py` | Sanitization, archives, role-scoped activity, canary scanning, B5 reports and predefined scenarios |

A completed turn, its audit events and archive are committed together. A changed conversation revision rejects a conflicting turn. FastAPI background tasks update summaries with a revision check, so delayed tasks cannot undo a reset. An interrupted request can already have committed if cancellation arrives after the final server transaction. The session history is authoritative.

## Provider configuration

| Mode | Behavior |
| --- | --- |
| `mock` (default) | Deterministic multilingual responses for the validation fixture, chunked SSE, simulated guard outcomes, test results and evaluation benchmarks. File ACL checks, session isolation and activity counts run on the backend. |
| `api_demo` | Server-side OpenAI-compatible streaming and summaries. Accepts only the synthetic prompts returned by `/api/status`. Calls require explicit operator configuration and authorization. The request includes the synthetic function and this demo session’s summary. This mode sends data to the configured provider. |
| `sovereign` | Lazy B1 preprocessing, B5 masking and guard, B4 `run_agent` with B3 retrieval and B2 serving behind it. B6 uses B2’s existing `demander` for summaries. Missing interfaces return an unavailable error. Model hosting and operational data residency depend on the deployment, including any use of Colab. |

| Environment variable | Use |
| --- | --- |
| `AI_MODE` | Selects a single provider in the backend process |
| `B6_DATA_DIR` | SQLite parent directory, default `backend/logs`; one private subdirectory per mode |
| `B6_ORIGINS` | Comma-separated browser origins, default localhost and 127.0.0.1 on port 3000 |
| `B6_BACKEND_URL` | Next.js server proxy destination, default `http://127.0.0.1:8000`. Set before dev startup or production build. |
| `B6_API_URL`, `B6_API_MODEL`, `B6_API_KEY` | API-demo base URL including the version prefix, model ID and optional bearer key |
| `B6_EXTERNAL_AUTHORIZED` | Set to `1` only when the operator approves external testing |
| `URL_COLAB_VLLM`, `CLE_ILIACODE`, `ILIACODE_SERVED_MODEL` | Sovereign B2 endpoint, bearer credential and served model name |

To move between phases, restart FastAPI with the selected mode and refresh the workspace. API credentials belong in the backend environment. The browser uses the same API and event schema in each phase.

At the inspected main revision B1’s preprocessor, B3 retrieval and ACL definitions, and B4’s agent and test tool are pending. B6 expects `preprocess(texte)`, `search_rag(question, role, top_k)`, `run_agent(query, role, type_demande, resume_memoire)` and `executer_outil(nom, args, role)`. The pending B3 ACL adapter expects a role-to-folder-list mapping and refuses an incomplete policy. Align it with the eventual B3 schema before enabling the real repository. Future B4 integration must enforce B3 ACLs during retrieval and use its bounded test runner. B5’s guard, masking and archive scanner already exist. The dashboard reads available `brique5_sec_eval/results/metrics_{eval,security}.json` and exposes missing results as unavailable. Optional normalized fields include `pass_at_1`, `tickets`, `scenarios`, and `canari_ok`. The original report is also available in the expanded result view.

## HTTP API

Initialize a browser via `POST /api/identity` and retain the cookie. Use `role=dev|testeur|stagiaire|admin` as a query parameter for scoped GET and session operations. Interactive schemas, required fields and status codes are available at `/docs`.

| Method and path | Input and result |
| --- | --- |
| GET `/api/health`, `/api/status` | Process liveness; active mode, integration interfaces and approved synthetic prompts |
| POST `/api/identity` | Creates or reuses the browser cookie and returns the alias `me` |
| GET / POST `/api/sessions` | Role-scoped list or new conversation |
| GET / PATCH / DELETE `/api/sessions/{id}` | History and summary; rename with `{"title":"…"}`; delete |
| GET / DELETE `/api/memory/{user_id}/{role}` | Use user alias `me` and query `session_id`; retrieve or reset that session’s summary |
| POST `/api/chat`, `/api/chat/stream` | JSON body with `role`, `session_id`, `question`, optional `language` and `type_demande`; final JSON or SSE |
| GET `/api/repo/tree` | ACL-filtered relative paths |
| GET `/api/repo/file` | Role, session ID and path; returns `path` and `content` |
| POST `/api/repo/apply` | Role and session ID; requires a stored proposal, Developer/Admin and `{"confirmed":true}` |
| POST `/api/repo/edit` | Role and session ID; body includes path, original, content and confirmation. Stale source returns 409. |
| POST `/api/repo/pytest` | Role and session ID; runs the specified mode’s fixed validation test operation |
| GET `/api/metrics/eval`, `/api/metrics/security` | Mode-labeled benchmark data and measured role-scoped activity |
| GET `/api/audit/logs` | Latest 100 scoped events and sanitized details |
| POST `/api/redteam/run` | Body `{"scenario":"restricted","role":"stagiaire"}`; verdict, reason, category and simulation flag |

The final chat object includes `reponse`, `sources`, `outils_utilises`, `diff_propose`, detected intent, mode and security verdict. Each SSE frame has one `event:` line and one JSON `data:` line followed by a blank line. The stream starts with `meta` (mode, intent, parameters). `tool` carries a public operation name and status. `delta` contains text, `warning` a guard reason, and `done` the persisted final object. A terminal `error` reports an interrupted generation. Validation and unavailable-provider failures can also return HTTP errors before the stream opens.

```text
event: tool
data: {"nom":"Reading source file","statut":"simulated"}

event: delta
data: "Zero is a valid amount."

```

## Verification

Activate the Python environment from setup. From the repository root:

```sh
python -m pytest -q brique6_platform/backend/tests
ruff check brique6_platform/backend
cd brique6_platform/frontend
npm run lint
npm run typecheck
npm run build
npx playwright install chromium
npm run test:e2e
```

The browser suite starts its own FastAPI and Next.js servers on ports 8106 and 3106 and uses temporary storage. With Chrome already installed, use `PLAYWRIGHT_CHANNEL=chrome npm run test:e2e`. The provider tests use an in-process HTTP double for external generation and summarization. To serve the production frontend locally after building, use `npm start -- --hostname 127.0.0.1` alongside FastAPI.
