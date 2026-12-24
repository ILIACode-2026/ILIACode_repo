export type Role = "dev" | "testeur" | "stagiaire" | "admin";
export type Language = "en" | "fr" | "darija";
export type Page =
  | "Chat"
  | "Repository"
  | "Evaluation"
  | "Security"
  | "Settings";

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

export type Session = { id: string; title: string };
export type Diff = { path: string; original: string; proposed: string };
export type Result = {
  reponse: string;
  sources: string[];
  diff_propose: Diff | null;
  verdict_securite: string;
  outils_utilises: { nom: string; statut: string }[];
  type_demande_detecte: string;
  mode?: string;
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
  scenarios: { id: number; verdict: string }[];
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
    throw Error(
      typeof error?.detail === "string"
        ? error.detail
        : "Request failed (" + response.status + ")",
    );
  }
  return response;
}

async function request<T>(
  path: string,
  params: Record<string, string> = {},
  method = "GET",
  body?: unknown,
): Promise<T> {
  const res = await checked(
    await fetch(url(path, params), {
      method,
      cache: "no-store",
      headers: body ? { "Content-Type": "application/json" } : undefined,
      body: body ? JSON.stringify(body) : undefined,
    }),
  );
  return res.json();
}

export function workspace(role: Role, sid = "") {
  const scope = { role, session_id: sid };
  return {
    identity: () => request("identity", {}, "POST"),
    deleteAllData: () => request<{ deleted: boolean }>("data", {}, "DELETE"),
    status: () => request<Status>("status"),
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
      method: "POST",
      headers: { "Content-Type": "application/json" },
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
