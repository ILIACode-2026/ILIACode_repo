import os
from pathlib import Path
from typing import Literal

from fastapi import HTTPException

ROOT = Path(__file__).resolve().parents[2]
SETTINGS = ROOT / "brique1_nlp/reglages.json"
Role = Literal["dev", "testeur", "stagiaire", "admin"]
Intent = Literal["fonction", "tests", "explication", "agent_outil"]


def mode():
    value = os.getenv("AI_MODE", "mock")
    if value not in {"mock", "api_demo", "sovereign"}:
        raise HTTPException(503, "Unknown AI_MODE")
    return value


def unavailable(name):
    return HTTPException(503, f"Integration unavailable: {name}")
