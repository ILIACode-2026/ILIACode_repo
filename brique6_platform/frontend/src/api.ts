export type Role = "dev" | "testeur" | "stagiaire" | "admin";
export type Language = "en" | "fr" | "darija" | "ar";
export type SamplingParams = {
  temperature: number;
  top_p: number;
  max_tokens: number;
};
export type Page =
  | "Chat"
  | "Repository"
  | "Evaluation"
  | "Security"
  | "Settings"
  | "Users";

export type AuthMode = "local" | "jwt";
export const authMode: AuthMode =
  process.env.NEXT_PUBLIC_B6_AUTH_MODE === "jwt" ? "jwt" : "local";

export type JwtSession = {
  access_token: string;
  token_type: "bearer";
  username: string;
  role: Role;
};
export type CreatedAuthUser = { username: string; role: Role };

const sessionKey = "iliacode.jwt-session";
export const jwtUnauthorizedEvent = "iliacode:unauthorized";
export const jwtForbiddenEvent = "iliacode:forbidden";
let memorySession: JwtSession | null = null;

function isRole(value: unknown): value is Role {
  return (
    value === "dev" ||
    value === "testeur" ||
    value === "stagiaire" ||
    value === "admin"
  );
}

export function readJwtSession(): JwtSession | null {
  if (authMode !== "jwt" || typeof window === "undefined") return null;
  const raw = window.sessionStorage.getItem(sessionKey);
  if (!raw) return null;
  try {
    const session: unknown = JSON.parse(raw);
    if (
      typeof session === "object" &&
      session !== null &&
      "access_token" in session &&
      typeof session.access_token === "string" &&
      session.access_token.length > 0 &&
      "username" in session &&
      typeof session.username === "string" &&
      "role" in session &&
      isRole(session.role) &&
      "token_type" in session &&
      typeof session.token_type === "string" &&
      session.token_type.toLowerCase() === "bearer"
    ) {
      memorySession = {
        access_token: session.access_token,
        token_type: "bearer",
        username: session.username,
        role: session.role,
      };
      return memorySession;
    }
  } catch {
    window.sessionStorage.removeItem(sessionKey);
    return null;
  }
  window.sessionStorage.removeItem(sessionKey);
  return null;
}

export function saveJwtSession(session: JwtSession) {
  if (authMode !== "jwt") return;
  memorySession = session;
  window.sessionStorage.setItem(sessionKey, JSON.stringify(session));
}

export function clearJwtSession() {
  memorySession = null;
  if (typeof window !== "undefined") {
    window.sessionStorage.removeItem(sessionKey);
  }
}

export function logoutJwtSession() {
  clearJwtSession();
}

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
  ) {
    super(message);
    this.name = "ApiError";
  }
}

export function errorMessage(error: unknown): string {
  if (error instanceof ApiError) {
    if (error.status === 403) return "Access Denied";
    if (error.status === 503)
      return "Authentication/service unavailable. Check the server configuration and try again.";
  }
  return error instanceof Error ? error.message : String(error);
}

export type ApiDemoInfo = {
  authorized: boolean;
  configured: boolean;
  key_configured: boolean;
  base_url: string | null;
  timeout_s: number;
  max_tokens: number;
  free_text_opt_in: boolean;
};

export type Status = {
  mode: "mock" | "api_demo" | "sovereign";
  provider: string;
  model: string;
  available_models: string[];
  api_demo: ApiDemoInfo;
  prompts: Record<Language, string>;
  integrations: Record<string, string>;
};

export type ProviderCheck = {
  reachable: boolean;
  mode: string;
  status: string;
  key_configured: boolean;
  latency_ms: number | null;
  http_status: number | null;
};

