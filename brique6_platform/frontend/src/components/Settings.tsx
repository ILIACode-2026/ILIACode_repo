"use client";
import { useState } from "react";
import {
  Cpu,
  KeyRound,
  RefreshCw,
  ShieldCheck,
  CheckCircle2,
  AlertTriangle,
  Trash2,
} from "lucide-react";
import {
  workspace,
  roles,
  type Role,
  type Status,
  type ProviderCheck,
} from "../api";

export function Settings({
  role,
  status,
  selectedModel,
  onSelectModel,
  onRefreshStatus,
}: {
  role: Role;
  status: Status;
  selectedModel: string;
  onSelectModel: (m: string) => void;
  onRefreshStatus: () => void;
}) {
  const [probe, setProbe] = useState<ProviderCheck | null>(null);
  const [checking, setChecking] = useState(false);
  const [deleting, setDeleting] = useState(false);
  const [error, setError] = useState("");

  async function testConnectivity() {
    setChecking(true);
    setError("");
    try {
      const result = await workspace(role).checkProvider();
      setProbe(result);
      onRefreshStatus();
    } catch (e) {
      setError(String(e));
    } finally {
      setChecking(false);
    }
  }

  async function deleteWorkspaceData() {
    if (
      !window.confirm(
        "Delete all conversations, memory, edits, archives, audit records, and saved conversation pins for this browser? This cannot be undone.",
      )
    )
      return;
    setDeleting(true);
    setError("");
    try {
      await workspace(role).deleteAllData();
      for (const savedRole of ["dev", "testeur", "stagiaire", "admin"]) {
        window.localStorage.removeItem("iliacode.saved." + savedRole);
      }
      window.location.reload();
    } catch (e) {
      setError(String(e));
      setDeleting(false);
    }
  }

  const availableModels =
    Array.isArray(status.available_models) && status.available_models.length > 0
      ? status.available_models
      : [selectedModel];
  const apiDemo = status.api_demo ?? {
    authorized: false,
    configured: false,
    key_configured: false,
    base_url: null,
    timeout_s: 60,
    max_tokens: 1024,
    free_text_opt_in: true,
  };
  const providerLabel =
    status.provider ||
    (status.mode === "mock"
      ? "Local Mock Simulator"
      : status.mode === "api_demo"
        ? "External API (demo)"
        : "Sovereign Qwen + vLLM");

  return (
    <section className="content">
      <div className="page-head">
        <div>
          <h1>Settings</h1>
          <p>
            Inspect active AI provider configuration, connectivity, and brick
            integration status. API keys stay strictly on the backend.
          </p>
        </div>
        <button className="primary" disabled={checking} onClick={testConnectivity}>
          <RefreshCw size={14} />
          {checking ? "Testing…" : "Test provider connectivity"}
        </button>
      </div>

      {error && (
        <p role="alert" style={{ marginBottom: 12 }}>
          {error}
        </p>
      )}

      {probe && (
        <div
          className={"status-box " + (probe.reachable ? "ok" : "warn")}
          style={{
            marginBottom: 14,
            display: "flex",
            alignItems: "center",
            gap: 10,
          }}
        >
          {probe.reachable ? (
            <CheckCircle2 size={18} />
          ) : (
            <AlertTriangle size={18} />
          )}
          <div>
            <b>{probe.reachable ? "Connected" : "Not reachable"}</b> —{" "}
            {probe.status}
            {probe.latency_ms !== null ? ` (${probe.latency_ms} ms)` : ""}
            {probe.http_status !== null ? ` · HTTP ${probe.http_status}` : ""}
          </div>
        </div>
      )}

      <div className="cards">
        <div className="card">
          <h2>
            <Cpu size={16} /> Active provider
          </h2>
          <div className="pair">
            <span>Execution mode</span>
            <span
              className={
                "badge " +
                (status.mode === "api_demo"
                  ? "warn"
                  : status.mode === "sovereign"
                    ? "accent"
                    : "ok")
              }
            >
              {status.mode}
            </span>
          </div>
          <div className="pair">
            <span>Provider</span>
            <b>{providerLabel}</b>
          </div>
          <div className="pair">
            <span>Active model</span>
            <select
              className="setting-select"
              aria-label="Default model"
              disabled={availableModels.length <= 1}
              value={selectedModel}
              onChange={(e) => onSelectModel(e.target.value)}
            >
              {availableModels.map((m) => (
                <option key={m} value={m}>
                  {m}
                </option>
              ))}
            </select>
          </div>
          <div className="pair">
            <span>Active demo role</span>
            <b>{roles[role]}</b>
          </div>
        </div>

        <div className="card">
          <h2>
            <KeyRound size={16} /> External API (DeepSeek demo)
          </h2>
          <div className="pair">
            <span>Authorized (`B6_EXTERNAL_AUTHORIZED=1`)</span>
            <span
              className={"badge " + (apiDemo.authorized ? "ok" : "warn")}
            >
              {apiDemo.authorized ? "Enabled" : "Disabled"}
            </span>
          </div>
          <div className="pair">
            <span>Backend API key configured</span>
            <span
              className={"badge " + (apiDemo.key_configured ? "ok" : "warn")}
            >
              {apiDemo.key_configured ? "Configured" : "Not set"}
            </span>
          </div>
          <div className="pair">
            <span>Endpoint base URL</span>
            <code>{apiDemo.base_url || "Not configured"}</code>
          </div>
          <div className="pair">
            <span>Timeout / max tokens</span>
            <b>
              {apiDemo.timeout_s}s · {apiDemo.max_tokens} tokens
            </b>
          </div>
        </div>
      </div>

      <div className="card">
        <h2>
          <ShieldCheck size={16} /> Security & privacy boundaries
        </h2>
        <div className="pair">
          <span>API keys in browser / logs</span>
          <span className="badge ok">Never exposed</span>
        </div>
        <div className="pair">
          <span>Organizational repo files sent externally</span>
          <span className="badge ok">Blocked (synthetic only)</span>
        </div>
        <div className="pair">
          <span>Sovereign → DeepSeek silent fallback</span>
          <span className="badge ok">Disabled</span>
        </div>
        <div className="pair">
          <span>Role selector scope</span>
          <span className="badge warn">Academic demo only</span>
        </div>
      </div>

      <div className="card">
        <h2>
          <Trash2 size={16} /> Local workspace data
        </h2>
        <p>
          Permanently delete this browser&apos;s conversations, memory, edits,
          archives, audit records, and saved conversation pins across all modes.
        </p>
        <button
          className="danger-action"
          disabled={deleting}
          onClick={deleteWorkspaceData}
        >
          <Trash2 size={14} />
          {deleting ? "Deleting workspace data…" : "Delete all workspace data"}
        </button>
      </div>

      <div className="card">
        <h2>Brick integrations (B1–B6)</h2>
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
    </section>
  );
}

