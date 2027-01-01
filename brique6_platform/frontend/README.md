# ILIACode frontend

The Next.js App Router serves a TypeScript workspace with a local Inter font, Tailwind CSS and Lucide icons. All browser requests go through the same-origin API proxy.

| File | Responsibility |
| --- | --- |
| `src/app/page.tsx`, `layout.tsx`, `globals.css` | Workspace entry, metadata, global styles and responsive layout |
| `src/components/AppShell.tsx` | Role selector, navigation, conversations and memory controls |
| `src/components/Login.tsx` | JWT login form; only rendered when JWT mode is enabled |
| `src/components/Users.tsx` | Local workspace user management and JWT admin account creation |
| `src/components/ChatWorkspace.tsx` | Streaming chat, Markdown, code highlighting, citations and cancellation |
| `src/components/Repository.tsx` | Explorer, tabs, Monaco editor and diff, confirmations and pytest output |
| `src/components/Observatory.tsx` | Recharts dashboard, security scenarios, B5 reports and audit records |
| `src/api.ts` | Typed API operations, HTTP errors and incremental SSE parsing |
| `scripts/monaco.mjs` | Copies the installed editor assets into the local static directory before dev and build |
| `tests/workspace.spec.ts` | Playwright journeys against the local frontend and API |

See the [B6 platform guide](../README.md) for setup, configuration, contracts and verification.

## Authentication modes

The frontend reads `NEXT_PUBLIC_B6_AUTH_MODE` at build time (and when starting
the development server). It defaults to `local`, which keeps the existing
cookie-backed workspace and manual role selector. Set it to `jwt` to show the
login screen and use server-issued roles:

```powershell
$env:NEXT_PUBLIC_B6_AUTH_MODE = "jwt"
npm run dev
```

JWT mode calls `POST /api/login` with `{ username, password }`, keeps the
returned Bearer token and identity in the browser session, and sends protected
requests with `Authorization: Bearer <token>` without sending cookies or
calling `/api/identity`. Logout clears the browser session. Use the Brique 6
backend's configured demo accounts and environment-provided credentials; this
frontend does not embed demo passwords or secrets.

The JWT admin page targets `POST /api/auth/users` with
`{ username, password, role }` and expects `201 { username, role }`. The current
backend `POST /api/users` is a separate local workspace-user API
(`{ name, email }`); JWT account provisioning at `/api/auth/users`, including
SQLite storage and password hashing, remains a separate backend follow-up.

HTTP `401` clears the JWT browser session and returns to Login, `403` displays
Access Denied without changing roles, and `503` displays a service/configuration
warning.

## Frontend checks

There is no `npm test` script. Run the frontend type check, lint, and production
build from this directory:

```powershell
npm run typecheck
npm run lint
npm run build
```

Run the existing local-mode Playwright suite (including the manual-role
regression) with:

```powershell
npm run test:e2e
```

Run the mocked JWT login, admin provisioning, `401`, `403`, `503`, and
cookie-free request checks with:

```powershell
$env:NEXT_PUBLIC_B6_AUTH_MODE = "jwt"
npm run test:e2e -- tests/auth.spec.ts
```

The account-creation E2E uses mocked `POST /api/auth/users`; full account
provisioning and the `stagiaire`-to-`403` backend authorization depend on the
separate backend follow-up. After it is available, manually verify that an
admin creates a user, the assigned user can log in with that role, a
`stagiaire` request for admin-only operations gets `403`, and `local` mode
continues to use the existing role selector and cookie-backed workspace.
