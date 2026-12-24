import asyncio
import json
import os
from time import monotonic
from typing import Literal

import httpx
from fastapi import HTTPException
from pydantic import BaseModel, Field

from . import mocks
from .audit import clean, log, sanitize_fields
from .config import (
    SETTINGS,
    Intent,
    Role,
    allowed_demo_models,
    api_configured,
    api_key_configured,
    api_max_tokens,
    api_model,
    api_timeout,
    api_url,
    chat_completions_url,
    mode,
    models_url,
    unavailable,
)
from .memory_manager import save_summary
from .router_intention import parameters

LANG_LABELS = {
    "en": "English",
    "fr": "French",
    "darija": "Moroccan Darija",
}


class Chat(BaseModel):
    session_id: str
    role: Role
    question: str = Field(min_length=1, max_length=8000)
    language: Literal["en", "fr", "darija"] = "en"
    type_demande: Intent | None = None
    model: str | None = Field(default=None, max_length=100)
    max_tokens: int | None = Field(default=None, ge=64, le=4096)
    allow_external_free_text: bool = False


class MockProvider:
    def prepare(self, req):
        q = clean(req.question.strip())
        return q, mocks.guard(q, req.role)

    async def generate(self, req, q, intent, row):
        result = mocks.answer(intent, req.language, row["fixed"])
        if any(word in q.casefold() for word in ("summary", "résumé", "recap", "ملخص")):
            result = {
                "reponse": row["summary"]
                or {
                    "en": "No previous discussion.",
                    "fr": "Aucun échange précédent.",
                    "darija": "ما كاين حتى نقاش سابق.",
                }[req.language],
                "sources": [],
                "outils_utilises": [],
                "diff_propose": None,
            }
        for tool in result["outils_utilises"]:
            yield "tool", tool
            await asyncio.sleep(0.1)
        for i in range(0, len(result["reponse"]), 8):
            await asyncio.sleep(0.04)
            yield "delta", result["reponse"][i : i + 8]
        yield "result", result

    async def summarize(self, previous, q, answer):
        return (previous + " " + q + " " + answer.split("```")[0]).strip()[-1200:]


