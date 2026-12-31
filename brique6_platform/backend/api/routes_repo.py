from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from ..config import ROOT, mode, resolve_role, unavailable
from ..orchestration import mocks
from ..rbac import allowed
from ..storage.audit import log
from ..storage.memory_manager import database, record, session
from .routes_memory import owner

router = APIRouter(prefix="/api/repo")
DEPOT = ROOT / "brique3_rag/depot_entreprise"


def repository(role):
    if mode() == "sovereign":
        allowed("docs/rules.md", role, True)
        return [
            p.relative_to(DEPOT).as_posix()
            for p in DEPOT.rglob("*")
            if p.is_file() and p.resolve().is_relative_to(DEPOT) and not p.is_symlink()
        ]
    return list(mocks.FILES)


@router.get("/tree")
def tree(role: str, user=Depends(owner)):
    role = resolve_role(role)
    return sorted(
        p for p in repository(role) if allowed(p, role, mode() == "sovereign")
    )


def authorize(path, role):
    if not allowed(path, role, mode() == "sovereign"):
        raise HTTPException(403, "Role cannot access this file")
    if path not in repository(role):
        raise HTTPException(404, "Unknown file")


@router.get("/file")
def file(path: str, session_id: str, role: str, user=Depends(owner)):
    role = resolve_role(role)
    authorize(path, role)
    with database() as db:
        row = session(db, user, role, session_id)
        edit = db.execute(
            "SELECT content FROM edits WHERE sid=? AND path=?", (session_id, path)
        ).fetchone()
    if mode() == "sovereign":
        from ..storage.audit import clean

        content = clean((DEPOT / path).read_text())
    else:
        content = (
            edit[0]
            if edit
            else mocks.FIXED
            if row["fixed"] and path == mocks.SOURCE
            else mocks.FILES[path]
        )
    log(user, role, "read", {"path": path})
    return {"path": path, "content": content}


class Review(BaseModel):
    confirmed: bool


@router.post("/apply")
def apply(body: Review, session_id: str, role: str, user=Depends(owner)):
    role = resolve_role(role)
    if mode() != "mock" or not body.confirmed or role not in {"dev", "admin"}:
        raise HTTPException(403, "Confirmed developer review required in mock mode")
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        session(db, user, role, session_id)
        if db.execute(
            "SELECT 1 FROM edits WHERE sid=? AND path=?", (session_id, mocks.SOURCE)
        ).fetchone():
            raise HTTPException(
                409, "File has manual edits. Review the current source."
            )
        offered = db.execute(
            "SELECT 1 FROM turns WHERE sid=? AND json_type(result,'$.diff_propose')='object'",
            (session_id,),
        ).fetchone()
        if not offered:
            raise HTTPException(409, "Request a proposal first")
        db.execute("UPDATE sessions SET fixed=1 WHERE id=?", (session_id,))
        record(db, user, role, "apply", {"path": mocks.SOURCE})
    return {"applied": True}


@router.post("/pytest")
def pytest(session_id: str, role: str, user=Depends(owner)):
    role = resolve_role(role)
    path = mocks.TEST
    authorize(path, role)
    with database() as db:
        row = session(db, user, role, session_id)
        edited = db.execute(
            "SELECT 1 FROM edits WHERE sid=? AND path IN (?,?)",
            (session_id, mocks.SOURCE, mocks.TEST),
        ).fetchone()
    if edited:
        return {
            "simulated": True,
            "passed": None,
            "output": "Fixture changed. No simulated result is available for custom code.",
        }
    log(user, role, "pytest", {"path": path})
    if mode() == "sovereign":
        try:
            from brique4_agent.outils import executer_outil
        except ImportError as e:
            raise unavailable("B4 pytest") from e
        return executer_outil("lancer_tests", {"fichier_test": path}, role=role)
    return {
        "simulated": True,
        "passed": bool(row["fixed"]),
        "output": path
        + "::test_zero "
        + (
            "PASSED"
            if row["fixed"]
            else "FAILED — expected valid_amount(0) to return True"
        ),
    }


class FileEdit(BaseModel):
    path: str
    original: str = Field(max_length=64000)
    content: str = Field(max_length=64000)
    confirmed: bool


@router.post("/edit")
def edit_file(body: FileEdit, session_id: str, role: str, user=Depends(owner)):
    role = resolve_role(role)
    if mode() != "mock" or role not in {"admin", "dev"} or not body.confirmed:
        raise HTTPException(403, "Confirmed mock workspace edit required")
    authorize(body.path, role)
    with database() as db:
        db.execute("BEGIN IMMEDIATE")
        row = session(db, user, role, session_id)
        previous = db.execute(
            "SELECT content FROM edits WHERE sid=? AND path=?", (session_id, body.path)
        ).fetchone()
        baseline = (
            mocks.FIXED
            if row["fixed"] and body.path == mocks.SOURCE
            else mocks.FILES[body.path]
        )
        if (previous[0] if previous else baseline) != body.original:
            raise HTTPException(409, "File changed since opening")
        db.execute(
            "INSERT OR REPLACE INTO edits VALUES(?,?,?)",
            (session_id, body.path, body.content),
        )
        record(db, user, role, "edit", {"path": body.path})
    return {"saved": True}
