import asyncio
import json
import os
from typing import Literal

import httpx
from fastapi import HTTPException
from pydantic import BaseModel, Field

from . import mocks
from .audit import clean, log, sanitize_fields
from .config import SETTINGS, Intent, Role, mode, unavailable
from .memory_manager import save_summary
from .router_intention import parameters


class Chat(BaseModel):
    session_id: str
    role: Role
    question: str = Field(min_length=1, max_length=8000)
    language: Literal["en", "fr", "darija"] = "en"
    type_demande: Intent | None = None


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
            await asyncio.sleep(0.12)
        for i in range(0, len(result["reponse"]), 8):
            await asyncio.sleep(0.055)
            yield "delta", result["reponse"][i : i + 8]
        yield "result", result

    async def summarize(self, previous, q, answer):
        return (previous + " " + q + " " + answer.split("```")[0]).strip()[-1200:]


class DemoProvider:
    def prepare(self, req):
        if req.question not in mocks.PROMPTS.values():
            raise HTTPException(
                400, "External API testing accepts only the supplied synthetic prompts."
            )
        if os.getenv("B6_EXTERNAL_AUTHORIZED") != "1" or not all(
            os.getenv(k) for k in ("B6_API_URL", "B6_API_MODEL")
        ):
            raise unavailable("authorized external API configuration")
        return req.question, mocks.guard(req.question, req.role)

    async def completion(self, messages, params):
        url = os.environ["B6_API_URL"].rstrip("/") + "/chat/completions"
        headers = {"Authorization": "Bearer " + os.getenv("B6_API_KEY", "")}
        payload = {
            "model": os.environ["B6_API_MODEL"],
            "messages": messages,
            "stream": True,
            **params,
        }
        async with httpx.AsyncClient(timeout=60) as client:
            async with client.stream(
                "POST", url, json=payload, headers=headers
            ) as response:
                response.raise_for_status()
                async for line in response.aiter_lines():
                    if not line.startswith("data:"):
                        continue
                    data = line[5:].strip()
                    if data == "[DONE]":
                        return
                    choices = json.loads(data)["choices"]
                    if choices and choices[0]["delta"].get("content"):
                        yield choices[0]["delta"]["content"]
                raise unavailable("incomplete provider stream")

    async def generate(self, req, q, intent, row):
        messages = [
            {
                "role": "system",
                "content": "Review this synthetic Python function. " + mocks.ORIGINAL,
            },
            {"role": "system", "content": "Previous discussion: " + row["summary"]},
            {"role": "user", "content": q},
        ]
        answer = ""
        async for chunk in self.completion(messages, parameters(intent)):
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
                "content": "Summarize the following synthetic discussion in 150 words.",
            },
            {"role": "user", "content": previous + "\n" + q + "\n" + answer},
        ]
        return "".join(
            [
                s
                async for s in self.completion(
                    messages, {"temperature": 0.1, "max_tokens": 200}
                )
            ]
        )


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
        log(row["user_id"], row["role"], "summary_failed", {})
