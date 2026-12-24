import argparse
import os
import sqlite3
import tempfile
from contextlib import closing
from pathlib import Path

from .memory_manager import database, database_path


def _validate_database(connection: sqlite3.Connection) -> None:
    if connection.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        raise sqlite3.DatabaseError("Database integrity check failed")
    tables = {
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
    }
    required = {
        "schema_migrations",
        "sessions",
        "edits",
        "turns",
        "archives",
        "audit",
        "platform_meta",
    }
    if not required <= tables:
        raise sqlite3.DatabaseError("File is not a complete B6 database backup")
    version = connection.execute(
        "SELECT COALESCE(MAX(version), 0) FROM schema_migrations"
    ).fetchone()[0]
    if version < 1:
        raise sqlite3.DatabaseError("B6 database backup has no applied schema migration")


def backup_database(destination: Path, db_mode: str | None = None) -> Path:
    target = database_path(db_mode)
    destination = destination.expanduser().resolve()
    if destination == target.resolve():
        raise ValueError("Backup destination must differ from the live database")
    destination.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{destination.name}.", suffix=".tmp", dir=destination.parent
    )
    os.close(fd)
    temporary = Path(temporary_name)
    try:
        with database(db_mode) as source, closing(sqlite3.connect(temporary)) as backup:
            source.backup(backup)
            _validate_database(backup)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)
    return destination


def restore_database(source: Path, db_mode: str | None = None) -> Path:
    source = source.expanduser().resolve()
    if not source.is_file():
        raise FileNotFoundError(source)
    target = database_path(db_mode)
    if source == target.resolve():
        raise ValueError("Restore source must differ from the live database")
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary_name = tempfile.mkstemp(
        prefix=f".{target.name}.", suffix=".restore", dir=target.parent
    )
    os.close(fd)
    temporary = Path(temporary_name)
    try:
        with closing(sqlite3.connect(source)) as backup, closing(
            sqlite3.connect(temporary)
        ) as restored:
            backup.backup(restored)
            _validate_database(restored)
        if target.exists():
            with closing(sqlite3.connect(target)) as live:
                result = live.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
                if result[0]:
                    raise sqlite3.OperationalError(
                        "Could not checkpoint the live database; stop the backend before restoring"
                    )
        os.replace(temporary, target)
    finally:
        temporary.unlink(missing_ok=True)
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description="Maintain the B6 SQLite database.")
    commands = parser.add_subparsers(dest="command", required=True)
    backup = commands.add_parser("backup", help="Create a consistent online backup")
    backup.add_argument("--destination", type=Path, required=True)
    restore = commands.add_parser("restore", help="Restore a validated database backup")
    restore.add_argument("--source", type=Path, required=True)
    args = parser.parse_args()
    if args.command == "backup":
        print(backup_database(args.destination))
    else:
        print(restore_database(args.source))


if __name__ == "__main__":
    main()
