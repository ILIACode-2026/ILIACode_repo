import asyncio
import json
import os
from time import monotonic

from fastapi import HTTPException

from ..config import api_max_tokens, api_model, mode, resolve_role
from ..operations.request_context import resources
from ..operations.technical_logging import ingress, record, request_id
from ..storage.audit import clean
from ..storage.memory_manager import database, persist, session
from .orchestrateur import Chat, provider, update_memory
from .router_intention import resolve_policy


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
        return os.getenv("ILIACODE_SERVED_MODEL", "moteur_darija_gptq")
    return "mock-simulator"


def _observe_stage(metrics, stage: str, active_mode: str, started: float) -> None:
    if metrics is not None:
        metrics.stage_duration_seconds.labels(stage=stage, mode=active_mode).observe(
            max(0.0, monotonic() - started)
        )


def prepare_chat(req, user, tasks, provider_factory=provider, summarize=update_memory):
    req.role = resolve_role(req.role)
    active_mode = mode()
    state = resources.get()
    metrics = getattr(state, "metrics", None) if state is not None else None

    with database() as db:
        row = session(db, user, req.role, req.session_id)
        if active_mode == "api_demo":
            row["recent_turns"] = _recent_turns(db, req.session_id, limit=4)

    prep_started = monotonic()
    p = provider_factory()
    q, guard = p.prepare(req)
    if not isinstance(guard, dict) or guard.get("verdict") not in {"SAFE", "BLOCKED"}:
        raise HTTPException(503, "Invalid guard result")
    if metrics and guard["verdict"] == "BLOCKED":
        metrics.security_last.labels(kind="guard_blocked").set_to_current_time()
    _observe_stage(metrics, "preparation", active_mode, prep_started)
    record("preparation", "ok", prep_started, mode=active_mode)

    route_started = monotonic()
    model_name = _active_model(req, active_mode)
    routing = resolve_policy(
        q,
        req.type_demande,
        active_mode,
        model_name=model_name,
        requested_max_tokens=req.max_tokens,
        configured_max_tokens=api_max_tokens() if active_mode == "api_demo" else None,
    )
    intent = routing["intent"]
    _observe_stage(metrics, "routing", active_mode, route_started)
    record("routing", "ok", route_started, mode=active_mode, intent=intent)

    async def events():
        start = monotonic()
        yield (
            "meta",
            {
                "request_id": request_id.get(),
                "mode": active_mode,
                "intent": intent,
                "model": model_name,
                "parameters": routing["parameters"],
                "policy": routing["policy"],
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
            gen_started = monotonic()
            first = True
            result = None
            async for kind, data in p.generate(req, q, intent, row):
                if kind == "result":
                    result = data
                else:
                    if kind == "delta" and data and first:
                        ttfc_origin = ingress.get() or start
                        if metrics is not None:
                            metrics.first_content_seconds.labels(
                                mode=active_mode, intent=intent
                            ).observe(max(0.0, monotonic() - ttfc_origin))
                        record(
                            "first_content",
                            "ok",
                            ttfc_origin,
                            mode=active_mode,
                            intent=intent,
                        )
                        first = False
                    yield kind, data
            if result is None:
                raise HTTPException(502, "Incomplete provider response")
            _observe_stage(metrics, "provider", active_mode, gen_started)
            record("provider", "ok", gen_started, mode=active_mode, intent=intent)

        result.update(
            type_demande_detecte=intent,
            verdict_securite=guard["verdict"],
            mode=active_mode,
        )
        result["reponse"] = clean(result["reponse"])

        persist_started = monotonic()
        rev = await asyncio.to_thread(
            persist,
            user,
            req.role,
            req.session_id,
            q,
            result,
            round((monotonic() - start) * 1000),
            row["rev"],
        )
        _observe_stage(metrics, "persistence", active_mode, persist_started)
        record("persistence", "ok", persist_started, mode=active_mode, intent=intent)

        if guard["verdict"] == "SAFE":
            tasks.add_task(summarize, p, row, rev, q, result)
        yield "done", result

    return events()