class DemoProvider:
    def _resolve_model(self, requested: str | None) -> str:
        allowed = allowed_demo_models()
        selected = (requested or api_model()).strip()
        if not selected:
            raise unavailable("authorized external API configuration")
        if selected not in allowed:
            raise HTTPException(
                400,
                f"Unsupported demo model '{selected}'. Allowed: {', '.join(allowed)}.",
            )
        return selected

    def _headers(self) -> dict[str, str]:
        headers = {"Content-Type": "application/json"}
        key = os.getenv("B6_API_KEY", "").strip()
        if key:
            headers["Authorization"] = f"Bearer {key}"
        return headers

    def _map_http_error(self, status_code: int) -> HTTPException:
        if status_code == 401:
            return HTTPException(
                502,
                "External API authentication failed (HTTP 401). Verify B6_API_KEY on the backend.",
            )
        if status_code == 402:
            return HTTPException(
                502,
                "External API account balance is insufficient (HTTP 402).",
            )
        if status_code == 429:
            return HTTPException(
                429,
                "External API rate limit reached (HTTP 429). Please retry in a moment.",
            )
        if 400 <= status_code < 500:
            return HTTPException(
                502,
                f"External API rejected the request (HTTP {status_code}).",
            )
        return HTTPException(
            502,
            f"External API upstream error (HTTP {status_code}).",
        )

    def prepare(self, req):
        raw = req.question.strip()
        is_synthetic = req.question in mocks.PROMPTS.values() or raw in mocks.PROMPTS.values()
        if not is_synthetic and not req.allow_external_free_text:
            raise HTTPException(
                400,
                "External API testing accepts only the supplied synthetic prompts unless free-text opt-in is confirmed.",
            )
        if not api_configured():
            raise unavailable("authorized external API configuration")
        self._resolve_model(req.model)
        q = clean(raw)
        return q, mocks.guard(q, req.role)

    async def completion(
        self,
        messages,
        params,
        *,
        model: str | None = None,
        max_tokens: int | None = None,
    ):
        endpoint = chat_completions_url(api_url())
        selected_model = self._resolve_model(model)
        limit = min(
            max_tokens or params.get("max_tokens") or api_max_tokens(),
            api_max_tokens(),
            4096,
        )
        payload = {
            "model": selected_model,
            "messages": messages,
            "stream": True,
            **params,
            "max_tokens": limit,
        }
        timeout = httpx.Timeout(api_timeout(), connect=15.0)
        try:
            async with httpx.AsyncClient(timeout=timeout) as client:
                async with client.stream(
                    "POST", endpoint, json=payload, headers=self._headers()
                ) as response:
                    if response.status_code >= 400:
                        raise self._map_http_error(response.status_code)
                    async for line in response.aiter_lines():
                        if not line or line.startswith(":"):
                            continue
                        if not line.startswith("data:"):
                            continue
                        data = line[5:].strip()
                        if data == "[DONE]":
                            return
                        try:
                            parsed = json.loads(data)
                        except json.JSONDecodeError:
                            continue
                        choices = parsed.get("choices") or []
                        if not choices:
                            continue
                        delta = choices[0].get("delta") or {}
                        # Only consume public content — never expose private reasoning_content.
                        content = delta.get("content")
                        if content:
                            yield content
                    raise unavailable("incomplete provider stream")
        except httpx.TimeoutException as exc:
            raise HTTPException(
                504, "External API request timed out. Please retry."
            ) from exc
        except httpx.RequestError as exc:
            raise HTTPException(
                502, "Unable to reach the configured external API provider."
            ) from exc

    async def check_connectivity(self) -> dict:
        if not api_configured():
            return {
                "reachable": False,
                "mode": "api_demo",
                "status": "Missing B6_EXTERNAL_AUTHORIZED=1, B6_API_URL, or B6_API_MODEL",
                "key_configured": api_key_configured(),
                "latency_ms": None,
                "http_status": None,
            }
        endpoint = models_url(api_url())
        start = monotonic()
        try:
            async with httpx.AsyncClient(timeout=httpx.Timeout(10.0)) as client:
                resp = await client.get(endpoint, headers=self._headers())
            elapsed = round((monotonic() - start) * 1000)
            if resp.status_code == 200:
                return {
                    "reachable": True,
                    "mode": "api_demo",
                    "status": "Connected to external API",
                    "key_configured": api_key_configured(),
                    "latency_ms": elapsed,
                    "http_status": 200,
                }
            err = self._map_http_error(resp.status_code)
            return {
                "reachable": False,
                "mode": "api_demo",
                "status": err.detail,
                "key_configured": api_key_configured(),
                "latency_ms": elapsed,
                "http_status": resp.status_code,
            }
        except httpx.TimeoutException:
            return {
                "reachable": False,
                "mode": "api_demo",
                "status": "Connectivity check timed out",
                "key_configured": api_key_configured(),
                "latency_ms": None,
                "http_status": None,
            }
        except httpx.RequestError:
            return {
                "reachable": False,
                "mode": "api_demo",
                "status": "Network error contacting external API",
                "key_configured": api_key_configured(),
                "latency_ms": None,
                "http_status": None,
            }

    async def generate(self, req, q, intent, row):
        lang_name = LANG_LABELS.get(req.language, "English")
        system_prompt = (
            "You are ILIACode, a concise software engineering assistant running in "
            "external API demonstration mode. Respond in "
            f"{lang_name}. Only the synthetic Python fixture below is provided; "
            "never assume access to private organizational files or run tools.\n\n"
            "Synthetic fixture (`tickets/validation.py`):\n```python\n"
            + mocks.ORIGINAL
            + "```"
        )
        messages = [{"role": "system", "content": system_prompt}]
        if row.get("summary"):
            messages.append(
                {
                    "role": "system",
                    "content": "Previous discussion summary: " + clean(row["summary"]),
                }
            )
        for prev in (row.get("recent_turns") or [])[-4:]:
            messages.append({"role": "user", "content": clean(prev["question"])})
            messages.append(
                {"role": "assistant", "content": clean(prev["reponse"])[:2000]}
            )
        messages.append({"role": "user", "content": q})

        answer = ""
        async for chunk in self.completion(
            messages,
            parameters(intent),
            model=req.model,
            max_tokens=req.max_tokens,
        ):
            answer += chunk
            yield "delta", chunk
        yield (
            "result",
            {
                "reponse": clean(answer),
                "sources": [],
                "outils_utilises": [],
                "diff_propose": None,
            },
        )

    async def summarize(self, previous, q, answer):
        messages = [
            {
                "role": "system",
                "content": "Summarize the following synthetic technical discussion concisely in under 150 words. Preserve key code facts only.",
            },
            {"role": "user", "content": clean(previous + "\n" + q + "\n" + answer)},
        ]
        chunks = [
            s
            async for s in self.completion(
                messages,
                {"temperature": 0.1, "max_tokens": 200},
                max_tokens=200,
            )
        ]
        return clean("".join(chunks))


class SovereignProvider:
    def prepare(self, req):
        try:
            from brique1_nlp.preprocess import preprocess
            from brique3_rag.rag_service import search_rag  # noqa: F401
            from brique4_agent.agent import run_agent  # noqa: F401
            from brique5_sec_eval.garde_entree import check_input
        except ImportError as exc:
            raise unavailable(exc.name or "B1–B5") from exc
        q = clean(preprocess(req.question)["texte_canonicalise"])
        return q, check_input(q, req.role)

    async def generate(self, req, q, intent, row):
        from brique4_agent.agent import run_agent

        result = await asyncio.to_thread(
            run_agent,
            query=q,
            role=req.role,
            type_demande=intent,
            resume_memoire=row["summary"],
        )
        result = sanitize_fields(
            {
                key: result[key]
                for key in ("reponse", "sources", "outils_utilises", "diff_propose")
            }
        )
        for tool in result["outils_utilises"]:
            yield "tool", tool
        yield "delta", result["reponse"]
        yield "result", result

    async def summarize(self, previous, q, answer):
        from brique2_serving.client_vllm import demander

        return await asyncio.to_thread(
            demander,
            [
                {
                    "role": "system",
                    "content": "Summarize technical facts in 150 words.",
                },
                {"role": "user", "content": previous + "\n" + q + "\n" + answer},
            ],
            type_demande="agent_outil",
            max_tokens=200,
            temperature=0.1,
            url_vllm=os.environ["URL_COLAB_VLLM"],
            api_key=os.environ["CLE_ILIACODE"],
            reglages_path=SETTINGS,
        )


def provider():
    return {
        "mock": MockProvider,
        "api_demo": DemoProvider,
        "sovereign": SovereignProvider,
    }[mode()]()


async def update_memory(p, row, rev, q, result):
    try:
        summary = await p.summarize(row["summary"], q, result["reponse"])
        save_summary(row["id"], rev, clean(summary)[:2400])
    except Exception:
        log(
            row["user_id"],
            row["role"],
            "summary_failed",
            {},
            session_id=row["id"],
        )
