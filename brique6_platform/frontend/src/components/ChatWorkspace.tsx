"use client";
import { useEffect, useRef, useState } from "react";
import ReactMarkdown from "react-markdown";
import rehypeHighlight from "rehype-highlight";
import {
  ArrowUp,
  ArrowUpRight,
  Square,
  Copy,
  Code2,
  RotateCcw,
  FileCode2,
  GitPullRequest,
  Terminal,
  Braces,
  BookOpen,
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
    <ReactMarkdown
      rehypePlugins={[rehypeHighlight]}
      components={{ pre: ({ children }) => <CodeBlock>{children}</CodeBlock> }}
    >
      {text}
    </ReactMarkdown>
  );
}
function CodeBlock({ children }: { children: React.ReactNode }) {
  const ref = useRef<HTMLPreElement>(null);
  const [label, setLabel] = useState("Copy code");
  return (
    <div className="codeblock">
      <button
        onClick={async () => {
          try {
            await navigator.clipboard.writeText(ref.current?.textContent || "");
            setLabel("Copied");
          } catch {
            setLabel("Copy unavailable");
          }
        }}
      >
        <Copy size={13} />
        {label}
      </button>
      <pre ref={ref}>{children}</pre>
    </div>
  );
}
type Props = {
  role: Role;
  history: History;
  status: Status;
  refresh: () => Promise<void>;
  open: (path: string, line: number, diff?: Diff) => void;
  busy: (v: boolean) => void;
};
export function ChatWorkspace({
  role,
  history,
  status,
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
    [error, setError] = useState(""),
    [running, setRunning] = useState(false);
  const controller = useRef<AbortController | null>(null),
    tail = useRef<HTMLDivElement>(null);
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
        },
        abort.signal,
        (kind, data) => {
          if (kind === "delta") setLive((v) => v + data);
          if (kind === "tool")
            setEvents((v) => [...v, (data as { nom: string }).nom]);
          if (kind === "warning") setEvents((v) => [...v, String(data)]);
        },
      );
      await refresh();
      setQuestion("");
    } catch (e) {
      setError(abort.signal.aborted ? "Generation stopped." : String(e));
      setPrompt(q);
    } finally {
      setRunning(false);
      busy(false);
    }
  }
  function answer(r: Result) {
    return (
      <>
        <div className="byline">
          <Braces size={16} /> ILIACode <small>{r.type_demande_detecte}</small>
        </div>
        {r.verdict_securite === "BLOCKED" && (
          <strong className="warn">Security warning · BLOCKED</strong>
        )}
        <Markdown text={r.reponse} />
        <div className="actions">
          {r.sources.map((s) => (
            <button
              key={s}
              onClick={() => {
                const [p, line] = s.split(":");
                open(p, parseInt(line) || 1);
              }}
            >
              <FileCode2 size={15} />
              {s}
            </button>
          ))}
          {r.diff_propose && (
            <button
              onClick={() => open(r.diff_propose!.path, 1, r.diff_propose!)}
            >
              <GitPullRequest size={15} />
              Review correction
            </button>
          )}
        </div>
        {r.outils_utilises.length > 0 && (
          <details>
            <summary>Tool activity · {r.outils_utilises.length}</summary>
            {r.outils_utilises.map((t, i) => (
              <p key={i}>
                {t.nom} · {t.statut}
              </p>
            ))}
          </details>
        )}
      </>
    );
  }
  const suggestions = [
    { icon: Code2, title: "Review a correction", q: status.prompts[lang] },
    {
      icon: Terminal,
      title: "Explore a failing test",
      q: {
        en: "Write a test for a zero amount.",
        fr: "Écris un test du montant zéro.",
        darija: "كتب test ديال الصفر.",
      }[lang],
    },
    {
      icon: BookOpen,
      title: "Explain the source",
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
              <Braces size={34} />
            </div>
            <div className="eyebrow">Coding assistant</div>
            <h1>What are we building?</h1>
            <p>
              Review code, trace a failing test, or explore your repository.
            </p>
            <div className="suggestions">
              {suggestions
                .slice(0, status.mode === "api_demo" ? 1 : 3)
                .map((s) => (
                  <button key={s.title} onClick={() => setPrompt(s.q)}>
                    <s.icon />
                    <b>{s.title}</b>
                    <ArrowUpRight size={15} />
                  </button>
                ))}
            </div>
          </div>
        )}
        {history.turns.map((t, i) => (
          <article key={i}>
            <div className="bubble">{t.question}</div>
            {answer(t.result)}
          </article>
        ))}
        {question && (
          <article>
            <div className="bubble">{question}</div>
            <div className="byline">
              <Braces size={16} /> ILIACode
            </div>
            {events.map((s, i) => (
              <small key={i} className="activity">
                {s}
              </small>
            ))}
            <Markdown text={live} />
          </article>
        )}
        <div ref={tail} />
      </div>
      <div className="compose">
        {error && <p role="alert">{error}</p>}
        {!running && history.turns.length > 0 && (
          <button
            className="subtle"
            onClick={() => send(history.turns.at(-1)!.question)}
          >
            <RotateCcw size={13} />
            Retry response
          </button>
        )}
        <form
          onSubmit={(e) => {
            e.preventDefault();
            void send(prompt);
          }}
        >
          <textarea
            aria-label="Message"
            placeholder="Ask about your code…"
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
          <footer>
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
              {["fonction", "tests", "explication", "agent_outil"].map((i) => (
                <option key={i}>{i}</option>
              ))}
            </select>
            {running ? (
              <button
                type="button"
                className="send"
                aria-label="Stop generation"
                onClick={(event) => {
                  event.preventDefault();
                  controller.current?.abort();
                }}
              >
                <Square size={16} />
              </button>
            ) : (
              <button
                className="send"
                aria-label="Send message"
                disabled={!prompt.trim()}
              >
                <ArrowUp size={18} />
              </button>
            )}
          </footer>
        </form>
      </div>
    </section>
  );
}
