"""Tests SRE déterministes : erreurs centralisées, rate limiter, hystérésis, logs, métriques."""
import json
import logging

import pytest
from fastapi.testclient import TestClient

from ..main import app
from ..operations.errors import classify_http_status, classify_outcome
from ..operations.resilience import Capacity, RateLimiter
from ..operations.technical_metrics import Metrics


def test_error_classification_bounded():
    assert classify_http_status(400).error_code == "bad_request"
    assert classify_http_status(401).category == "auth"
    assert classify_http_status(403).error_code == "forbidden"
    assert classify_http_status(404).error_code == "not_found"
    assert classify_http_status(409).error_code == "session_conflict"
    assert classify_http_status(422).category == "validation"
    assert classify_http_status(429, "Rate limit exceeded").error_code == "rate_limit_exceeded"
    assert classify_http_status(429, "Generation capacity exceeded").error_code == "admission_capacity_exceeded"
    assert classify_http_status(429, "External API rate limit").error_code == "upstream_rate_limit"
    assert classify_http_status(500).counts_as_provider_failure is False
    assert classify_http_status(502).counts_as_provider_failure is True
    assert classify_http_status(503, "Provider circuit open").error_code == "circuit_open"
    assert classify_http_status(503, "Provider circuit open").counts_as_provider_failure is False
    assert classify_http_status(503, "Integration unavailable").counts_as_provider_failure is True
    assert classify_http_status(504).error_code == "gateway_timeout"
    assert classify_outcome("blocked").error_code == "SECURITY_BLOCKED"
    assert classify_outcome("cancelled").error_code == "CLIENT_CANCELLATION"
    assert classify_outcome("stream_error").error_code == "STREAM_FAILURE"


def test_rate_limiter_sliding_window_and_eviction():
    now = [100.0]
    rl = RateLimiter(enabled=True, max_requests=2, window_seconds=10.0, max_keys=2, clock=lambda: now[0])
    assert rl.check("u1") == (True, 0)
    assert rl.check("u1") == (True, 0)
    allowed, retry_after = rl.check("u1")
    assert allowed is False and retry_after >= 1

    # Different identity gets its own budget.
    assert rl.check("u2") == (True, 0)
    # Adding u3 evicts oldest key so memory stays bounded.
    assert rl.check("u3") == (True, 0)
    assert rl.tracked_keys() <= 2

    # Window slides forward -> budget restores.
    now[0] = 112.0
    assert rl.check("u1") == (True, 0)


def test_capacity_hysteresis_and_validation(monkeypatch):
    monkeypatch.delenv("B6_OVERLOAD_HIGH", raising=False)
    monkeypatch.delenv("B6_OVERLOAD_LOW", raising=False)
    with pytest.raises(ValueError):
        Capacity(max_active=10, overload_high=10, overload_low=10)
    with pytest.raises(ValueError):
        Capacity(max_active=10, overload_high=12, overload_low=5)

    metrics = Metrics()
    cap = Capacity(metrics=metrics, max_active=4, overload_high=3, overload_low=1)
    assert cap.max_active == 4 and cap.overload_high == 3 and cap.overload_low == 1

    # Derive compatible defaults when only max_active changes.
    cap2 = Capacity(metrics=metrics, max_active=10)
    assert 0 <= cap2.overload_low < cap2.overload_high <= 10

    # Simulate reaching high threshold -> overload opens until active <= low.
    cap.active = 2
    cap.overloaded = False
    cap.active = 3
    cap.overloaded = True
    cap._release_slot()  # active=2 > low=1 -> stays overloaded
    assert cap.overloaded is True
    cap._release_slot()  # active=1 <= low=1 -> recovers
    assert cap.overloaded is False


def test_rate_limit_http_429_does_not_open_circuit(tmp_path, monkeypatch, caplog):
    monkeypatch.setenv("AI_MODE", "mock")
    monkeypatch.setenv("B6_DATA_DIR", str(tmp_path))
    monkeypatch.setenv("B6_RATE_LIMIT_ENABLED", "true")
    monkeypatch.setenv("B6_RATE_LIMIT_REQUESTS", "2")
    monkeypatch.setenv("B6_RATE_LIMIT_WINDOW_SECONDS", "60")

    caplog.set_level(logging.INFO, logger="uvicorn.error.b6")
    with TestClient(app) as client:
        client.post("/api/identity")
        sid = client.post("/api/sessions", params={"role": "dev"}).json()["id"]
        payload = {"role": "dev", "session_id": sid, "question": "hello"}
        assert client.post("/api/chat", json=payload).status_code == 200
        assert client.post("/api/chat", json=payload).status_code == 200

        blocked = client.post("/api/chat", json=payload)
        assert blocked.status_code == 429
        assert int(blocked.headers["Retry-After"]) >= 1
        assert blocked.headers["X-Request-ID"]

        # Circuit breaker MUST remain closed after rate limit rejections.
        ready = client.get("/api/ready").json()
        assert ready["breakers"]["mock"] == "closed"

        metrics_text = client.get("/metrics").text
        assert 'b6_rate_limit_rejections_total{mode="mock"} 1.0' in metrics_text
        assert "b6_request_errors_total" in metrics_text
        assert "b6_active_chats" in metrics_text
        assert "b6_overload_open" in metrics_text

        events = [json.loads(r.getMessage()) for r in caplog.records]
        assert any(e["event"] == "RATE_LIMIT_REJECTED" and e["level"] == "WARNING" for e in events)
        assert all(sid not in json.dumps(e) for e in events)
