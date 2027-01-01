from contextvars import ContextVar
from time import monotonic
from uuid import uuid4

from starlette.responses import JSONResponse

from .errors import classify_http_status
from .technical_logging import ingress, record, request_id

resources = ContextVar("b6_resources", default=None)


def _route_template(scope) -> str:
    route = scope.get("route")
    path = getattr(route, "path", None)
    if isinstance(path, str) and path:
        return path
    raw_path = scope.get("path", "")
    # Never expose arbitrary unmatched paths as unbounded metric labels.
    if raw_path in {
        "/health",
        "/api/health",
        "/api/ready",
        "/api/status",
        "/api/provider/check",
        "/metrics",
    }:
        return raw_path
    return "unmatched"


class RequestContext:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        path = scope.get("path", "")
        is_scrape = path == "/metrics"
        rid = str(uuid4())
        state = scope["app"].state
        metrics = getattr(state, "metrics", None)
        runtime = resources.set(state)
        token = request_id.set(rid)
        started_at = monotonic()
        clock = ingress.set(started_at)
        started = False
        status_code = 500
        raw_method = scope.get("method")
        method = (
            raw_method
            if raw_method in {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}
            else "OTHER"
        )

        if metrics is not None and not is_scrape:
            metrics.http_inflight_requests.inc()

        async def traced(message):
            nonlocal started, status_code
            if message["type"] == "http.response.start":
                started = True
                status_code = int(message.get("status", 500))
                message["headers"] = [
                    *message["headers"],
                    (b"x-request-id", rid.encode()),
                ]
            await send(message)

        try:
            await self.app(scope, receive, traced)
        except Exception:
            status_code = 500
            if started:
                raise
            await JSONResponse(
                {"detail": "Platform integration unavailable"}, status_code=500
            )(scope, receive, traced)
        finally:
            if metrics is not None and not is_scrape:
                elapsed = max(0.0, monotonic() - started_at)
                route = _route_template(scope)
                metrics.http_inflight_requests.dec()
                metrics.http_requests_total.labels(
                    method=method, route=route, status=str(status_code)
                ).inc()
                metrics.http_request_duration_seconds.labels(
                    method=method, route=route
                ).observe(elapsed)
                if status_code >= 400:
                    cls = classify_http_status(status_code)
                    metrics.request_errors_total.labels(
                        category=cls.category,
                        error_code=cls.error_code,
                        route=route,
                    ).inc()
                    if status_code in (401, 403):
                        metrics.security_last.labels(kind=str(status_code)).set_to_current_time()
                    event_name = (
                        "VALIDATION_FAILED"
                        if status_code == 422
                        else "AUTHORIZATION_DENIED"
                        if status_code in (401, 403)
                        else "REQUEST_FAILED"
                    )
                    record(
                        "http",
                        "error",
                        started_at,
                        event=event_name,
                        level=cls.level,
                        method=method,
                        route=route,
                        status_code=status_code,
                        category=cls.category,
                        error_code=cls.error_code,
                    )
            resources.reset(runtime)
            ingress.reset(clock)
            request_id.reset(token)
