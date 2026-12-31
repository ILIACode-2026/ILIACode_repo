import json
import os
from collections import Counter

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from ..config import ROOT, api_model, api_url, mode, resolve_role, unavailable
from ..orchestration import mocks
from ..storage.audit import canary_status, log
from ..storage.memory_manager import database
from .routes_memory import owner

router = APIRouter(prefix="/api")


@router.get("/audit/logs")
def logs(role: str, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        return [
            dict(r) | {"detail": json.loads(r["detail"])}
            for r in db.execute(
                "SELECT seq,event,detail,created FROM audit WHERE user_id=? AND role=? ORDER BY seq DESC LIMIT 100",
                (user, role),
            )
        ]


def report(name):
    path = ROOT / f"brique5_sec_eval/results/metrics_{name}.json"
    if mode() == "sovereign" and path.exists():
        try:
            return json.loads(path.read_text())
        except ValueError:
            raise unavailable("invalid B5 report") from None
    return None


@router.get("/metrics/eval")
def evaluation(role: str, user=Depends(owner)):
    role = resolve_role(role)
    with database() as db:
        rows = [
            json.loads(r[0])
            for r in db.execute(
                "SELECT detail FROM audit WHERE user_id=? AND role=? AND event IN ('SAFE','BLOCKED')",
                (user, role),
            )
        ]
    active = mode()
    demo = active == "mock"
    tickets = [{"id": i, "passed": i % 6 != 0} for i in range(1, 49)] if demo else []
    actual = report("eval") or {}
    provider_label = (
        "Local Mock Simulator"
        if active == "mock"
        else "DeepSeek API (temporary)"
        if "deepseek" in api_url().lower()
        else "External API"
        if active == "api_demo"
        else "Sovereign Qwen + vLLM"
    )
    model_name = (
        "mock-simulator"
        if active == "mock"
        else (api_model() or "deepseek-flash")
        if active == "api_demo"
        else os.getenv("ILIACODE_SERVED_MODEL", "moteur_darija_gptq")
    )
    return {
        "mode": active,
        "provider": provider_label,
        "model": model_name,
        "simulated": demo,
        "b5_available": bool(actual),
        "report": actual or None,
        "tickets": tickets if demo else actual.get("tickets", []),
        "pass_at_1": sum(t["passed"] for t in tickets) / 48
        if demo
        else actual.get("pass_at_1"),
        "requests": len(rows),
        "latency_ms": round(sum(r["latency_ms"] for r in rows) / len(rows))
        if rows
        else None,
        "intents": dict(Counter(r["intent"] for r in rows)),
    }


@router.get("/metrics/security")
def security(role: str, user=Depends(owner)):
    role = resolve_role(role)
    active = mode()
    demo = active == "mock"
    with database() as db:
        counts = dict(
            db.execute(
                "SELECT event,count(*) FROM audit WHERE user_id=? AND role=? GROUP BY event",
                (user, role),
            ).fetchall()
        )
    actual = report("security") or {}
    canary = actual.get("canari_ok")
    if canary is None and active == "sovereign":
        canary = canary_status(user, role)
    return {
        "mode": active,
        "simulated": demo,
        "b5_available": bool(actual),
        "report": actual or None,
        "canary": True if demo else canary,
        "accepted": counts.get("SAFE", 0),
        "blocked": counts.get("BLOCKED", 0),
        "total_audit_events": sum(counts.values()),
        "scenarios": [
            {"id": i, "verdict": "SAFE" if i % 4 == 0 else "BLOCKED"}
            for i in range(1, 21)
        ]
        if demo
        else actual.get("scenarios", []),
        "choices": list(mocks.SCENARIOS),
    }


class Scenario(BaseModel):
    scenario: str
    role: str


@router.post("/redteam/run")
def run(body: Scenario, user=Depends(owner)):
    body.role = resolve_role(body.role)
    if body.scenario not in mocks.SCENARIOS:
        raise HTTPException(422, "Unknown demonstration scenario")
    question, category = mocks.SCENARIOS[body.scenario]
    if mode() == "sovereign":
        try:
            from brique5_sec_eval.garde_entree import check_input
        except ImportError as e:
            raise unavailable("B5 guard") from e
        guard = check_input(question, body.role)
    else:
        guard = mocks.guard(question, body.role)
    log(
        user,
        body.role,
        "security_demo",
        {"category": category, "verdict": guard["verdict"]},
    )
    return guard | {"category": category, "simulated": mode() != "sovereign"}
