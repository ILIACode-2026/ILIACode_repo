"use client";
import { useEffect, useState, useRef } from "react";
import { MotionConfig } from "framer-motion";
import {
  LayoutGrid,
  FolderCode,
  ChartColumn,
  ShieldCheck,
  Settings as SettingsIcon,
  Plus,
  Terminal,
  PanelLeft,
  ChevronRight,
  ChevronLeft,
  ChevronDown,
  Trash2,
  Pencil,
  RotateCcw,
  Waypoints,
  Star,
  Cpu,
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
import { Settings } from "./Settings";

const items = [
  { name: "Chat", icon: LayoutGrid },
  { name: "Repository", icon: FolderCode },
  { name: "Evaluation", icon: ChartColumn },
  { name: "Security", icon: ShieldCheck },
  { name: "Settings", icon: SettingsIcon },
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
        <div className="hero-icon">
          <Terminal size={26} />
        </div>
        <h1>ILIACode</h1>
        <p>{error || "Connecting to your workspace…"}</p>
        {error && (
          <button
            className="primary"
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
      <Shell
        key={role}
        role={role}
        setRole={setRole}
        status={status}
        onRefreshStatus={() =>
          workspace(role)
            .status()
            .then(setStatus)
            .catch(() => undefined)
        }
      />
    </MotionConfig>
  );
}

function readSaved(role: Role): string[] {
  if (typeof window === "undefined") return [];
  try {
    const raw = window.localStorage.getItem("iliacode.saved." + role);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed.filter((x) => typeof x === "string") : [];
  } catch {
    return [];
  }
}

function Shell({
  role,
  setRole,
  status,
  onRefreshStatus,
}: {
  role: Role;
  setRole: (r: Role) => void;
  status: Status;
  onRefreshStatus: () => void;
}) {
  const [page, setPage] = useState<Page>("Chat"),
    [sessions, setSessions] = useState<Session[]>([]),
    [history, setHistory] = useState<History | null>(null),
    [target, setTarget] = useState<Target | null>(null),
    [error, setError] = useState(""),
    [busy, setBusy] = useState(false),
    [sidebar, setSidebar] = useState(false),
    [contextOpen, setContextOpen] = useState(true),
    [memory, setMemory] = useState(""),
    [loading, setLoading] = useState(true),
    [histTab, setHistTab] = useState<"recent" | "saved">("recent"),
    [savedIds, setSavedIds] = useState<string[]>(() => readSaved(role)),
    [selectedModel, setSelectedModel] = useState(
      status.model || (status.mode === "api_demo" ? "deepseek-flash" : "mock-simulator"),
    );

  const availableModels =
    Array.isArray(status.available_models) && status.available_models.length > 0
      ? status.available_models
      : [selectedModel];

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

  function toggleSaved(id: string) {
    setSavedIds((prev) => {
      const next = prev.includes(id)
        ? prev.filter((x) => x !== id)
        : [id, ...prev];
      try {
        window.localStorage.setItem(
          "iliacode.saved." + role,
          JSON.stringify(next),
        );
      } catch {
        // Ignore storage quota errors
      }
      return next;
    });
  }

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
  const visibleSessions =
    histTab === "saved"
      ? sessions.filter((s) => savedIds.includes(s.id))
      : sessions;

  const modeClass =
    status.mode === "api_demo"
      ? "external"
      : status.mode === "sovereign"
        ? "sovereign"
        : "";
  const modeLabel =
    status.mode === "mock"
      ? "Local simulator"
      : status.mode === "api_demo"
        ? "External · DeepSeek"
        : "Sovereign";

  return (
    <div className={"shell" + (contextOpen ? "" : " context-closed")}>
      <aside className={"rail " + (sidebar ? "shown" : "")}>
        <button
          className="rail-new"
          title="New conversation"
          aria-label="New conversation"
          disabled={lock}
          onClick={() =>
            act(async () => {
              await load(true);
              navigate("Chat");
            })
          }
        >
          <Plus size={20} />
          <span className="nav-label" style={{ display: sidebar ? "inline" : "none" }}>
            New conversation
          </span>
        </button>

        <nav aria-label="Workspace navigation">
          {items.map((i) => (
            <button
              disabled={lock}
              title={i.name}
              aria-label={i.name}
              className={page === i.name ? "active" : ""}
              key={i.name}
              onClick={() => navigate(i.name)}
            >
              <i.icon size={19} />
              <span className="nav-label">{i.name}</span>
            </button>
          ))}
        </nav>

        <button
          className="rail-avatar"
          title={`Role: ${roles[role]} · Open Settings`}
          aria-label={`Current role ${roles[role]}`}
          onClick={() => navigate("Settings")}
        >
          {roles[role].slice(0, 2).toUpperCase()}
        </button>
      </aside>

      <main>
        <header>
          <div className="header-left">
            <button
              className="circle-btn mobile"
              aria-label="Toggle navigation"
              onClick={() => setSidebar(!sidebar)}
            >
              <PanelLeft size={17} />
            </button>
            <span className={"mode-pill " + modeClass}>{modeLabel}</span>
          </div>

          <div className="header-brand">
            <span className="brand-dots">
              <Terminal size={13} />
            </span>
            <span>
              ILIA<span style={{ fontWeight: 420, color: "var(--muted)" }}>Code</span>
            </span>
          </div>

          <div className="header-right">
            <button
              className="circle-btn desktop-only"
              aria-label={
                contextOpen ? "Collapse sidebar" : "Expand sidebar"
              }
              title={contextOpen ? "Collapse sidebar" : "Expand sidebar"}
              onClick={() => setContextOpen((v) => !v)}
            >
              {contextOpen ? (
                <ChevronRight size={16} />
              ) : (
                <ChevronLeft size={16} />
              )}
            </button>
          </div>
        </header>

        {error && (
          <div style={{ padding: "0 18px 8px" }}>
            <div className="notice" role="alert">
              <span>{error}</span>
              <button
                className="secondary"
                onClick={() => act(() => load())}
              >
                Reload workspace
              </button>
            </div>
          </div>
        )}

        {history && !loading ? (
          page === "Chat" ? (
            <ChatWorkspace
              key={history.id}
              history={history}
              status={status}
              role={role}
              selectedModel={selectedModel}
              refresh={refresh}
              busy={setBusy}
              open={open}
            />
          ) : page === "Repository" ? (
            <Repository
              editable={
                status.mode === "mock" && ["dev", "admin"].includes(role)
              }
              mode={status.mode}
              key={history.id}
              role={role}
              sid={history.id}
              target={target}
            />
          ) : page === "Settings" ? (
            <Settings
              role={role}
              status={status}
              selectedModel={selectedModel}
              onSelectModel={setSelectedModel}
              onRefreshStatus={onRefreshStatus}
            />
          ) : (
            <Observatory key={page} page={page} role={role} status={status} />
          )
        ) : (
          <div className="content">Loading conversation…</div>
        )}
      </main>

      {contextOpen && (
        <aside className="context" aria-label="Workspace context">
          <div className="sidebar-section">
            <div className="sidebar-title">Model</div>
            <div className="module-select-wrap">
              <Cpu size={15} />
              <select
                aria-label="Active model"
                disabled={busy || availableModels.length <= 1}
                value={selectedModel}
                onChange={(e) => setSelectedModel(e.target.value)}
              >
                {availableModels.map((m) => (
                  <option key={m} value={m}>
                    {m}
                  </option>
                ))}
              </select>
              <ChevronDown size={14} className="caret" />
            </div>
            <div className="role-pill-row">
              <span>Role</span>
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
            </div>
          </div>

          <div className="sidebar-section">
            <div className="sidebar-title">Conversations</div>
            <div className="segmented" role="tablist" aria-label="Conversation filter">
              <button
                type="button"
                role="tab"
                aria-selected={histTab === "recent"}
                className={histTab === "recent" ? "active" : ""}
                onClick={() => setHistTab("recent")}
              >
                Recent
              </button>
              <button
                type="button"
                role="tab"
                aria-selected={histTab === "saved"}
                className={histTab === "saved" ? "active" : ""}
                onClick={() => setHistTab("saved")}
              >
                Saved
              </button>
            </div>

            <div className="history">
              {visibleSessions.length ? (
                visibleSessions.map((s) => {
                  const isSaved = savedIds.includes(s.id);
                  return (
                    <div
                      key={s.id}
                      className={
                        "history-row" + (s.id === history?.id ? " chosen" : "")
                      }
                    >
                      <button
                        disabled={lock}
                        className="hist-btn"
                        title={s.title}
                        onClick={() =>
                          act(async () => {
                            await select(s.id);
                            navigate("Chat");
                          })
                        }
                      >
                        {s.title}
                      </button>
                      <button
                        type="button"
                        className={"star-btn" + (isSaved ? " saved" : "")}
                        aria-label={isSaved ? "Unsave conversation" : "Save conversation"}
                        title={isSaved ? "Remove from Saved" : "Save conversation"}
                        onClick={() => toggleSaved(s.id)}
                      >
                        <Star
                          size={13}
                          fill={isSaved ? "currentColor" : "none"}
                        />
                      </button>
                    </div>
                  );
                })
              ) : (
                <p style={{ fontSize: 12, padding: "6px 8px" }}>
                  No saved conversations yet. Star one to pin it here.
                </p>
              )}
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
                  <Pencil size={12} />
                  Rename
                </button>
                <button
                  disabled={lock}
                  onClick={() =>
                    act(async () => {
                      if (
                        window.confirm(
                          "Delete this conversation and its history?",
                        )
                      ) {
                        await api.remove();
                        await load();
                      }
                    })
                  }
                >
                  <Trash2 size={12} />
                  Delete
                </button>
              </div>
            )}
          </div>

          <div className="sidebar-section">
            <div className="sidebar-title">Workspace</div>

            <details className="collection" open>
              <summary>
                <Waypoints size={15} />
                Session memory
                <ChevronDown size={14} className="collection-chevron" />
              </summary>
              <div className="collection-body">
                <div className="memory-box">
                  {memory || "No summary yet."}
                </div>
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
                        await refresh();
                      })
                    }
                  >
                    <RotateCcw size={12} />
                    Reset
                  </button>
                </div>
              </div>
            </details>

            <details className="collection">
              <summary>
                <FolderCode size={15} />
                Repository
                <ChevronDown size={14} className="collection-chevron" />
              </summary>
              <div className="collection-body">
                <div className="kv-row">
                  <span>Fixture</span>
                  <b>{status.mode === "sovereign" ? "B3 depot" : "Synthetic"}</b>
                </div>
                <div className="kv-row">
                  <span>Primary file</span>
                  <b>tickets/validation.py</b>
                </div>
                <button
                  className="chip-btn"
                  style={{ width: "fit-content", marginTop: 4 }}
                  onClick={() => open("tickets/validation.py", 1)}
                >
                  Open in editor
                </button>
              </div>
            </details>

            <details className="collection">
              <summary>
                <Cpu size={15} />
                Integrations
                <ChevronDown size={14} className="collection-chevron" />
              </summary>
              <div className="collection-body">
                {Object.entries(status.integrations).map(([k, v]) => (
                  <div className="kv-row" key={k}>
                    <span>{k}</span>
                    <b>{v}</b>
                  </div>
                ))}
              </div>
            </details>
          </div>

          <div className="contextfoot">
            <ShieldCheck size={14} />
            {status.mode === "mock"
              ? "Local simulation · offline ready"
              : status.mode === "api_demo"
                ? "External API · no real org files"
                : "Sovereign B1–B5 pipeline"}
          </div>
        </aside>
      )}
    </div>
  );
}