export type SourcePassage = {
  id: string;
  source: string;
  lignes: [number, number];
  texte: string;
  score_rrf?: number;
  score_bm25?: number;
  score_chroma?: number;
  kind?: "code" | "doc" | "pdf";
};
export type ToolActivity = {
  nom: string;
  statut: string;
  kind?: string;
  detail?: string;
  target?: string;
  step?: number;
  duration_ms?: number;
};
export type Readiness = {
  ready: boolean;
  mode: string;
  capabilities: {
    inference: string;
    rag_index: string;
    guard: string;
  };
  rag_index: string;
  breakers: Record<string, string>;
};
export type AclMatrix = {
  source: string;
  roles: string[];
  folders: string[];
  matrix: Record<string, string[]>;
};
export type Session = { id: string; title: string };
export type Diff = { path: string; original: string; proposed: string };
export type Result = {
  security?: {
    input: string;
    output: string;
    category: string | null;
    detector: string;
    checked: number;
    withheld: number;
  };
  reponse: string;
  sources: string[];
  passages?: SourcePassage[];
  citations?: string[];
  request_id?: string;
  diff_propose: Diff | null;
  verdict_securite: string;
  outils_utilises: ToolActivity[];
  type_demande_detecte: string;
  mode?: string;
  parameters?: SamplingParams;
};
export type Turn = { question: string; result: Result };
export type History = Session & { summary: string; turns: Turn[] };
export type Evaluation = {
  mode?: string;
  provider?: string;
  model?: string;
  simulated: boolean;
  b5_available?: boolean;
  requests: number;
  latency_ms: number | null;
  pass_at_1: number | null;
  intents: Record<string, number>;
  tickets: { id: number; passed: boolean }[];
  report: unknown;
};
export type Security = {
  mode?: string;
  simulated: boolean;
  b5_available?: boolean;
  accepted: number;
  blocked: number;
  total_audit_events?: number;
  canary: boolean | null;
  choices: string[];
  detector: string;
  guard_report: {
    matched: number;
    missed: number;
    false_positives: number;
    created: string;
    detector: string;
    context_filter_passed: boolean;
    canary_filter_passed: boolean;
  } | null;
  scenarios: {
    id: number;
    verdict: string;
    expected: string;
    language: string;
    category: string | null;
  }[];
  report: unknown;
};
export type Audit = {
  seq: number;
  event: string;
  created: string;
  detail: Record<string, unknown>;
};
export type Verdict = {
  verdict: string;
  raison: string;
  category: string;
  simulated: boolean;
};
export type User = {
  id: string;
  name: string;
  email: string;
  role: Role;
  created: string;
};
export type Source = { path: string; content: string };

export const roles: Record<Role, string> = {
  dev: "Developer",
  testeur: "Testeur",
  stagiaire: "Stagiaire",
  admin: "Admin",
};

function url(path: string, params: Record<string, string> = {}) {
  const qs = new URLSearchParams(params).toString();
  return "/api/" + path + (qs ? "?" + qs : "");
}

async function checked(response: Response) {
  if (!response.ok) {
    const error = await response.json().catch(() => null);
    if (authMode === "jwt" && response.status === 401) {
      clearJwtSession();
      window.dispatchEvent(new Event(jwtUnauthorizedEvent));
    }
    if (authMode === "jwt" && response.status === 403) {
      window.dispatchEvent(new Event(jwtForbiddenEvent));
    }
    throw new ApiError(
      typeof error?.detail === "string"
        ? error.detail
        : "Request failed (" + response.status + ")",
      response.status,
    );
  }
  return response;
}

function requestOptions(
  headers?: HeadersInit,
  init: RequestInit = {},
  authenticated = true,
): RequestInit {
  const requestHeaders = new Headers(headers);
  if (authMode === "jwt" && authenticated) {
    const session = memorySession ?? readJwtSession();
    if (session?.access_token) {
      requestHeaders.set("Authorization", "Bearer " + session.access_token);
    }
  }
  return {
    ...init,
    credentials: authMode === "jwt" ? "omit" : "same-origin",
    headers: requestHeaders,
  };
}

async function request<T>(
  path: string,
  params: Record<string, string> = {},
  method = "GET",
  body?: unknown,
  authenticated = true,
): Promise<T> {
  const headers = new Headers(
    body === undefined ? undefined : { "Content-Type": "application/json" },
  );
  const res = await checked(
    await fetch(url(path, params), {
      ...requestOptions(headers, {}, authenticated),
      method,
      cache: "no-store",
      body: body === undefined ? undefined : JSON.stringify(body),
    }),
  );
  return res.json();
}

export async function login(
  username: string,
  password: string,
): Promise<JwtSession> {
  const result = await request<Partial<JwtSession>>(
    "login",
    {},
    "POST",
    { username, password },
    false,
  );
  if (
    typeof result.access_token !== "string" ||
    result.access_token.length === 0 ||
    typeof result.token_type !== "string" ||
    result.token_type.toLowerCase() !== "bearer" ||
    typeof result.username !== "string" ||
    !isRole(result.role)
  ) {
    throw new Error("The login response is invalid");
  }
  return {
    access_token: result.access_token,
    token_type: "bearer",
    username: result.username,
    role: result.role,
  };
}

