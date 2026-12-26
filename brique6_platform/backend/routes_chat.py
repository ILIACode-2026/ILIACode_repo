import asyncio
import json
from time import monotonic

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from fastapi.responses import StreamingResponse

from .audit import clean
from .config import api_model, mode, resolve_role
from .memory_manager import database, persist, session
from .orchestrateur import Chat, provider, update_memory
from .router_intention import detecter_type, parameters
from .routes_memory import owner

router = APIRouter(prefix="/api/chat")


def _recent_turns(db, sid: str, limit: int = 4) -> list[dict]:
    rows = db.execute(
        "SELECT question, result FROM turns WHERE sid=? ORDER BY seq DESC LIMIT ?",
        (sid, limit),
    ).fetchall()
    turns = []
    for question, raw_result in reversed(rows):
        try:
            parsed = json.loads(raw_result)
        except ValueError:
            continue
        if parsed.get("verdict_securite") == "SAFE" and isinstance(
            parsed.get("reponse"), str
        ):
            turns.append({"question": question, "reponse": parsed["reponse"]})
    return turns


def _active_model(req: Chat, active_mode: str) -> str:
    if active_mode == "api_demo":
        return (req.model or api_model() or "deepseek-flash").strip()
    if active_mode == "sovereign":
        import os

        return os.getenv("ILIACODE_SERVED_MODEL", "moteur_darija_gptq")
    return "mock-simulator"


def pipeline(req, user, tasks):
    req.role = resolve_role(req.role)
    active_mode = mode()
    with database() as db:
        row = session(db, user, req.role, req.session_id)
        if active_mode == "api_demo":
            row["recent_turns"] = _recent_turns(db, req.session_id, limit=4)
    p = provider()
    q, guard = p.prepare(req)
    if guard.get("verdict") not in {"SAFE", "BLOCKED"}:
        raise HTTPException(503, "Invalid guard result")
    intent = req.type_demande or detecter_type(q)
    model_name = _active_model(req, active_mode)

    async def events():
        start = monotonic()
        yield (
            "meta",
            {
                "mode": active_mode,
                "intent": intent,
                "model": model_name,
                "parameters": parameters(intent),
                "external_free_text": bool(
                    active_mode == "api_demo" and req.allow_external_free_text
                ),
            },
        )
        if guard["verdict"] == "BLOCKED":
            yield "warning", guard["raison"]
            result = {
                "reponse": guard["raison"],
                "sources": [],
                "outils_utilises": [],
                "diff_propose": None,
            }
        else:
            async for kind, data in p.generate(req, q, intent, row):
                if kind == "result":
                    result = data
                else:
                    yield kind, data
        result.update(
            type_demande_detecte=intent,
            verdict_securite=guard["verdict"],
            mode=active_mode,
        )
        result["reponse"] = clean(result["reponse"])
        rev = persist(
            user,
            req.role,
            req.session_id,
            q,
            result,
            round((monotonic() - start) * 1000),
            row["rev"],
        )
        if guard["verdict"] == "SAFE":
            tasks.add_task(update_memory, p, row, rev, q, result)
        yield "done", result

    return events()


@router.post("")
async def chat(req: Chat, tasks: BackgroundTasks, user=Depends(owner)):
    try:
        async for kind, data in pipeline(req, user, tasks):
            if kind == "done":
                return data
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(503, "Provider unavailable") from exc


@router.post("/stream")
async def stream(req: Chat, tasks: BackgroundTasks, user=Depends(owner)):
    events = pipeline(req, user, tasks)

    async def frames():
        try:
            async for kind, data in events:
                yield f"event: {kind}\ndata: {json.dumps(data)}\n\n"
        except asyncio.CancelledError:
            raise
        except HTTPException as exc:
            detail = clean(str(exc.detail))
            yield f"event: error\ndata: {json.dumps(detail)}\n\n"
        except Exception:
            yield 'event: error\ndata: "Unable to complete generation"\n\n'

    return StreamingResponse(
        frames(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-store, no-transform", "X-Accel-Buffering": "no"},
    )
