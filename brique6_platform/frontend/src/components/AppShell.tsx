"use client";
import { useEffect, useState, useRef } from "react";
import { MotionConfig } from "framer-motion";
import {
  Blocks,
  MessageSquare,
  FolderCode,
  ChartColumn,
  ShieldCheck,
  Plus,
  Terminal,
  PanelLeft,
  Waypoints,
  ChevronRight,
  Trash2,
  Pencil,
  RotateCcw,
  Layers,
} from "lucide-react";
import {
  workspace,
  roles,
  type Role,
  type Page,
  type Session,
  type History,
  type Status,
  type Diff,
} from "../api";
import { ChatWorkspace } from "./ChatWorkspace";
import { Repository, type Target } from "./Repository";
import { Observatory } from "./Observatory";
const items = [
  { name: "Chat", icon: MessageSquare },
  { name: "Repository", icon: FolderCode },
  { name: "Evaluation", icon: ChartColumn },
  { name: "Security", icon: ShieldCheck },
] as const;
export function AppShell() {
  const [role, setRole] = useState<Role>("dev"),
    [status, setStatus] = useState<Status | null>(null),
    [attempt, setAttempt] = useState(0),
    [error, setError] = useState("");
  useEffect(() => {
    let active = true;
    const api = workspace("dev");
    api
      .identity()
      .then(() => api.status())
      .then((s) => active && setStatus(s))
      .catch((e) => active && setError(String(e)));
    return () => {
      active = false;
    };
  }, [attempt]);
  if (!status)
    return (
      <div className="boot">
        <Blocks />
        <h1>ILIACode</h1>
        <p>{error || "Connecting to your workspace…"}</p>
        {error && (
          <button
            onClick={() => {
              setError("");
              setAttempt((v) => v + 1);
            }}
          >
            Reconnect
          </button>
        )}
      </div>
    );
  return (
    <MotionConfig reducedMotion="user">
      <Shell key={role} role={role} setRole={setRole} status={status} />
    </MotionConfig>
  );
}
function Shell({
  role,
  setRole,
  status,
}: {
  role: Role;
  setRole: (r: Role) => void;
  status: Status;
}) {
  const [page, setPage] = useState<Page>("Chat"),
    [sessions, setSessions] = useState<Session[]>([]),
    [history, setHistory] = useState<History | null>(null),
    [target, setTarget] = useState<Target | null>(null),
    [error, setError] = useState(""),
    [busy, setBusy] = useState(false),
    [sidebar, setSidebar] = useState(false),
    [memory, setMemory] = useState(""),
    [loading, setLoading] = useState(true);
  const sequence = useRef(0);
  async function select(id: string) {
    const seq = ++sequence.current;
    setLoading(true);
    try {
      const h = await workspace(role, id).history();
      if (sequence.current === seq) {
        setHistory(h);
        setMemory(h.summary);
        setTarget(null);
        setSidebar(false);
      }
    } finally {
      if (sequence.current === seq) setLoading(false);
    }
  }
  async function load(create = false) {
    const api = workspace(role);
    let rows = await api.sessions();
    if (create || !rows.length) {
      const row = await api.create();
      rows = [row, ...rows];
    }
    setSessions(rows);
    await select(rows[0].id);
  }
  useEffect(() => {
    let active = true;
    const api = workspace(role);
    (async () => {
      let rows = await api.sessions();
      if (!active) return;
      if (!rows.length) rows = [await api.create()];
      if (active) {
        setSessions(rows);
        await select(rows[0].id);
      }
    })().catch((e) => active && setError(String(e)));
    return () => {
      active = false;
      sequence.current++;
    };
  }, [role]);
  function act(fn: () => Promise<void>) {
    setError("");
    void fn().catch((e) => setError(String(e)));
  }
  const api = workspace(role, history?.id);
  async function refresh() {
    const h = await api.history();
    setHistory(h);
    setMemory(h.summary);
  }
  function navigate(p: Page) {
    setPage(p);
    setSidebar(false);
  }
  function open(path: string, line: number, diff?: Diff) {
    setTarget({ path, line, diff });
    navigate("Repository");
  }
  const lock = busy || loading;
  return (
    <div className="shell">
      <aside className={"rail " + (sidebar ? "shown" : "")}>
        <div className="brand">
          <span>
            <Terminal size={21} />
          </span>
          ILIA<span>Code</span>
        </div>
        <div className="eyebrow">Workspace</div>
        <nav>
          {items.map((i) => (
            <button
              disabled={lock}
              className={page === i.name ? "active" : ""}
              key={i.name}
              onClick={() => navigate(i.name)}
            >
              <i.icon size={18} />
              {i.name}
            </button>
          ))}
        </nav>
        <div className="railbottom">
          <label>
            Academic demo role
            <select
              disabled={busy}
              aria-label="Workspace role"
              value={role}
              onChange={(e) => setRole(e.target.value as Role)}
            >
              {Object.entries(roles).map(([k, v]) => (
                <option key={k} value={k}>
                  {v}
                </option>
              ))}
            </select>
          </label>
          <small>Local role simulation</small>
        </div>
      </aside>
      <main>
        <header>
          <button
            className="mobile"
            aria-label="Toggle navigation"
            onClick={() => setSidebar(!sidebar)}
          >
            <PanelLeft size={18} />
          </button>
          <Layers size={15} />
          <span>Platform</span>
          <ChevronRight size={13} />
          <b>{page}</b>
          <span className="mode">
            <i />
            {status.mode === "mock"
              ? "Mock mode"
              : status.mode === "api_demo"
                ? "External API testing"
                : "Sovereign mode"}
          </span>
        </header>
        {error && (
          <div className="notice" role="alert">
            {error}
            <button onClick={() => act(() => load())}>Reload workspace</button>
          </div>
        )}
        {history && !loading ? (
          page === "Chat" ? (
            <ChatWorkspace
              key={history.id}
              history={history}
              status={status}
              role={role}
              refresh={refresh}
              busy={setBusy}
              open={open}
            />
          ) : page === "Repository" ? (
            <Repository
              editable={
                status.mode === "mock" && ["dev", "admin"].includes(role)
              }
              key={history.id}
              role={role}
              sid={history.id}
              target={target}
            />
          ) : (
            <Observatory key={page} page={page} role={role} status={status} />
          )
        ) : (
          <div className="content">Loading conversation…</div>
        )}
      </main>
      <aside className="context">
        <div className="context-head">
          <MessageSquare size={17} />
          <h2>Conversations</h2>
        </div>
        <button
          className="new"
          disabled={lock}
          onClick={() =>
            act(async () => {
              await load(true);
              navigate("Chat");
            })
          }
        >
          <Plus size={16} />
          New conversation
        </button>
        <div className="history">
          {sessions.map((s) => (
            <button
              disabled={lock}
              className={s.id === history?.id ? "chosen" : ""}
              key={s.id}
              onClick={() =>
                act(async () => {
                  await select(s.id);
                  navigate("Chat");
                })
              }
            >
              <MessageSquare size={14} />
              {s.title}
            </button>
          ))}
        </div>
        {history && (
          <div className="actions">
            <button
              disabled={lock}
              onClick={() =>
                act(async () => {
                  const title = window
                    .prompt("Conversation title", history.title)
                    ?.trim();
                  if (title) {
                    await api.rename(title);
                    setSessions(await api.sessions());
                    await refresh();
                  }
                })
              }
            >
              <Pencil size={13} />
              Rename
            </button>
            <button
              disabled={lock}
              onClick={() =>
                act(async () => {
                  if (
                    window.confirm("Delete this conversation and its history?")
                  ) {
                    await api.remove();
                    await load();
                  }
                })
              }
            >
              <Trash2 size={13} />
              Delete
            </button>
          </div>
        )}
        <div className="memory">
          <h2>
            <Waypoints size={17} /> Session memory
          </h2>
          <p>{memory || "No summary yet."}</p>
          <div className="actions">
            <button
              disabled={lock}
              onClick={() =>
                act(async () => setMemory((await api.memory()).resume))
              }
            >
              Refresh
            </button>
            <button
              disabled={lock || !memory}
              onClick={() =>
                act(async () => {
                  await api.reset();
                  setMemory("");
                })
              }
            >
              <RotateCcw size={13} />
              Reset
            </button>
          </div>
        </div>
        <div className="contextfoot">
          <ShieldCheck size={15} />
          {status.mode === "mock"
            ? "Local simulation"
            : status.mode === "api_demo"
              ? "Synthetic prompts only"
              : "B1–B5 pipeline"}
        </div>
      </aside>
    </div>
  );
}
