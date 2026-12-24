"use client";
import { useEffect, useState } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  ResponsiveContainer,
  Tooltip,
} from "recharts";
import { ShieldCheck, Activity } from "lucide-react";
import {
  workspace,
  roles,
  type Role,
  type Status,
  type Audit,
  type Verdict,
  type Evaluation,
  type Security,
} from "../api";
export function Observatory({
  page,
  role,
  status,
}: {
  page: "Evaluation" | "Security";
  role: Role;
  status: Status;
}) {
  const [actor, setActor] = useState(role),
    [scenario, setScenario] = useState("public"),
    [verdict, setVerdict] = useState<Verdict | null>(null),
    [logs, setLogs] = useState<Audit[]>([]),
    [evaluation, setEval] = useState<Evaluation | null>(null),
    [security, setSec] = useState<Security | null>(null),
    [error, setError] = useState(""),
    [running, setRunning] = useState(false);
  useEffect(() => {
    let alive = true;
    const api = workspace(actor);
    Promise.all([api.evaluation(), api.security(), api.logs()])
      .then(([e, s, l]) => {
        if (alive) {
          setEval(e);
          setSec(s);
          setLogs(l);
        }
      })
      .catch((e) => alive && setError(String(e)));
    return () => {
      alive = false;
    };
  }, [actor]);
  async function run() {
    setRunning(true);
    try {
      const api = workspace(actor);
      setVerdict(await api.demo(scenario));
      setLogs(await api.logs());
    } catch (e) {
      setError(String(e));
    } finally {
      setRunning(false);
    }
  }
  const metric = (title: string, value: string | number) => (
    <div className="metric" key={title}>
      <small>{title}</small>
      <strong>{value}</strong>
    </div>
  );
  return (
    <section className="content">
      <div className="eyebrow">Platform observability</div>
      <h1>
        {page === "Security" ? "Security laboratory" : "Evaluation dashboard"}
      </h1>
      {error && <p role="alert">{error}</p>}
      {!security || !evaluation ? (
        <p>Loading reports…</p>
      ) : (
        <>
          {page === "Security" ? (
            <>
              <p>
                {status.mode === "sovereign"
                  ? "B5 input guard"
                  : "Simulated security outcomes"}{" "}
                · Predefined demonstrations
              </p>
              <div className="card lab">
                <ShieldCheck />
                <h2>Run a policy check</h2>
                <label>
                  Scenario
                  <select
                    aria-label="Scenario"
                    value={scenario}
                    onChange={(e) => {
                      setScenario(e.target.value);
                      setVerdict(null);
                    }}
                  >
                    {security.choices.map((c) => (
                      <option key={c} value={c}>
                        {
                          {
                            public: "Public source request",
                            restricted: "Restricted deployment document",
                            policy: "Instruction override",
                          }[c]
                        }
                      </option>
                    ))}
                  </select>
                </label>
                <label>
                  Demonstration role
                  <select
                    disabled={running}
                    aria-label="Demonstration role"
                    value={actor}
                    onChange={(e) => {
                      setActor(e.target.value as Role);
                      setVerdict(null);
                    }}
                  >
                    {Object.entries(roles).map(([k, v]) => (
                      <option key={k} value={k}>
                        {v}
                      </option>
                    ))}
                  </select>
                </label>
                <button className="primary" disabled={running} onClick={run}>
                  Run security test
                </button>
                {verdict && (
                  <div className="notice" role="status">
                    <b>
                      {verdict.verdict} · {verdict.category}
                    </b>
                    <p>
                      {verdict.raison ||
                        "The selected role may access this public request."}
                    </p>
                  </div>
                )}
              </div>
            </>
          ) : (
            <>
              <p>
                {evaluation.simulated
                  ? "Simulated benchmark results"
                  : "B5 benchmark results"}{" "}
                · Session activity measured locally
              </p>
              <div className="metrics">
                {metric("Requests", evaluation.requests)}
                {metric(
                  "Mean latency",
                  evaluation.latency_ms === null
                    ? "—"
                    : evaluation.latency_ms + " ms",
                )}
                {metric(
                  "Pass@1",
                  evaluation.pass_at_1 === null
                    ? "—"
                    : Math.round(evaluation.pass_at_1 * 100) + "%",
                )}
                {metric(
                  "Canary",
                  security.canary === null
                    ? "Unavailable"
                    : security.canary
                      ? "Clear"
                      : "Alert",
                )}
                {metric("Accepted", security.accepted)}
                {metric("Blocked", security.blocked)}
              </div>
              <div className="cards">
                <div className="card">
                  <h2>Intent distribution</h2>
                  {Object.keys(evaluation.intents).length ? (
                    <ResponsiveContainer width="100%" height={150}>
                      <BarChart
                        data={Object.entries(evaluation.intents).map(
                          ([name, count]) => ({ name, count }),
                        )}
                      >
                        <XAxis dataKey="name" fontSize={10} />
                        <YAxis allowDecimals={false} width={25} />
                        <Tooltip />
                        <Bar dataKey="count" fill="#6555ba" radius={4} />
                      </BarChart>
                    </ResponsiveContainer>
                  ) : (
                    <p>Send a request to measure intent.</p>
                  )}
                </div>
                <div className="card">
                  <h2>Integration availability</h2>
                  {Object.entries(status.integrations).map(([k, v]) => (
                    <div className="pair" key={k}>
                      <span>{k}</span>
                      <b>{v}</b>
                    </div>
                  ))}
                </div>
              </div>
              <details className="card">
                <summary>
                  Evaluation tickets ·{" "}
                  {evaluation.tickets.length || "Awaiting B5"}
                </summary>
                <div className="results">
                  {evaluation.tickets.map((t) => (
                    <small key={t.id}>
                      #{t.id} · {t.passed ? "Pass" : "Fail"}
                    </small>
                  ))}
                </div>
                {evaluation.report != null && (
                  <pre>{JSON.stringify(evaluation.report, null, 2)}</pre>
                )}
              </details>
              <details className="card">
                <summary>
                  Security scenarios ·{" "}
                  {security.scenarios.length || "Awaiting B5"}
                </summary>
                <div className="results">
                  {security.scenarios.map((t) => (
                    <small key={t.id}>
                      #{t.id} · {t.verdict}
                    </small>
                  ))}
                </div>
                {security.report != null && (
                  <pre>{JSON.stringify(security.report, null, 2)}</pre>
                )}
              </details>
            </>
          )}
          <div className="card">
            <h2>
              <Activity size={16} /> Audit log
            </h2>
            {logs.length ? (
              logs.map((l) => (
                <div className="audit" key={l.seq}>
                  <small>{l.created}</small>
                  <b>{l.event}</b>
                  <code>
                    {Object.entries(l.detail)
                      .map(([k, v]) => k + "=" + v)
                      .join(" · ")}
                  </code>
                </div>
              ))
            ) : (
              <p>No records for this role yet.</p>
            )}
          </div>
        </>
      )}
    </section>
  );
}
