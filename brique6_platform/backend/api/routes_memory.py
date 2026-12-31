import json
from hashlib import sha256
from secrets import token_hex

from fastapi import APIRouter, Cookie, Depends, HTTPException, Request, Response
from pydantic import BaseModel, Field

from ..config import resolve_role
from ..storage.memory_manager import create, database, session

router = APIRouter(prefix="/api")


def owner(ilia_user: str | None = Cookie(default=None)):
    # Valide le cookie local comme un identifier hex avant toute isolation de session.
    if not ilia_user or len(ilia_user) != 64:
        raise HTTPException(401, "Initialize the local workspace")
    try:
        bytes.fromhex(ilia_user)
    except ValueError:
        raise HTTPException(401, "Initialize the local workspace") from None
    return sha256(ilia_user.encode()).hexdigest()


@router.post("/identity")
def identity(response: Response, ilia_user: str | None = Cookie(default=None)):
    # Recrée un cookie local si un identifier invalide est envoyé.
    valid = False
    if ilia_user and len(ilia_user) == 64:
        try:
            bytes.fromhex(ilia_user)
            valid = True
        except ValueError:
            valid = False
    token = ilia_user if valid else token_hex(32)
    response.set_cookie(
        "ilia_user", token, httponly=True, samesite="strict", max_age=31536000
    )
    return {"user_id": "me"}


class Title(BaseModel):
    title: str = Field(min_length=1, max_length=100)


@router.get("/sessions")
def sessions(role: str, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        return [
            dict(r)
            for r in db.execute(
                "SELECT id,title FROM sessions WHERE user_id=? AND role=? ORDER BY rowid DESC",
                (user, role),
            )
        ]


@router.post("/sessions")
def new(role: str, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        row = create(db, user, role)
        return {"id": row["id"], "title": row["title"]}


@router.get("/sessions/{sid}")
def history(sid: str, role: str, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        row = session(db, user, role, sid)
        return {
            "id": sid,
            "title": row["title"],
            "summary": row["summary"],
            "turns": [
                {"question": r[0], "result": json.loads(r[1])}
                for r in db.execute(
                    "SELECT question,result FROM turns WHERE sid=? ORDER BY seq", (sid,)
                )
            ],
        }


@router.patch("/sessions/{sid}")
def rename(sid: str, role: str, body: Title, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        session(db, user, role, sid)
        db.execute("UPDATE sessions SET title=? WHERE id=?", (body.title, sid))
    return {"title": body.title}


@router.delete("/sessions/{sid}")
def delete(sid: str, role: str, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        session(db, user, role, sid)
        db.execute("DELETE FROM sessions WHERE id=?", (sid,))
        db.execute("DELETE FROM edits WHERE sid=?", (sid,))
        db.execute("DELETE FROM turns WHERE sid=?", (sid,))
    return {"deleted": True}


@router.api_route("/memory/{user_id}/{role}", methods=["GET", "DELETE"])
def memory(
    user_id: str, role: str, session_id: str, request: Request, user=Depends(owner)
):
    role = resolve_role(role)
    if user_id != "me":
        raise HTTPException(403, "Private conversation")
    with database() as db:
        row = session(db, user, role, session_id)
        if request.method == "DELETE":
            db.execute(
                "UPDATE sessions SET rev=rev+1,summary='' WHERE id=?", (session_id,)
            )
            # Efface le contexte conversationnel; les archives d'audit restent conservées.
            db.execute("DELETE FROM turns WHERE sid=?", (session_id,))
            return {"resume": ""}
        return {"resume": row["summary"]}
