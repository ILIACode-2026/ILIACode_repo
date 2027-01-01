"""Classification technique centralisée des erreurs API et applicatives B6.

Toutes les valeurs retournées sont bornées et sûres pour les logs JSON et labels Prometheus.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ErrorClassification:
    category: str
    error_code: str
    level: str
    counts_as_provider_failure: bool = False


def classify_http_status(status_code: int, detail: str = "") -> ErrorClassification:
    """Classe une réponse HTTP >= 400 sans jamais exposer le texte brut non borné."""
    lower = (detail or "").lower()
    if status_code == 400:
        return ErrorClassification("client", "bad_request", "WARNING")
    if status_code == 401:
        return ErrorClassification("auth", "unauthorized", "WARNING")
    if status_code == 403:
        return ErrorClassification("auth", "forbidden", "WARNING")
    if status_code == 404:
        return ErrorClassification("client", "not_found", "INFO")
    if status_code == 409:
        return ErrorClassification("conflict", "session_conflict", "WARNING")
    if status_code == 422:
        return ErrorClassification("validation", "validation_error", "WARNING")
    if status_code == 429:
        if "rate limit" in lower and "upstream" not in lower and "external api" not in lower:
            return ErrorClassification("rate_limit", "rate_limit_exceeded", "WARNING")
        if "external api" in lower or "upstream" in lower:
            return ErrorClassification("upstream_rate_limit", "upstream_rate_limit", "WARNING")
        return ErrorClassification("admission", "admission_capacity_exceeded", "WARNING")
    if status_code == 500:
        return ErrorClassification("server", "internal_server_error", "ERROR")
    if status_code == 502:
        return ErrorClassification(
            "dependency", "bad_gateway", "ERROR", counts_as_provider_failure=True
        )
    if status_code == 503:
        if "circuit open" in lower:
            return ErrorClassification("resilience", "circuit_open", "WARNING")
        return ErrorClassification(
            "dependency", "dependency_unavailable", "ERROR", counts_as_provider_failure=True
        )
    if status_code == 504:
        return ErrorClassification(
            "timeout", "gateway_timeout", "ERROR", counts_as_provider_failure=True
        )
    if 400 <= status_code < 500:
        return ErrorClassification("client", f"http_{status_code}", "WARNING")
    return ErrorClassification(
        "server", f"http_{status_code}", "ERROR", counts_as_provider_failure=True
    )


def classify_outcome(outcome: str) -> ErrorClassification:
    """Classe une issue terminale de chat/stream."""
    mapping = {
        "blocked": ErrorClassification("security", "SECURITY_BLOCKED", "WARNING"),
        "cancelled": ErrorClassification("client", "CLIENT_CANCELLATION", "INFO"),
        "timeout": ErrorClassification(
            "timeout", "gateway_timeout", "ERROR", counts_as_provider_failure=True
        ),
        "conflict": ErrorClassification("conflict", "session_conflict", "WARNING"),
        "rejected": ErrorClassification("resilience", "circuit_open", "WARNING"),
        "rate_limited": ErrorClassification("rate_limit", "rate_limit_exceeded", "WARNING"),
        "admission_rejected": ErrorClassification(
            "admission", "admission_capacity_exceeded", "WARNING"
        ),
        "stream_error": ErrorClassification(
            "stream", "STREAM_FAILURE", "ERROR", counts_as_provider_failure=True
        ),
        "error": ErrorClassification(
            "application", "APPLICATION_FAILURE", "ERROR", counts_as_provider_failure=True
        ),
    }
    return mapping.get(outcome, ErrorClassification("application", "APPLICATION_FAILURE", "ERROR"))
