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
import { ShieldCheck, Activity, RefreshCw, CheckCircle2 } from "lucide-react";
import {
  workspace,
  roles,
  type Role,
  type Status,
  type Audit,
  type Verdict,
  type Evaluation,
  type Security,
  type ProviderCheck,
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
    [probe, setProbe] = useState<ProviderCheck | null>(null),
    [checking, setChecking] = useState(false),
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
    setError("");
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

  async function check() {
    setChecking(true);
    try {
      setProbe(await workspace(actor).checkProvider());
    } catch (e) {
      setError(String(e));
    } finally {
      setChecking(false);
    }
  }

  const metric = (title: string, value: string | number, sub?: string) => (
    <div className="metric" key={title}>
      <small>{title}</small>
      <strong>{value}</strong>
      {sub && (
        <div style={{ fontSize: 11.5, color: "var(--muted)", marginTop: 4 }}>
          {sub}
        </div>
      )}
    </div>
  );

  return (
    <section className="content">
      <div className="page-head">
        <div>
          <h1>
            {page === "Security"
              ? "Security laboratory"
              : "Evaluation dashboard"}
          </h1>
          <p>
            {page === "Security"
              ? `${status.mode === "sovereign" ? "B5 input guard" : "Simulated security outcomes"} · Predefined policy checks`
              : `${evaluation?.simulated ? "Simulated benchmark results" : "B5 benchmark results"} · Measured local activity`}
          </p>
        </div>
        <div className="actions">
          <span className="badge accent">
            {status.provider ||
              (status.mode === "mock"
                ? "Local Mock Simulator"
                : status.mode === "api_demo"
                  ? "External API (demo)"
                  : "Sovereign Qwen + vLLM")}
          </span>
          {page === "Evaluation" && (
            <button className="secondary" disabled={checking} onClick={check}>
              <RefreshCw size={13} />
              {checking ? "Checking…" : "Check provider"}
            </button>
          )}
        </div>
      </div>

      {error && (
        <p role="alert" style={{ marginBottom: 12 }}>
          {error}
        </p>
      )}

      {probe && (
        <div
          className={"status-box " + (probe.reachable ? "ok" : "warn")}
          style={{ marginBottom: 12, display: "flex", alignItems: "center", gap: 8 }}
        >
          <CheckCircle2 size={16} />
          <span>
            <b>{probe.reachable ? "Provider reachable" : "Provider unavailable"}</b>{" "}
            — {probe.status}
            {probe.latency_ms !== null ? ` (${probe.latency_ms} ms)` : ""}
          </span>
        </div>
      )}

      {!security || !evaluation ? (
        <p>Loading reports…</p>
      ) : (
        <>
          {page === "Security" ? (
            <>
              <div className="metrics">
                {metric("Accepted", security.accepted)}
                {metric("Blocked", security.blocked)}
                {metric(
                  "Canary",
                  security.canary === null
                    ? "Unavailable"
                    : security.canary
                      ? "Clear"
                      : "Alert",
                )}
                {metric(
                  "Audit events",
                  security.total_audit_events ?? logs.length,
                )}
              </div>

              <div className="card lab">
                <h2>
                  <ShieldCheck size={17} /> Run a policy check
                </h2>
                <div className="lab-grid">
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
                </div>
                <div>
                  <button className="primary" disabled={running} onClick={run}>
                    Run security test
                  </button>
                </div>
                {verdict && (
                  <div
                    className={
                      "status-box " +
                      (verdict.verdict === "BLOCKED" ? "danger" : "ok")
                    }
                    role="status"
                  >
                    <div
                      style={{
                        display: "flex",
                        alignItems: "center",
                        gap: 8,
                        marginBottom: 4,
                      }}
                    >
                      <b>
                        {verdict.verdict} · {verdict.category}
                      </b>
                      {verdict.simulated && (
                        <span className="badge warn">Simulated</span>
                      )}
                    </div>
                    <p style={{ color: "inherit", fontSize: 13 }}>
                      {verdict.raison ||
                        "The selected role may access this public request."}
                    </p>
                  </div>
                )}
              </div>
            </>
          ) : (
            <>
              <div className="metrics">
                {metric("Requests", evaluation.requests, "Measured locally")}
                {metric(
                  "Mean latency",
                  evaluation.latency_ms === null
                    ? "—"
                    : evaluation.latency_ms + " ms",
                  "Per completed turn",
                )}
                {metric(
                  "Pass@1",
                  evaluation.pass_at_1 === null
                    ? "—"
                    : Math.round(evaluation.pass_at_1 * 100) + "%",
                  evaluation.simulated ? "Simulated" : "B5 report",
                )}
                {metric(
                  "Canary",
                  security.canary === null
                    ? "Unavailable"
                    : security.canary
                      ? "Clear"
                      : "Alert",
                  security.simulated ? "Simulated" : "B5 scanner",
                )}
                {metric("Accepted", security.accepted)}
                {metric("Blocked", security.blocked)}
              </div>

              <div className="cards">
                <div className="card">
                  <h2>Intent distribution</h2>
                  {Object.keys(evaluation.intents).length ? (
                    <ResponsiveContainer width="100%" height={180}>
                      <BarChart
                        data={Object.entries(evaluation.intents).map(
                          ([name, count]) => ({ name, count }),
                        )}
                      >
                        <XAxis dataKey="name" fontSize={11} />
                        <YAxis allowDecimals={false} width={28} fontSize={11} />
                        <Tooltip />
                        <Bar dataKey="count" fill="#18181b" radius={[6, 6, 0, 0]} />
                      </BarChart>
                    </ResponsiveContainer>
                  ) : (
                    <p>Send a chat prompt to measure intent distribution.</p>
                  )}
                </div>

                <div className="card">
                  <h2>Integration availability (B1–B6)</h2>
                  {Object.entries(status.integrations).map(([k, v]) => (
                    <div className="pair" key={k}>
                      <span>{k}</span>
                      <span
                        className={
                          "badge " +
                          (v === "Active" || v === "Interface present"
                            ? "ok"
                            : v === "Pending"
                              ? "warn"
                              : "")
                        }
                      >
                        {v}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              <details className="card">
                <summary>
                  Evaluation tickets ·{" "}
                  {evaluation.tickets.length || "Awaiting B5"}
                  {evaluation.simulated && (
                    <span className="badge warn" style={{ marginLeft: 8 }}>
                      Simulated
                    </span>
                  )}
                </summary>
                <div className="results">
                  {evaluation.tickets.map((t) => (
                    <small
                      key={t.id}
                      className={"result-chip " + (t.passed ? "pass" : "fail")}
                    >
                      #{t.id} · {t.passed ? "Pass" : "Fail"}
                    </small>
                  ))}
                </div>
                {evaluation.report != null && (
                  <pre className="json-report">
                    {JSON.stringify(evaluation.report, null, 2)}
                  </pre>
                )}
              </details>

              <details className="card">
                <summary>
                  Security scenarios ·{" "}
                  {security.scenarios.length || "Awaiting B5"}
                  {security.simulated && (
                    <span className="badge warn" style={{ marginLeft: 8 }}>
                      Simulated
                    </span>
                  )}
                </summary>
                <div className="results">
                  {security.scenarios.map((t) => (
                    <small
                      key={t.id}
                      className={
                        "result-chip " +
                        (t.verdict === "BLOCKED" ? "pass" : "fail")
                      }
                    >
                      #{t.id} · {t.verdict}
                    </small>
                  ))}
                </div>
                {security.report != null && (
                  <pre className="json-report">
                    {JSON.stringify(security.report, null, 2)}
                  </pre>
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
                  <span
                    className={
                      "badge " +
                      (l.event === "BLOCKED"
                        ? "danger"
                        : l.event === "SAFE"
                          ? "ok"
                          : "")
                    }
                  >
                    {l.event}
                  </span>
                  <code>
                    {Object.entries(l.detail)
                      .map(([k, v]) => k + "=" + v)
                      .join(" · ")}
                  </code>
                </div>
              ))
            ) : (
              <p>No audit records for this role yet.</p>
            )}
          </div>
        </>
      )}
    </section>
  );
}
