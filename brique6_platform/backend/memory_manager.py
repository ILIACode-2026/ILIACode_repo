import json
import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4

from fastapi import HTTPException

from .config import mode

MODES = ("mock", "api_demo", "sovereign")
RETENTION_CHECK_INTERVAL = 24 * 60 * 60


def data_root():
    return Path(os.getenv("B6_DATA_DIR", Path(__file__).parent / "logs"))


def database_path(db_mode: str | None = None) -> Path:
    active_mode = db_mode or mode()
    if active_mode not in MODES:
        raise ValueError(f"Unknown database mode: {active_mode}")
    return data_root() / active_mode / "platform.sqlite3"


def _add_column(db, table: str, column: str, definition: str) -> None:
    columns = {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}
    if column not in columns:
        db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {definition}")


def _migrate(db) -> None:
    db.execute(
        "CREATE TABLE IF NOT EXISTS schema_migrations "
        "(version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS sessions("
        "id TEXT PRIMARY KEY, user_id TEXT, role TEXT, title TEXT, "
        "summary TEXT DEFAULT '', rev INTEGER DEFAULT 0, fixed INTEGER DEFAULT 0)"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS edits("
        "sid TEXT, path TEXT, content TEXT, PRIMARY KEY(sid,path))"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS turns("
        "seq INTEGER PRIMARY KEY, sid TEXT, question TEXT, result TEXT)"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS archives("
        "seq INTEGER PRIMARY KEY,user_id TEXT,role TEXT,response TEXT)"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS audit("
        "seq INTEGER PRIMARY KEY, user_id TEXT, role TEXT, event TEXT, detail TEXT, "
        "created TEXT DEFAULT CURRENT_TIMESTAMP)"
    )
    current = db.execute(
        "SELECT COALESCE(MAX(version), 0) FROM schema_migrations"
    ).fetchone()[0]
    if current < 1:
        _add_column(db, "sessions", "created_at", "TEXT")
        _add_column(db, "sessions", "updated_at", "TEXT")
        _add_column(db, "archives", "session_id", "TEXT")
        _add_column(db, "archives", "created_at", "TEXT")
        _add_column(db, "audit", "session_id", "TEXT")
        db.execute(
            "UPDATE sessions SET created_at=COALESCE(created_at,CURRENT_TIMESTAMP), "
            "updated_at=COALESCE(updated_at,CURRENT_TIMESTAMP)"
        )
        db.execute(
            "UPDATE archives SET created_at=COALESCE(created_at,CURRENT_TIMESTAMP)"
        )
        db.execute("UPDATE audit SET created=CURRENT_TIMESTAMP WHERE created IS NULL")
        db.execute(
            "INSERT INTO schema_migrations(version) VALUES(1)"
        )
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_sessions_owner_role_updated "
        "ON sessions(user_id,role,updated_at)"
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_sessions_updated ON sessions(updated_at)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_edits_sid ON edits(sid)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_turns_sid_seq ON turns(sid,seq)")
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_audit_owner_role_seq "
        "ON audit(user_id,role,seq)"
    )
    db.execute("CREATE INDEX IF NOT EXISTS idx_audit_created ON audit(created)")
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_audit_session ON audit(session_id)"
    )
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_archives_owner_role_created "
        "ON archives(user_id,role,created_at)"
    )
    db.execute(
        "CREATE INDEX IF NOT EXISTS idx_archives_session ON archives(session_id)"
    )
    db.execute(
        "CREATE TABLE IF NOT EXISTS platform_meta "
        "(key TEXT PRIMARY KEY, value TEXT NOT NULL)"
    )


def _retention_days() -> int:
    raw = os.getenv("B6_RETENTION_DAYS", "90").strip()
    try:
        days = int(raw)
    except ValueError as exc:
        raise ValueError("B6_RETENTION_DAYS must be a positive integer") from exc
    if days < 1:
        raise ValueError("B6_RETENTION_DAYS must be a positive integer")
    return days


def cleanup_expired(db, *, force: bool = False) -> int:
    days = _retention_days()
    last_run = db.execute(
        "SELECT value FROM platform_meta WHERE key='retention_last_run'"
    ).fetchone()
    due = (
        force
        or last_run is None
        or db.execute(
            "SELECT julianday('now') - julianday(?) >= ?",
            (last_run["value"], RETENTION_CHECK_INTERVAL / 86400),
        ).fetchone()[0]
    )
    if not due:
        return 0
    with db:
        db.execute("BEGIN IMMEDIATE")
        last_run = db.execute(
            "SELECT value FROM platform_meta WHERE key='retention_last_run'"
        ).fetchone()
        if not force and last_run is not None:
            due = db.execute(
                "SELECT julianday('now') - julianday(?) >= ?",
                (last_run["value"], RETENTION_CHECK_INTERVAL / 86400),
            ).fetchone()[0]
            if not due:
                return 0
        cutoff = f"-{days} days"
        expired_sessions = db.execute(
            "SELECT count(*) FROM sessions "
            "WHERE updated_at < datetime('now', ?)",
            (cutoff,),
        ).fetchone()[0]
        for table, column in (
            ("edits", "sid"),
            ("turns", "sid"),
            ("archives", "session_id"),
            ("audit", "session_id"),
        ):
            db.execute(
                f"DELETE FROM {table} WHERE {column} IN "
                "(SELECT id FROM sessions WHERE updated_at < datetime('now', ?))",
                (cutoff,),
            )
        db.execute("DELETE FROM edits WHERE sid NOT IN (SELECT id FROM sessions)")
        db.execute("DELETE FROM turns WHERE sid NOT IN (SELECT id FROM sessions)")
        db.execute(
            "DELETE FROM archives WHERE session_id IS NOT NULL "
            "AND session_id NOT IN (SELECT id FROM sessions)"
        )
        db.execute(
            "DELETE FROM audit WHERE session_id IS NOT NULL "
            "AND session_id NOT IN (SELECT id FROM sessions)"
        )
        db.execute(
            "DELETE FROM sessions WHERE updated_at < datetime('now', ?)",
            (cutoff,),
        )
        db.execute(
            "DELETE FROM archives WHERE created_at < datetime('now', ?)", (cutoff,)
        )
        db.execute(
            "DELETE FROM audit WHERE created < datetime('now', ?)", (cutoff,)
        )
        db.execute(
            "INSERT INTO platform_meta(key,value) VALUES('retention_last_run',CURRENT_TIMESTAMP) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value"
        )
    return expired_sessions


@contextmanager
def database(db_mode: str | None = None):
    path = database_path(db_mode)
    root = path.parent
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    try:
        db.execute("PRAGMA journal_mode=WAL")
        with db:
            _migrate(db)
        cleanup_expired(db)
        with db:
            yield db
    finally:
        db.close()


def session(db, owner, role, sid):
    row = db.execute(
        "SELECT * FROM sessions WHERE user_id=? AND role=? AND id=?", (owner, role, sid)
    ).fetchone()
    if not row:
        raise HTTPException(404, "Conversation unavailable")
    return dict(row)


def create(db, owner, role, title="New conversation"):
    sid = uuid4().hex
    db.execute(
        "INSERT INTO sessions(id,user_id,role,title,created_at,updated_at) "
        "VALUES(?,?,?,?,CURRENT_TIMESTAMP,CURRENT_TIMESTAMP)",
        (sid, owner, role, title),
    )
    return session(db, owner, role, sid)


def persist(owner, role, sid, question, result, elapsed, expected_revision):
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        row = session(db, owner, role, sid)
        if row["rev"] != expected_revision:
            raise HTTPException(409, "Conversation changed. Retry your request.")
        db.execute(
            "INSERT INTO turns(sid,question,result) VALUES(?,?,?)",
            (sid, question, json.dumps(result)),
        )
        db.execute(
            "UPDATE sessions SET rev=rev+1,updated_at=CURRENT_TIMESTAMP WHERE id=?",
            (sid,),
        )
        record(
            db,
            owner,
            role,
            result["verdict_securite"],
            {"intent": result["type_demande_detecte"], "latency_ms": elapsed},
            session_id=sid,
        )
        db.execute(
            "INSERT INTO archives(user_id,role,response,session_id,created_at) "
            "VALUES(?,?,?,?,CURRENT_TIMESTAMP)",
            (owner, role, json.dumps({"reponse": result["reponse"]}), sid),
        )
        for tool in result["outils_utilises"]:
            record(db, owner, role, "tool", tool, session_id=sid)
        return row["rev"] + 1


def record(db, owner, role, event, detail, session_id=None):
    db.execute(
        "INSERT INTO audit(user_id,role,event,detail,session_id) VALUES(?,?,?,?,?)",
        (owner, role, event, json.dumps(detail), session_id),
    )


def save_summary(sid, rev, summary):
    with database() as db:
        db.execute(
            "UPDATE sessions SET summary=? WHERE id=? AND rev=?", (summary, sid, rev)
        )


def delete_user_data(user_id: str) -> None:
    for db_mode in MODES:
        path = database_path(db_mode)
        if not path.is_file():
            continue
        with database(db_mode) as db:
            with db:
                db.execute("BEGIN IMMEDIATE")
                for table in ("edits", "turns"):
                    db.execute(
                        f"DELETE FROM {table} WHERE sid IN "
                        "(SELECT id FROM sessions WHERE user_id=?)",
                        (user_id,),
                    )
                db.execute("DELETE FROM sessions WHERE user_id=?", (user_id,))
                db.execute("DELETE FROM archives WHERE user_id=?", (user_id,))
                db.execute("DELETE FROM audit WHERE user_id=?", (user_id,))