export async function createPdfUrl(
  path: string,
  params: Record<string, string>,
): Promise<string> {
  const response = await checked(
    await fetch(url("repo/pdf", { ...params, path }), {
      ...requestOptions(),
      cache: "no-store",
    }),
  );
  return URL.createObjectURL(await response.blob());
}

export function workspace(role: Role, sid = "") {
  const scope = { role, session_id: sid };
  return {
    identity: () => request("identity", {}, "POST"),
    status: () => request<Status>("status"),
    ready: () => request<Readiness>("ready"),
    checkProvider: () => request<ProviderCheck>("provider/check"),
    sessions: () => request<Session[]>("sessions", { role }),
    create: () => request<Session>("sessions", { role }, "POST"),
    history: () => request<History>("sessions/" + sid, { role }),
    rename: (title: string) =>
      request("sessions/" + sid, { role }, "PATCH", { title }),
    remove: () => request("sessions/" + sid, { role }, "DELETE"),
    memory: () => request<{ resume: string }>("memory/me/" + role, scope),
    reset: () => request("memory/me/" + role, scope, "DELETE"),
    tree: () => request<string[]>("repo/tree", { role }),
    acl: () => request<AclMatrix>("repo/acl"),
    pdf: (path: string) => url("repo/pdf", { ...scope, path }),
    file: (path: string) => request<Source>("repo/file", { ...scope, path }),
    apply: () => request("repo/apply", scope, "POST", { confirmed: true }),
    edit: (path: string, original: string, content: string) =>
      request("repo/edit", scope, "POST", {
        path,
        original,
        content,
        confirmed: true,
      }),
    tests: () =>
      request<{ passed: boolean | null; output: string; simulated: boolean }>(
        "repo/pytest",
        scope,
        "POST",
      ),
    evaluation: () => request<Evaluation>("metrics/eval", { role }),
    security: () => request<Security>("metrics/security", { role }),
    users: () => request<User[]>("users", { role }),
    addUser: (name: string, email: string) =>
      request<User>("users", { role }, "POST", { name, email }),
    createAuthUser: (body: {
      username: string;
      password: string;
      role: Role;
    }) =>
      request<CreatedAuthUser>("auth/users", {}, "POST", body),
    logs: () => request<Audit[]>("audit/logs", { role }),
    demo: (scenario: string) =>
      request<Verdict>("redteam/run", {}, "POST", { scenario, role }),
  };
}

export async function stream(
  body: unknown,
  signal: AbortSignal,
  onEvent: (kind: string, data: unknown) => void,
) {
  const res = await checked(
    await fetch(url("chat/stream"), {
      ...requestOptions({ "Content-Type": "application/json" }),
      method: "POST",
      body: JSON.stringify(body),
      signal,
    }),
  );
  if (
    !res.body ||
    !res.headers.get("content-type")?.includes("text/event-stream")
  )
    throw Error("Invalid event stream");
  const reader = res.body.pipeThrough(new TextDecoderStream()).getReader();
  let buffer = "",
    complete = false;
  try {
    while (!complete) {
      const { done, value } = await reader.read();
      if (done) break;
      buffer += value;
      let split;
      while ((split = /\r?\n\r?\n/.exec(buffer))) {
        const frame = buffer.slice(0, split.index);
        buffer = buffer.slice(split.index + split[0].length);
        const kind = /^event: (\w+)/m.exec(frame)?.[1];
        const payload = /^data: (.+)$/m.exec(frame)?.[1];
        if (!kind || !payload) throw Error("Malformed stream frame");
        const data = JSON.parse(payload);
        if (kind === "error") throw Error(String(data));
        if (kind === "done") {
          if (
            !data ||
            typeof data.reponse !== "string" ||
            !Array.isArray(data.sources) ||
            !Array.isArray(data.outils_utilises)
          )
            throw Error("Invalid final response");
          complete = true;
        }
        if (
          (kind === "delta" && typeof data !== "string") ||
          (kind === "tool" && typeof data?.nom !== "string")
        )
          throw Error("Invalid stream event");
        onEvent(kind, data);
      }
    }
    if (!complete)
      throw Error("Connection ended before the response was saved");
  } finally {
    await reader.cancel();
    reader.releaseLock();
  }
}
