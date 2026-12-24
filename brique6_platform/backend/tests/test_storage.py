import sqlite3

import pytest

from ..database_maintenance import backup_database, restore_database
from ..memory_manager import cleanup_expired, create, database, database_path


def test_migrates_existing_database_and_adds_query_indexes(tmp_path, monkeypatch):
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path))
    monkeypatch.setenv("AI_MODE", "mock")
    path = database_path()
    path.parent.mkdir(parents=True)
    with sqlite3.connect(path) as db:
        db.executescript(
            """
            CREATE TABLE sessions(
                id TEXT PRIMARY KEY, user_id TEXT, role TEXT, title TEXT,
                summary TEXT DEFAULT '', rev INTEGER DEFAULT 0, fixed INTEGER DEFAULT 0
            );
            CREATE TABLE edits(sid TEXT, path TEXT, content TEXT, PRIMARY KEY(sid,path));
            CREATE TABLE turns(seq INTEGER PRIMARY KEY, sid TEXT, question TEXT, result TEXT);
            CREATE TABLE archives(seq INTEGER PRIMARY KEY,user_id TEXT,role TEXT,response TEXT);
            CREATE TABLE audit(
                seq INTEGER PRIMARY KEY, user_id TEXT, role TEXT, event TEXT,
                detail TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP
            );
            INSERT INTO sessions(id,user_id,role,title) VALUES('old','u','dev','Old');
            """
        )

    with database() as db:
        columns = {
            table: {row["name"] for row in db.execute(f"PRAGMA table_info({table})")}
            for table in ("sessions", "archives", "audit")
        }
        assert {"created_at", "updated_at"} <= columns["sessions"]
        assert {"session_id", "created_at"} <= columns["archives"]
        assert "session_id" in columns["audit"]
        assert db.execute(
            "SELECT version FROM schema_migrations"
        ).fetchone()["version"] == 1
        indexes = {
            row["name"] for row in db.execute("PRAGMA index_list(sessions)")
        }
        assert "idx_sessions_owner_role_updated" in indexes
        assert db.execute(
            "SELECT created_at,updated_at FROM sessions WHERE id='old'"
        ).fetchone()["created_at"]


def test_retention_purges_old_session_and_linked_data(tmp_path, monkeypatch):
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path))
    monkeypatch.setenv("AI_MODE", "mock")
    monkeypatch.setenv("B6_RETENTION_DAYS", "30")
    with database() as db:
        row = create(db, "u", "dev")
        sid = row["id"]
        db.execute(
            "INSERT INTO turns(sid,question,result) VALUES(?,?,?)",
            (sid, "question", "{}"),
        )
        db.execute("INSERT INTO edits(sid,path,content) VALUES(?,?,?)", (sid, "p", "c"))
        db.execute(
            "INSERT INTO archives(user_id,role,response,session_id,created_at) "
            "VALUES(?,?,?,?,datetime('now','-31 days'))",
            ("u", "dev", "{}", sid),
        )
        db.execute(
            "INSERT INTO audit(user_id,role,event,detail,session_id,created) "
            "VALUES(?,?,?,?,?,datetime('now','-31 days'))",
            ("u", "dev", "SAFE", "{}", sid),
        )
        db.execute(
            "UPDATE sessions SET updated_at=datetime('now','-31 days') WHERE id=?",
            (sid,),
        )
        db.commit()
        assert cleanup_expired(db, force=True) == 1
        for table in ("sessions", "turns", "edits", "archives", "audit"):
            key = "id" if table == "sessions" else (
                "session_id" if table == "archives" else "sid"
            )
            if table == "audit":
                key = "session_id"
            assert db.execute(
                f"SELECT count(*) FROM {table} WHERE {key}=?", (sid,)
            ).fetchone()[0] == 0


def test_backup_and_restore_round_trip(tmp_path, monkeypatch):
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("AI_MODE", "mock")
    with database() as db:
        row = create(db, "u", "dev")
        sid = row["id"]
    backup = backup_database(tmp_path / "backups" / "platform.sqlite3")

    with database() as db:
        db.execute("DELETE FROM sessions WHERE id=?", (sid,))
    restored_path = restore_database(backup)
    assert restored_path == database_path()
    with database() as db:
        assert db.execute(
            "SELECT count(*) FROM sessions WHERE id=?", (sid,)
        ).fetchone()[0] == 1


def test_restore_rejects_non_b6_database_without_touching_live_database(
    tmp_path, monkeypatch
):
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path / "data"))
    monkeypatch.setenv("AI_MODE", "mock")
    with database() as db:
        row = create(db, "u", "dev")
        sid = row["id"]
    invalid_backup = tmp_path / "not-b6.sqlite3"
    with sqlite3.connect(invalid_backup) as db:
        db.execute("CREATE TABLE unrelated(value TEXT)")

    with pytest.raises(sqlite3.DatabaseError, match="complete B6"):
        restore_database(invalid_backup)
    with database() as db:
        assert db.execute(
            "SELECT count(*) FROM sessions WHERE id=?", (sid,)
        ).fetchone()[0] == 1
