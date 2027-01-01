"""Rate limiting, admission control avec hystérésis, circuit breaker et retry borné.

État strictement in-process (1 seul worker FastAPI).
"""
from __future__ import annotations

import asyncio
import math
import os
import random
from collections import deque
from contextvars import ContextVar
from time import monotonic

from fastapi import HTTPException

from .errors import classify_http_status
from .technical_logging import record
from .technical_metrics import CIRCUIT_STATES


def _env_bool(name: str, default: bool) -> bool:
    raw = os.getenv(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _resolve_overload_thresholds(
    max_active: int,
    high_raw: str | None = None,
    low_raw: str | None = None,
) -> tuple[int, int, int]:
    """Valide 0 <= LOW < HIGH <= MAX_ACTIVE et dérive des défauts cohérents."""
    cap = max(1, int(max_active))
    default_high = max(1, math.floor(cap * 0.875))  # 21 pour 24
    default_low = max(0, math.floor(cap * 0.67))  # 16 pour 24
    if default_low >= default_high:
        default_low = max(0, default_high - 1)

    high = int(high_raw) if high_raw is not None and high_raw.strip() else default_high
    low = int(low_raw) if low_raw is not None and low_raw.strip() else default_low
    if not (0 <= low < high <= cap):
        raise ValueError(
            f"Invalid admission thresholds: require 0 <= LOW ({low}) < HIGH ({high}) <= MAX_ACTIVE ({cap})"
        )
    return cap, high, low


class RateLimiter:
    """Fenêtre glissante in-process bornée en mémoire, par identité résolue."""

    def __init__(
        self,
        *,
        enabled: bool | None = None,
        max_requests: int | None = None,
        window_seconds: float | None = None,
        max_keys: int = 4096,
        clock=monotonic,
    ):
        self.enabled = (
            _env_bool("B6_RATE_LIMIT_ENABLED", True) if enabled is None else enabled
        )
        self.max_requests = (
            int(os.getenv("B6_RATE_LIMIT_REQUESTS", "30"))
            if max_requests is None
            else int(max_requests)
        )
        self.window_seconds = (
            float(os.getenv("B6_RATE_LIMIT_WINDOW_SECONDS", "60"))
            if window_seconds is None
            else float(window_seconds)
        )
        if self.max_requests < 1 or self.window_seconds <= 0:
            raise ValueError("Rate limiter requires max_requests >= 1 and window_seconds > 0")
        self.max_keys = max_keys
        self.clock = clock
        self._buckets: dict[str, deque[float]] = {}

    def _evict_expired(self, now: float) -> None:
        cutoff = now - self.window_seconds
        empty_keys = []
        for key, dq in self._buckets.items():
            while dq and dq[0] <= cutoff:
                dq.popleft()
            if not dq:
                empty_keys.append(key)
        for key in empty_keys:
            del self._buckets[key]
        while len(self._buckets) >= self.max_keys:
            oldest_key = next(iter(self._buckets))
            del self._buckets[oldest_key]

    def check(self, identity_key: str) -> tuple[bool, int]:
        """Retourne (autorisé, retry_after_seconds)."""
        if not self.enabled:
            return True, 0
        now = self.clock()
        cutoff = now - self.window_seconds
        dq = self._buckets.get(identity_key)
        if dq is not None:
            while dq and dq[0] <= cutoff:
                dq.popleft()
            if not dq:
                del self._buckets[identity_key]
                dq = None
        if dq is None:
            if len(self._buckets) >= self.max_keys:
                self._evict_expired(now)
            dq = deque()
            self._buckets[identity_key] = dq
        if len(dq) >= self.max_requests:
            retry_after = max(1, math.ceil((dq[0] + self.window_seconds) - now))
            return False, retry_after
        dq.append(now)
        return True, 0

    def tracked_keys(self) -> int:
        return len(self._buckets)


class Circuit:
    """Machine à états atomique : CLOSED -> OPEN -> HALF_OPEN -> CLOSED | OPEN."""

    def __init__(
        self,
        threshold: int = 3,
        cooldown: float = 30.0,
        clock=monotonic,
        name: str = "default",
        metrics=None,
    ):
        self.threshold = threshold
        self.cooldown = cooldown
        self.clock = clock
        self.name = name
        self.metrics = metrics
        self.failures = 0
        self.opened: float | None = None
        self.probing = False
        self.epoch = 0
        self._publish(self.state, transitioned=False)

    @property
    def state(self) -> str:
        if self.probing:
            return "half_open"
        return "open" if self.opened is not None else "closed"

    def _publish(self, new_state: str, *, transitioned: bool = True) -> None:
        if self.metrics is not None:
            self.metrics.circuit_state.labels(provider=self.name).set(
                CIRCUIT_STATES[new_state]
            )
            if transitioned:
                self.metrics.circuit_transitions_total.labels(
                    provider=self.name, to_state=new_state
                ).inc()
        if transitioned:
            event_name = {
                "open": "CIRCUIT_OPENED",
                "half_open": "CIRCUIT_HALF_OPEN",
                "closed": "CIRCUIT_CLOSED",
            }[new_state]
            record(
                "circuit",
                new_state,
                monotonic(),
                event=event_name,
                level="WARNING" if new_state != "closed" else "INFO",
                mode=self.name if self.name in {"mock", "api_demo", "sovereign", "vllm_catalog"} else "",
                provider=self.name,
            )

    def enter(self) -> int:
        if self.opened is not None:
            if self.probing or self.clock() - self.opened < self.cooldown:
                raise HTTPException(503, "Provider circuit open")
            self.probing = True
            self._publish("half_open")
        return self.epoch

    def finish(self, epoch: int, failed: bool | None) -> None:
        if epoch != self.epoch:
            return
        if failed is None:
            if self.probing:
                self.probing = False
                self._publish("open")
            return
        was_open = self.opened is not None
        was_probing = self.probing
        self.failures = self.failures + 1 if failed else 0
        if was_probing:
            if failed:
                self.opened = self.clock()
                self.probing = False
                self.epoch += 1
                self._publish("open")
            else:
                self.opened = None
                self.probing = False
                self.epoch += 1
                self._publish("closed")
        elif failed and self.failures >= self.threshold:
            self.opened = self.clock()
            self.epoch += 1
            if not was_open:
                self._publish("open")
        elif not failed and was_open:
            self.opened = None
            self.epoch += 1
            self._publish("closed")


async def retry_idempotent_read(
    fn,
    *,
    retries: int = 2,
    base_delay: float = 0.05,
    max_delay: float = 0.3,
    is_transient=lambda result: False,
    on_retry=None,
    sleep=asyncio.sleep,
):
    """Retry borné avec backoff exponentiel + jitter pour lectures sûres uniquement."""
    attempt = 0
    while True:
        result = await fn()
        if attempt >= retries or not is_transient(result):
            return result, attempt
        attempt += 1
        if on_retry is not None:
            on_retry(attempt)
        delay = min(max_delay, base_delay * (2 ** (attempt - 1)))
        jitter = random.uniform(0, delay * 0.25)
        await sleep(delay + jitter)


workers = ContextVar("b6_running_workers", default=None)


async def blocking(function, *args, **kwargs):
    task = asyncio.create_task(asyncio.to_thread(function, *args, **kwargs))
    pending = workers.get()
    if pending is not None:
        pending.add(task)
    try:
        return await asyncio.shield(task)
    finally:
        if pending is not None and task.done():
            pending.discard(task)


class Capacity:
    """Contrôle d'admission avec hystérésis + rate limiter + circuits par fournisseur."""

    def __init__(
        self,
        metrics=None,
        clock=monotonic,
        *,
        max_active: int | None = None,
        overload_high: int | None = None,
        overload_low: int | None = None,
        rate_limiter: RateLimiter | None = None,
    ):
        self.metrics = metrics
        self.clock = clock
        raw_max = int(os.getenv("B6_MAX_ACTIVE", "24")) if max_active is None else max_active
        high_raw = None if overload_high is not None else os.getenv("B6_OVERLOAD_HIGH")
        low_raw = None if overload_low is not None else os.getenv("B6_OVERLOAD_LOW")
        cap, high, low = _resolve_overload_thresholds(
            raw_max,
            str(overload_high) if overload_high is not None else high_raw,
            str(overload_low) if overload_low is not None else low_raw,
        )
        self.max_active = cap
        self.overload_high = high
        self.overload_low = low
        self.slots = asyncio.Semaphore(self.max_active)
        self.active = 0
        self.overloaded = False
        self.wait = float(os.getenv("B6_ADMISSION_SECONDS", "1"))
        self.deadline = float(os.getenv("B6_DEADLINE_SECONDS", "120"))
        self.rate_limiter = rate_limiter or RateLimiter(clock=clock)
        threshold = int(os.getenv("B6_CIRCUIT_THRESHOLD", "3"))
        cooldown = float(os.getenv("B6_CIRCUIT_COOLDOWN", "30"))
        self.catalog = Circuit(threshold, cooldown, clock, "vllm_catalog", metrics)
        self.circuits = {
            name: Circuit(
                threshold=threshold,
                cooldown=cooldown,
                clock=clock,
                name=name,
                metrics=metrics,
            )
            for name in ("api_demo", "sovereign", "mock")
        }

    def check_rate_limit(self, identity_key: str, active_mode: str, start: float) -> None:
        allowed, retry_after = self.rate_limiter.check(identity_key)
        if allowed:
            return
        if self.metrics is not None:
            self.metrics.rate_limit_rejections_total.labels(mode=active_mode).inc()
        record(
            "rate_limit",
            "rejected",
            start,
            event="RATE_LIMIT_REJECTED",
            level="WARNING",
            mode=active_mode,
            category="rate_limit",
            error_code="rate_limit_exceeded",
            status_code=429,
        )
        raise HTTPException(
            429,
            "Rate limit exceeded. Retry later.",
            headers={"Retry-After": str(retry_after)},
        )

    async def acquire(self, active_mode: str = "mock") -> None:
        started = monotonic()
        if self.overloaded:
            self._reject_overload(active_mode, started)
        try:
            await asyncio.wait_for(self.slots.acquire(), self.wait)
        except TimeoutError:
            if self.metrics is not None:
                self.metrics.admission_rejections_total.labels(mode=active_mode).inc()
            record(
                "admission",
                "rejected",
                started,
                event="ADMISSION_REJECTED",
                level="WARNING",
                mode=active_mode,
                category="admission",
                error_code="admission_capacity_exceeded",
                status_code=429,
            )
            raise HTTPException(429, "Generation capacity exceeded") from None
        if self.overloaded:
            self.slots.release()
            self._reject_overload(active_mode, started)
        self.active += 1
        if self.metrics:
            self.metrics.active_chats.set(self.active)
        if self.active >= self.overload_high:
            self.overloaded = True
            if self.metrics:
                self.metrics.overload_last_opened.set_to_current_time()
                self.metrics.overload_open.set(1)
            record(
                "admission",
                "open",
                started,
                event="ADMISSION_REJECTED",
                level="WARNING",
                mode=active_mode,
                category="admission",
                error_code="overload_high_reached",
            )
        wait_s = max(0.0, monotonic() - started)
        if self.metrics is not None:
            self.metrics.admission_wait_seconds.labels(mode=active_mode).observe(wait_s)
        record(
            "admission",
            "ok",
            started,
            event="ADMISSION_ACCEPTED",
            mode=active_mode,
        )

    def _reject_overload(self, active_mode: str, started: float) -> None:
        if self.metrics is not None:
            self.metrics.admission_rejections_total.labels(mode=active_mode).inc()
        record(
            "admission",
            "rejected",
            started,
            event="ADMISSION_REJECTED",
            level="WARNING",
            mode=active_mode,
            category="admission",
            error_code="admission_capacity_exceeded",
            status_code=429,
        )
        raise HTTPException(429, "Generation capacity exceeded")

    def _release_slot(self) -> None:
        self.active = max(0, self.active - 1)
        if self.metrics is not None:
            self.metrics.active_chats.set(self.active)
        if self.overloaded and self.active <= self.overload_low:
            self.overloaded = False
            if self.metrics is not None:
                self.metrics.overload_open.set(0)
        self.slots.release()

    def release(self, pending) -> None:
        if pending:
            drained = asyncio.gather(*pending, return_exceptions=True)
            drained.add_done_callback(lambda _: self._release_slot())
        else:
            self._release_slot()


def _is_dependency_http_error(status_code: int) -> bool:
    """Ne compte que les vraies pannes dépendance (jamais RBAC, 400/422, 409, 404, 429)."""
    return status_code in {502, 503, 504}


def _record_terminal(
    metrics,
    active_mode: str,
    intent: str,
    outcome: str,
    start: float,
    error_code: str = "",
    *,
    event: str = "REQUEST_COMPLETED",
    level: str = "INFO",
    category: str = "",
    status_code: int | None = None,
) -> None:
    if metrics is not None:
        metrics.chat_outcomes_total.labels(
            mode=active_mode, intent=intent or "unknown", outcome=outcome
        ).inc()
        if outcome == "timeout":
            metrics.provider_timeouts_total.labels(mode=active_mode).inc()
        elif outcome == "cancelled":
            metrics.chat_cancellations_total.labels(mode=active_mode).inc()
        elif outcome == "error" and error_code:
            metrics.provider_failures_total.labels(
                mode=active_mode, error_code=error_code
            ).inc()
    record(
        "termination",
        outcome,
        start,
        event=event,
        level=level,
        mode=active_mode,
        intent=intent,
        category=category,
        error_code=error_code,
        status_code=status_code,
    )


async def bounded_chat(capacity: Capacity, factory, req, user, tasks, active_mode: str):
    start = monotonic()
    metrics = capacity.metrics

    # Rate limit local par identité résolue (ne touche jamais le circuit fournisseur).
    capacity.check_rate_limit(user, active_mode, start)

    circuit = capacity.circuits.get(active_mode)
    if active_mode == "sovereign" and capacity.catalog.state != "closed":
        _record_terminal(
            metrics,
            active_mode,
            "",
            "rejected",
            start,
            error_code="circuit_open",
            event="REQUEST_FAILED",
            level="WARNING",
            category="resilience",
            status_code=503,
        )
        raise HTTPException(
            429,
            "Too many requests: vLLM unavailable, circuit open. Retry after recovery.",
            headers={"Retry-After": "30"},
        )
    epoch = None
    if circuit is not None:
        try:
            epoch = circuit.enter()
        except HTTPException:
            _record_terminal(
                metrics,
                active_mode,
                "",
                "rejected",
                start,
                error_code="circuit_open",
                event="REQUEST_FAILED",
                level="WARNING",
                category="resilience",
                status_code=503,
            )
            raise

    try:
        await capacity.acquire(active_mode)
    except HTTPException:
        if circuit is not None:
            circuit.finish(epoch, None)
        raise

    pending = set()
    token = workers.set(pending)
    cutoff = asyncio.get_running_loop().time() + capacity.deadline
    resolved_intent = req.type_demande or ""

    try:
        async with asyncio.timeout_at(cutoff):
            events = await blocking(factory, req, user, tasks)
    except BaseException as exc:
        capacity.release(pending)
        if isinstance(exc, TimeoutError):
            if circuit is not None:
                circuit.finish(epoch, True)
            _record_terminal(
                metrics,
                active_mode,
                resolved_intent,
                "timeout",
                start,
                error_code="gateway_timeout",
                event="PROVIDER_TIMEOUT",
                level="ERROR",
                category="timeout",
                status_code=504,
            )
            raise HTTPException(504, "Preparation timed out") from None
        if isinstance(exc, HTTPException):
            cls = classify_http_status(exc.status_code, str(exc.detail))
            if circuit is not None:
                circuit.finish(epoch, True if cls.counts_as_provider_failure else None)
            outcome = {409: "conflict", 504: "timeout"}.get(exc.status_code, "error")
            _record_terminal(
                metrics,
                active_mode,
                resolved_intent,
                outcome,
                start,
                error_code=cls.error_code,
                event="AUTHORIZATION_DENIED" if exc.status_code in {401, 403} else "REQUEST_FAILED",
                level=cls.level,
                category=cls.category,
                status_code=exc.status_code,
            )
        elif isinstance(exc, asyncio.CancelledError):
            if circuit is not None:
                circuit.finish(epoch, None)
            _record_terminal(
                metrics,
                active_mode,
                resolved_intent,
                "cancelled",
                start,
                error_code="CLIENT_CANCELLATION",
                event="STREAM_CANCELLED",
                level="INFO",
                category="client",
            )
        else:
            if circuit is not None:
                circuit.finish(epoch, True)
            _record_terminal(
                metrics,
                active_mode,
                resolved_intent,
                "error",
                start,
                error_code="APPLICATION_FAILURE",
                event="PROVIDER_FAILED",
                level="ERROR",
                category="application",
                status_code=500,
            )
        raise
    finally:
        workers.reset(token)

    async def guarded():
        nonlocal resolved_intent
        token = workers.set(pending)
        outcome = "cancelled"
        error_code = ""
        event_name = "STREAM_CANCELLED"
        level = "INFO"
        category = ""
        status_code: int | None = None
        dep_failed: bool | None = None
        try:
            while True:
                try:
                    async with asyncio.timeout_at(cutoff):
                        kind, data = await anext(events)
                except StopAsyncIteration:
                    break
                if kind == "meta" and isinstance(data, dict):
                    resolved_intent = str(data.get("intent") or resolved_intent)
                if kind == "done":
                    is_blocked = data.get("verdict_securite") == "BLOCKED"
                    outcome = "blocked" if is_blocked else "success"
                    event_name = "REQUEST_COMPLETED"
                    level = "WARNING" if is_blocked else "INFO"
                    category = "security" if is_blocked else ""
                    error_code = "SECURITY_BLOCKED" if is_blocked else ""
                    dep_failed = None if is_blocked else False
                yield kind, data
        except TimeoutError:
            outcome = "timeout"
            error_code = "gateway_timeout"
            event_name = "PROVIDER_TIMEOUT"
            level = "ERROR"
            category = "timeout"
            status_code = 504
            dep_failed = True
            raise HTTPException(504, "Generation timed out") from None
        except HTTPException as exc:
            cls = classify_http_status(exc.status_code, str(exc.detail))
            outcome = {409: "conflict", 504: "timeout"}.get(exc.status_code, "error")
            error_code = cls.error_code
            event_name = "PROVIDER_FAILED" if cls.counts_as_provider_failure else "REQUEST_FAILED"
            level = cls.level
            category = cls.category
            status_code = exc.status_code
            dep_failed = True if cls.counts_as_provider_failure else None
            raise
        except asyncio.CancelledError:
            outcome = "cancelled"
            error_code = "CLIENT_CANCELLATION"
            event_name = "STREAM_CANCELLED"
            level = "INFO"
            category = "client"
            dep_failed = None
            raise
        except Exception:
            outcome = "error"
            error_code = "STREAM_FAILURE"
            event_name = "STREAM_FAILED"
            level = "ERROR"
            category = "stream"
            status_code = 500
            dep_failed = True
            raise
        finally:
            try:
                await events.aclose()
            finally:
                if circuit is not None:
                    circuit.finish(epoch, dep_failed)
                workers.reset(token)
                capacity.release(pending)
                _record_terminal(
                    metrics,
                    active_mode,
                    resolved_intent,
                    outcome,
                    start,
                    error_code=error_code,
                    event=event_name,
                    level=level,
                    category=category,
                    status_code=status_code,
                )

    return guarded()
