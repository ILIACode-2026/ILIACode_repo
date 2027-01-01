"use client";
import { useEffect, useState, type FormEvent } from "react";
import { UserPlus, Users as UsersIcon } from "lucide-react";
import {
  errorMessage,
  roles,
  workspace,
  type CreatedAuthUser,
  type Role,
  type User,
} from "../api";

const localApi = workspace("admin");
const userRoles: Role[] = ["stagiaire", "testeur", "dev", "admin"];

/** Local workspace user management and JWT admin account provisioning. */
export function Users({
  role,
  jwtMode = false,
}: {
  role: Role;
  jwtMode?: boolean;
}) {
  const [users, setUsers] = useState<User[] | null>(null);
  const [createdUsers, setCreatedUsers] = useState<CreatedAuthUser[]>([]);
  const [adding, setAdding] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [newRole, setNewRole] = useState<Role>("stagiaire");
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    if (jwtMode || role !== "admin") return;
    let active = true;
    localApi
      .users()
      .then((rows) => active && setUsers(rows))
      .catch((e) => active && setError(errorMessage(e)));
    return () => {
      active = false;
    };
  }, [jwtMode, role]);

  function closeLocalForm() {
    setAdding(false);
    setName("");
    setEmail("");
    setError("");
  }

  async function submitLocal(e: FormEvent) {
    e.preventDefault();
    setSaving(true);
    setError("");
    try {
      const user = await localApi.addUser(name.trim(), email.trim());
      setUsers((rows) => [user, ...(rows ?? [])]);
      closeLocalForm();
    } catch (e) {
      setError(errorMessage(e));
    } finally {
      setSaving(false);
    }
  }

  async function submitJwt(e: FormEvent) {
    e.preventDefault();
    setSaving(true);
    setError("");
    try {
      const user = await workspace(role).createAuthUser({
        username: username.trim(),
        password,
        role: newRole,
      });
      setCreatedUsers((rows) => [user, ...rows]);
      setUsername("");
      setPassword("");
      setNewRole("stagiaire");
      setAdding(false);
    } catch (e) {
      setError(errorMessage(e));
    } finally {
      setSaving(false);
    }
  }

  if (jwtMode && role !== "admin") {
    return (
      <section className="content">
        <div className="notice" role="alert">
          Access Denied
        </div>
      </section>
    );
  }

  if (jwtMode) {
    return (
      <section className="content">
        <div className="page-head">
          <div>
            <h1>Admin · Users</h1>
            <p>Create an account and assign its server-authorized role.</p>
          </div>
        </div>
        <div className="card">
          <div className="param-card-head">
            <h2>
              <UsersIcon size={16} /> JWT accounts
            </h2>
            {!adding && (
              <button
                type="button"
                className="primary"
                onClick={() => setAdding(true)}
              >
                <UserPlus size={14} />
                Create user
              </button>
            )}
          </div>
          {adding && (
            <form className="user-form" onSubmit={submitJwt}>
              <label>
                Username
                <input
                  className="setting-select"
                  name="new-username"
                  autoComplete="off"
                  autoFocus
                  required
                  minLength={1}
                  maxLength={64}
                  pattern="[A-Za-z0-9_.-]+"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                />
              </label>
              <label>
                Password
                <input
                  className="setting-select"
                  name="new-password"
                  type="password"
                  autoComplete="new-password"
                  required
                  minLength={8}
                  maxLength={512}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                />
              </label>
              <label>
                Role
                <select
                  className="setting-select"
                  aria-label="New user role"
                  value={newRole}
                  onChange={(e) => setNewRole(e.target.value as Role)}
                >
                  {userRoles.map((value) => (
                    <option key={value} value={value}>
                      {roles[value]}
                    </option>
                  ))}
                </select>
              </label>
              <div className="user-form-actions">
                <button
                  type="submit"
                  className="primary"
                  disabled={
                    saving ||
                    !username.trim() ||
                    username.trim().length > 64 ||
                    !/^[A-Za-z0-9_.-]+$/.test(username.trim()) ||
                    password.length < 8
                  }
                >
                  {saving ? "Creating…" : "Create user"}
                </button>
                <button
                  type="button"
                  className="secondary"
                  disabled={saving}
                  onClick={() => {
                    setAdding(false);
                    setUsername("");
                    setPassword("");
                    setNewRole("stagiaire");
                    setError("");
                  }}
                >
                  Cancel
                </button>
              </div>
            </form>
          )}
          {error && (
            <p
              className={
                "user-form-error" +
                (error.startsWith("Authentication/service unavailable")
                  ? " service-banner"
                  : "")
              }
              role="alert"
            >
              {error}
            </p>
          )}
          {createdUsers.map((user) => (
            <div className="pair" key={user.username}>
              <b>{user.username}</b>
              <span className="badge">{roles[user.role]}</span>
            </div>
          ))}
        </div>
      </section>
    );
  }

  return (
    <div className="card">
      <div className="param-card-head">
        <h2>
          <UsersIcon size={16} /> Users
        </h2>
        {!adding && (
          <button
            type="button"
            className="primary"
            onClick={() => setAdding(true)}
          >
            <UserPlus size={14} />
            Add user
          </button>
        )}
      </div>

      {adding && (
        <form className="user-form" onSubmit={submitLocal}>
          <label>
            Name
            <input
              className="setting-select"
              required
              autoFocus
              maxLength={100}
              value={name}
              onChange={(e) => setName(e.target.value)}
            />
          </label>
          <label>
            Email
            <input
              className="setting-select"
              type="email"
              required
              maxLength={254}
              value={email}
              onChange={(e) => setEmail(e.target.value)}
            />
          </label>
          <div className="user-form-actions">
            <button
              type="submit"
              className="primary"
              disabled={saving || !name.trim() || !email.trim()}
            >
              {saving ? "Adding…" : "Add developer"}
            </button>
            <button
              type="button"
              className="secondary"
              disabled={saving}
              onClick={closeLocalForm}
            >
              Cancel
            </button>
          </div>
        </form>
      )}

      {error && (
        <p role="alert" style={{ marginBottom: 12 }}>
          {error}
        </p>
      )}

      {users?.map((u) => (
        <div className="pair" key={u.id}>
          <span className="user-id">
            <b>{u.name}</b>
            <small>{u.email}</small>
          </span>
          <span className="badge">{roles[u.role]}</span>
        </div>
      ))}
      {users?.length === 0 && <p>No users yet.</p>}
    </div>
  );
}
