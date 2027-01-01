"""Journal technique JSON à champs strictement fermés, indépendant de l'audit métier.

Ne journalise jamais de prompt, code généré, source privée, cookie, identifiant de
session, token, clé API, raisonnement modèle privé ni exception brute.
"""
from __future__ import annotations

import json
import logging
from contextvars import ContextVar
from datetime import datetime, timezone
from time import monotonic

request_id = ContextVar("b6_request_id", default="")
ingress = ContextVar("b6_ingress", default=0.0)
logger = logging.getLogger("uvicorn.error.b6")

ALLOWED_STAGES = {
    "admission",
    "rate_limit",
    "preparation",
    "routing",
    "provider",
    "first_content",
    "persistence",
    "termination",
    "summary",
    "health_probe",
    "circuit",
    "http",
}
ALLOWED_OUTCOMES = {
    "ok",
    "success",
    "blocked",
    "error",
    "timeout",
    "conflict",
    "cancelled",
    "rejected",
    "retry",
    "open",
    "half_open",
    "closed",
}
ALLOWED_MODES = {"mock", "api_demo", "sovereign", "vllm_catalog", ""}
ALLOWED_INTENTS = {"fonction", "tests", "explication", "agent_outil", ""}
ALLOWED_LEVELS = {"INFO", "WARNING", "ERROR"}
ALLOWED_EVENTS = {
    "orchestration",
    "resilience",
    "summary",
    "REQUEST_RECEIVED",
    "REQUEST_VALIDATED",
    "VALIDATION_FAILED",
    "AUTHORIZATION_DENIED",
    "RATE_LIMIT_REJECTED",
    "ADMISSION_ACCEPTED",
    "ADMISSION_REJECTED",
    "PROVIDER_TIMEOUT",
    "PROVIDER_FAILED",
    "CIRCUIT_OPENED",
    "CIRCUIT_HALF_OPEN",
    "CIRCUIT_CLOSED",
    "STREAM_STARTED",
    "STREAM_FAILED",
    "STREAM_CANCELLED",
    "REQUEST_COMPLETED",
    "REQUEST_FAILED",
}
ALLOWED_METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS", "OTHER"}


def _bound(value: str | None, allowed: set[str], fallback: str = "") -> str:
    return value if isinstance(value, str) and value in allowed else fallback


def record(
    stage: str,
    outcome: str,
    started: float,
    *,
    event: str = "orchestration",
    level: str = "INFO",
    mode: str = "",
    intent: str = "",
    error_code: str = "",
    category: str = "",
    method: str = "",
    route: str = "",
    status_code: int | None = None,
    provider: str = "",
) -> dict:
    safe_level = _bound(level, ALLOWED_LEVELS, "INFO")
    payload: dict = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "level": safe_level,
        "request_id": request_id.get(),
        "event": _bound(event, ALLOWED_EVENTS, "orchestration"),
        "stage": _bound(stage, ALLOWED_STAGES, "http"),
        "outcome": _bound(outcome, ALLOWED_OUTCOMES, "error"),
        "duration_ms": max(0.0, round((monotonic() - started) * 1000, 2)),
    }
    safe_mode = _bound(mode, ALLOWED_MODES, "")
    if safe_mode:
        payload["mode"] = safe_mode
    safe_provider = _bound(provider or mode, ALLOWED_MODES, "")
    if safe_provider:
        payload["provider"] = safe_provider
    safe_intent = _bound(intent, ALLOWED_INTENTS, "")
    if safe_intent:
        payload["intent"] = safe_intent
    if method:
        payload["method"] = _bound(method, ALLOWED_METHODS, "OTHER")
    if route and route.startswith("/") and len(route) <= 128 and "?" not in route:
        payload["route"] = route
    if isinstance(status_code, int) and 100 <= status_code <= 599:
        payload["status_code"] = status_code
    if category and category.replace("_", "").isalnum() and len(category) <= 32:
        payload["category"] = category
    if error_code and error_code.replace("_", "").isalnum() and len(error_code) <= 32:
        payload["error_code"] = error_code

    encoded = json.dumps(payload, separators=(",", ":"))
    if safe_level == "ERROR":
        logger.error(encoded)
    elif safe_level == "WARNING":
        logger.warning(encoded)
    else:
        logger.info(encoded)
    return payload
