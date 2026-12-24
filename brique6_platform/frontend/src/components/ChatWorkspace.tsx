"use client";
import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import rehypeHighlight from "rehype-highlight";
import {
  ArrowUp,
  ArrowUpRight,
  Square,
  Copy,
  Check,
  Code2,
  RotateCcw,
  FileCode2,
  GitPullRequest,
  Terminal,
  BookOpen,
  ThumbsUp,
  ThumbsDown,
  ShieldAlert,
} from "lucide-react";
import {
  stream,
  type Role,
  type Language,
  type Status,
  type History,
  type Diff,
  type Result,
} from "../api";
import "highlight.js/styles/github-dark.css";

function Markdown({ text }: { text: string }) {
  return (
    <div className="markdown">
      <ReactMarkdown
        rehypePlugins={[rehypeHighlight]}
        components={{ pre: ({ children }) => <CodeBlock>{children}</CodeBlock> }}
      >
        {text}
      </ReactMarkdown>
    </div>
  );
}

function CodeBlock({ children }: { children: React.ReactNode }) {
  const ref = useRef<HTMLPreElement>(null);
  const [copied, setCopied] = useState(false);

  async function copy() {
    try {
      await navigator.clipboard.writeText(ref.current?.textContent || "");
      setCopied(true);
      setTimeout(() => setCopied(false), 1600);
    } catch {
      setCopied(false);
    }
  }

  return (
    <div className="codeblock">
      <div className="codeblock-head">
        <span>code</span>
        <button type="button" onClick={copy}>
          {copied ? <Check size={12} /> : <Copy size={12} />}
          {copied ? "Copied" : "Copy code"}
        </button>
      </div>
      <pre ref={ref}>{children}</pre>
    </div>
  );
}

type Props = {
  role: Role;
  history: History;
  status: Status;
  selectedModel: string;
  refresh: () => Promise<void>;
  open: (path: string, line: number, diff?: Diff) => void;
  busy: (v: boolean) => void;
};

