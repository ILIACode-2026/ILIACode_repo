"use client";
import { useEffect, useState } from "react";
import Editor, { DiffEditor, loader } from "@monaco-editor/react";
import { FolderOpen, FileCode2, Play, X } from "lucide-react";
import { workspace, type Source, type Role, type Diff } from "../api";
loader.config({ paths: { vs: "/monaco/vs" } });
export type Target = { path: string; line: number; diff?: Diff };
export function Repository({
  role,
  sid,
  target,
  editable,
}: {
  editable: boolean;
  role: Role;
  sid: string;
  target: Target | null;
}) {
  const [draft, setDraft] = useState<Record<string, string>>({});
  const [paths, setPaths] = useState<string[]>([]),
    [tabs, setTabs] = useState<Source[]>([]),
    [active, setActive] = useState(""),
    [line, setLine] = useState(1),
    [diff, setDiff] = useState<Diff | null>(null),
    [output, setOutput] = useState(""),
    [error, setError] = useState("");
  useEffect(() => {
    let alive = true;
    const api = workspace(role, sid);
    (async () => {
      const items = await api.tree();
      if (!alive) return;
      setPaths(items);
      const p =
        target?.path ||
        items.find(
          (x) => x.endsWith("validation.py") && !x.startsWith("tests"),
        ) ||
        items[0];
      if (!p) return;
      const file = await api.file(p);
      if (alive) {
        setTabs([file]);
        setActive(p);
        setLine(target?.line || 1);
        setDiff(target?.diff || null);
      }
    })().catch((e) => alive && setError(String(e)));
    return () => {
      alive = false;
    };
  }, [role, sid, target]);
  async function open(p: string) {
    try {
      const f = await workspace(role, sid).file(p);
      setTabs((t) => [...t.filter((x) => x.path !== p), f]);
      setActive(p);
      setDiff(null);
      setLine(1);
    } catch (e) {
      setError(String(e));
    }
  }
  async function apply() {
    if (
      !window.confirm(
        "Apply this correction to the conversation’s demo repository?",
      )
    )
      return;
    try {
      await workspace(role, sid).apply();
      await open(active);
      setOutput("Correction applied. Run pytest to verify the fixture.");
    } catch (e) {
      setError(String(e));
    }
  }
  async function save() {
    const tab = tabs.find((t) => t.path === active);
    if (
      !tab ||
      !window.confirm("Save edits to this conversation’s repository?")
    )
      return;
    try {
      await workspace(role, sid).edit(active, tab.content, draft[active]);
      setDraft((d) => {
        const next = { ...d };
        delete next[active];
        return next;
      });
      await open(active);
      setOutput("File saved.");
    } catch (e) {
      setError(String(e));
    }
  }
  const current = tabs.find((t) => t.path === active);
  const folders = Array.from(new Set(paths.map((p) => p.split("/")[0])));
  return (
    <section className="content">
      <div className="eyebrow">Code workspace</div>
      <h1>Repository</h1>
      {error && <p role="alert">{error}</p>}
      <div className="ide">
        <aside>
          <h3>Explorer</h3>
          {folders.map((folder) => (
            <details open key={folder}>
              <summary>
                <FolderOpen size={15} /> {folder}
              </summary>
              {paths
                .filter((p) => p.startsWith(folder + "/"))
                .map((p) => (
                  <button
                    className={p === active ? "selected" : ""}
                    key={p}
                    onClick={() => open(p)}
                  >
                    <FileCode2 size={13} />
                    {p.slice(folder.length + 1)}
                  </button>
                ))}
            </details>
          ))}
        </aside>
        <div className="edit">
          <div className="tabs">
            {tabs.map((t) => (
              <div key={t.path}>
                <button
                  className={active === t.path ? "selected" : ""}
                  onClick={() => {
                    setActive(t.path);
                    setDiff(null);
                  }}
                >
                  {t.path.split("/").at(-1)}
                </button>
                <button
                  aria-label={"Close " + t.path}
                  onClick={() => {
                    const rest = tabs.filter((x) => x !== t);
                    setTabs(rest);
                    if (active === t.path) {
                      setActive(rest.at(-1)?.path || "");
                      setDiff(null);
                    }
                  }}
                >
                  <X size={12} />
                </button>
              </div>
            ))}
          </div>
          {diff ? (
            <>
              <p>Original / Proposed</p>
              <DiffEditor
                keepCurrentOriginalModel
                keepCurrentModifiedModel
                onMount={(editor) => {
                  const models = editor.getModel();
                  editor.onDidDispose(() =>
                    queueMicrotask(() => {
                      models?.original.dispose();
                      models?.modified.dispose();
                    }),
                  );
                }}
                height="45vh"
                language="python"
                original={current?.content}
                modified={diff.proposed}
                options={{
                  readOnly: true,
                  automaticLayout: true,
                  minimap: { enabled: false },
                }}
              />
              <button
                disabled={
                  !["admin", "dev"].includes(role) ||
                  current?.content === diff.proposed
                }
                onClick={apply}
              >
                Apply correction
              </button>
            </>
          ) : current ? (
            <Editor
              key={active + line}
              height="48vh"
              language={active.endsWith(".py") ? "python" : "markdown"}
              value={draft[active] ?? current.content}
              onChange={(v) => {
                if (v !== undefined) setDraft((d) => ({ ...d, [active]: v }));
              }}
              onMount={(e) => {
                e.setPosition({ lineNumber: line, column: 1 });
                e.revealLineInCenter(line);
              }}
              options={{
                readOnly: !editable,
                automaticLayout: true,
                minimap: { enabled: false },
                fontSize: 14,
                scrollBeyondLastLine: false,
              }}
            />
          ) : (
            <p>Select a file.</p>
          )}
          {editable &&
            current &&
            !diff &&
            draft[active] !== undefined &&
            draft[active] !== current.content && (
              <button onClick={save}>Save edits</button>
            )}
        </div>
      </div>
      <div className="testbar">
        <h3>Pytest results</h3>
        <button
          onClick={async () => {
            try {
              const r = await workspace(role, sid).tests();
              setOutput((r.simulated ? "Simulated · " : "") + r.output);
            } catch (e) {
              setError(String(e));
            }
          }}
        >
          <Play size={14} />
          Run pytest
        </button>
      </div>
      <pre className="output">
        {output || "Run the validation test to view its result."}
      </pre>
    </section>
  );
}
