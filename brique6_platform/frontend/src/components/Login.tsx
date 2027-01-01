"use client";
import { useState, type FormEvent } from "react";
import { LogIn, Terminal } from "lucide-react";
import { ApiError, errorMessage, login, type JwtSession } from "../api";

export function Login({
  onLogin,
  initialError = "",
}: {
  onLogin: (session: JwtSession) => void;
  initialError?: string;
}) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState(initialError);
  const [saving, setSaving] = useState(false);
  const unavailable = error.startsWith("Authentication/service unavailable");

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSaving(true);
    setError("");
    try {
      onLogin(await login(username.trim(), password));
    } catch (e) {
      setError(
        e instanceof ApiError && e.status === 401
          ? "Invalid username or password."
          : errorMessage(e),
      );
    } finally {
      setSaving(false);
    }
  }

  return (
    <main className="login-page">
      <section className="card login-card">
        <div className="hero-icon">
          <Terminal size={26} />
        </div>
        <h1>Welcome back</h1>
        <p>Sign in with your assigned Brique 6 account.</p>
        {error && (
          <div
            className={"notice login-banner" + (unavailable ? " service-banner" : "")}
            role="alert"
          >
            {error}
          </div>
        )}
        <form className="login-form" onSubmit={submit}>
          <label>
            Username
            <input
              className="setting-select"
              name="username"
              autoComplete="username"
              autoFocus
              required
              maxLength={64}
              value={username}
              onChange={(event) => setUsername(event.target.value)}
            />
          </label>
          <label>
            Password
            <input
              className="setting-select"
              name="password"
              type="password"
              autoComplete="current-password"
              required
              maxLength={512}
              value={password}
              onChange={(event) => setPassword(event.target.value)}
            />
          </label>
          <button
            className="primary"
            type="submit"
            disabled={saving || !username.trim() || !password}
          >
            <LogIn size={15} />
            {saving ? "Signing in…" : "Sign in"}
          </button>
        </form>
      </section>
    </main>
  );
}