export function ChatWorkspace({
  role,
  history,
  status,
  selectedModel,
  refresh,
  open,
  busy,
}: Props) {
  const [prompt, setPrompt] = useState(""),
    [lang, setLang] = useState<Language>("en"),
    [intent, setIntent] = useState(""),
    [live, setLive] = useState(""),
    [question, setQuestion] = useState(""),
    [events, setEvents] = useState<string[]>([]),
    [meta, setMeta] = useState<{ intent?: string; model?: string } | null>(null),
    [error, setError] = useState(""),
    [running, setRunning] = useState(false),
    [copiedIdx, setCopiedIdx] = useState<number | null>(null),
    [feedback, setFeedback] = useState<Record<number, "up" | "down" | undefined>>({});

  const controller = useRef<AbortController | null>(null),
    tail = useRef<HTMLDivElement>(null);

  const isExternal = status.mode === "api_demo";
  const [allowFreeText, setAllowFreeText] = useState(false);

  useEffect(() => () => controller.current?.abort(), []);
  useEffect(() => {
    tail.current?.scrollIntoView({ block: "nearest" });
  }, [live, history.turns.length]);

  async function send(q: string) {
    if (running || !q.trim()) return;
    const abort = new AbortController();
    controller.current = abort;
    setPrompt("");
    setQuestion(q);
    setEvents([]);
    setMeta(null);
    setError("");
    setLive("");
    setRunning(true);
    busy(true);
    try {
      await stream(
        {
          role,
          session_id: history.id,
          language: lang,
          type_demande: intent || null,
          question: q,
          model: isExternal ? selectedModel : undefined,
          allow_external_free_text: isExternal ? allowFreeText : false,
        },
        abort.signal,
        (kind, data) => {
          if (kind === "meta" && data && typeof data === "object") {
            const m = data as { intent?: string; model?: string };
            setMeta({ intent: m.intent, model: m.model });
          }
          if (kind === "delta") setLive((v) => v + data);
          if (kind === "tool")
            setEvents((v) => [...v, (data as { nom: string }).nom]);
          if (kind === "warning") setEvents((v) => [...v, String(data)]);
        },
      );
      await refresh();
      setQuestion("");
      setMeta(null);
    } catch (e) {
      setError(abort.signal.aborted ? "Generation stopped." : String(e));
      setPrompt(q);
    } finally {
      setRunning(false);
      busy(false);
    }
  }

  async function copyResponse(idx: number, text: string) {
    try {
      await navigator.clipboard.writeText(text);
      setCopiedIdx(idx);
      setTimeout(() => setCopiedIdx((c) => (c === idx ? null : c)), 1600);
    } catch {
      // Clipboard unavailable
    }
  }

  function answer(r: Result, idx: number, sourceQuestion: string) {
    const vote = feedback[idx];
    return (
      <div className="assistant-row">
        <div className="assistant-gutter">
          <div className="gutter-emblem" title="ILIACode">
            <Terminal size={16} />
          </div>
          <div className="gutter-pill">
            <button
              type="button"
              title="Copy response"
              aria-label="Copy response"
              onClick={() => copyResponse(idx, r.reponse)}
            >
              {copiedIdx === idx ? <Check size={14} /> : <Copy size={14} />}
            </button>
            <button
              type="button"
              title="Retry this prompt"
              aria-label="Regenerate response"
              disabled={running}
              onClick={() => send(sourceQuestion)}
            >
              <RotateCcw size={14} />
            </button>
            <button
              type="button"
              title="Helpful"
              aria-label="Mark response helpful"
              className={vote === "up" ? "liked" : ""}
              onClick={() =>
                setFeedback((f) => ({
                  ...f,
                  [idx]: vote === "up" ? undefined : "up",
                }))
              }
            >
              <ThumbsUp size={14} />
            </button>
            <button
              type="button"
              title="Needs improvement"
              aria-label="Mark response unhelpful"
              className={vote === "down" ? "disliked" : ""}
              onClick={() =>
                setFeedback((f) => ({
                  ...f,
                  [idx]: vote === "down" ? undefined : "down",
                }))
              }
            >
              <ThumbsDown size={14} />
            </button>
          </div>
        </div>

        <div className="assistant-card">
          <div className="byline">
            <span style={{ color: "var(--ink)" }}>ILIACode</span>
            <span className="badge accent">{r.type_demande_detecte}</span>
            {r.mode === "api_demo" && (
              <span className="badge warn">External API</span>
            )}
            {r.mode === "mock" && <span className="badge">Simulated</span>}
          </div>

          {r.verdict_securite === "BLOCKED" && (
            <div className="status-box danger" style={{ marginBottom: 10 }}>
              <strong>Security warning · BLOCKED</strong>
            </div>
          )}

          <Markdown text={r.reponse} />

          {(r.sources.length > 0 || r.diff_propose) && (
            <div className="actions" style={{ marginTop: 12 }}>
              {r.sources.map((s) => (
                <button
                  key={s}
                  className="chip-btn"
                  onClick={() => {
                    const [p, line] = s.split(":");
                    open(p, parseInt(line) || 1);
                  }}
                >
                  <FileCode2 size={14} />
                  {s}
                </button>
              ))}
              {r.diff_propose && (
                <button
                  className="chip-btn"
                  onClick={() => open(r.diff_propose!.path, 1, r.diff_propose!)}
                >
                  <GitPullRequest size={14} />
                  Review correction
                </button>
              )}
            </div>
          )}

          {r.outils_utilises.length > 0 && (
            <details className="tool-details">
              <summary>Tool activity · {r.outils_utilises.length}</summary>
              {r.outils_utilises.map((t, i) => (
                <div className="tool-row" key={i}>
                  <span>{t.nom}</span>
                  <span
                    className={
                      "badge " + (t.statut === "simulated" ? "warn" : "ok")
                    }
                  >
                    {t.statut}
                  </span>
                </div>
              ))}
            </details>
          )}
        </div>
      </div>
    );
  }

  const suggestions = [
    {
      icon: Code2,
      title: "Review a correction",
      desc: "Inspect the zero-amount boundary bug and review a proposed patch.",
      q: status.prompts[lang],
    },
    {
      icon: Terminal,
      title: "Explore a failing test",
      desc: "Generate a focused pytest case for the zero boundary condition.",
      q: {
        en: "Write a test for a zero amount.",
        fr: "Écris un test du montant zéro.",
        darija: "كتب test ديال الصفر.",
      }[lang],
    },
    {
      icon: BookOpen,
      title: "Explain the source",
      desc: "Trace the validation logic in French, English, or Darija.",
      q: {
        en: "Explain the validation rule.",
        fr: "Explique la règle de validation.",
        darija: "شرح ليا هاد الشرط.",
      }[lang],
    },
  ];

  return (
    <section className="chat">
      <div className="thread">
        {history.turns.length === 0 && !question && (
          <div className="welcome">
            <div className="hero-icon">
              <Terminal size={28} />
            </div>
            <h1>What are we building?</h1>
            <p>
              Review code, trace failing tests, or explore the repository in
              English, French, or Darija.
            </p>
            <div className="suggestions">
              {suggestions.slice(0, isExternal ? 1 : 3).map((s) => (
                <button key={s.title} onClick={() => setPrompt(s.q)}>
                  <div className="suggestion-top">
                    <s.icon size={18} />
                    <ArrowUpRight size={15} />
                  </div>
                  <div>
                    <b>{s.title}</b>
                    <span>{s.desc}</span>
                  </div>
                </button>
              ))}
            </div>
          </div>
        )}

        {history.turns.map((t, i) => (
          <article key={i}>
            <div className="bubble">{t.question}</div>
            {answer(t.result, i, t.question)}
          </article>
        ))}

        {question && (
          <article>
            <div className="bubble">{question}</div>
            <div className="assistant-row">
              <div className="assistant-gutter">
                <div className="gutter-emblem">
                  <Terminal size={16} />
                </div>
              </div>
              <div className="assistant-card">
                <div className="byline">
                  <span style={{ color: "var(--ink)" }}>ILIACode</span>
                  {meta?.intent && (
                    <span className="badge accent">{meta.intent}</span>
                  )}
                  {meta?.model && <span className="badge">{meta.model}</span>}
                </div>
                {events.length > 0 && (
                  <div className="stream-activity">
                    {events.map((s, i) => (
                      <span key={i} className="activity-pill">
                        {s}
                      </span>
                    ))}
                  </div>
                )}
                <Markdown text={live} />
                <span className="cursor-pulse" aria-hidden="true" />
              </div>
            </div>
          </article>
        )}
        <div ref={tail} />
      </div>

      <div className="compose">
        <div className="compose-inner">
          {isExternal && (
            <div className="external-banner">
              <span style={{ display: "inline-flex", alignItems: "center", gap: 6 }}>
                <ShieldAlert size={14} />
                External API ({selectedModel}) — only synthetic fixture is sent; secrets are masked.
              </span>
              <label className="opt-in-check">
                <input
                  type="checkbox"
                  checked={allowFreeText}
                  onChange={(e) => setAllowFreeText(e.target.checked)}
                />
                Allow free-text
              </label>
            </div>
          )}

          {error && <p role="alert">{error}</p>}

          <div className="compose-meta-row">
            {!running && history.turns.length > 0 ? (
              <button
                className="subtle"
                onClick={() => send(history.turns.at(-1)!.question)}
              >
                <RotateCcw size={13} />
                Retry response
              </button>
            ) : (
              <span />
            )}
          </div>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              void send(prompt);
            }}
          >
            <div className="compose-form-row">
              <div className="pill-input-wrap">
                <textarea
                  aria-label="Message"
                  placeholder={
                    isExternal && !allowFreeText
                      ? "Pick a synthetic prompt above, or enable Allow free-text…"
                      : "Ask ILIACode about your code…"
                  }
                  rows={1}
                  value={prompt}
                  maxLength={8000}
                  onChange={(e) => setPrompt(e.target.value)}
                  onKeyDown={(e) => {
                    if (
                      e.key === "Enter" &&
                      !e.shiftKey &&
                      !e.nativeEvent.isComposing
                    ) {
                      e.preventDefault();
                      void send(prompt);
                    }
                  }}
                />
                <div className="pill-controls">
                  <select
                    aria-label="Language"
                    value={lang}
                    onChange={(e) => setLang(e.target.value as Language)}
                  >
                    <option value="en">English</option>
                    <option value="fr">Français</option>
                    <option value="darija">Darija</option>
                  </select>
                  <select
                    aria-label="Intent"
                    value={intent}
                    onChange={(e) => setIntent(e.target.value)}
                  >
                    <option value="">Auto intent</option>
                    {["fonction", "tests", "explication", "agent_outil"].map(
                      (i) => (
                        <option key={i} value={i}>
                          {i}
                        </option>
                      ),
                    )}
                  </select>
                </div>
              </div>

              {running ? (
                <button
                  type="button"
                  className="send stop"
                  aria-label="Stop generation"
                  title="Stop generation"
                  onClick={(event) => {
                    event.preventDefault();
                    controller.current?.abort();
                  }}
                >
                  <Square size={15} fill="currentColor" />
                </button>
              ) : (
                <button
                  className="send"
                  aria-label="Send message"
                  title="Send message"
                  disabled={!prompt.trim()}
                >
                  <ArrowUp size={19} />
                </button>
              )}
            </div>
          </form>
        </div>
      </div>
    </section>
  );
}
