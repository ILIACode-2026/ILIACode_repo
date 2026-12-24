import ast
import os
from importlib.util import find_spec

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from . import mocks, routes_chat, routes_memory, routes_metrics, routes_repo
from .config import ROOT, mode

app = FastAPI(title="ILIACode Platform", version="1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv(
        "B6_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000"
    ).split(","),
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE"],
    allow_headers=["Content-Type"],
)
for module in (routes_chat, routes_repo, routes_memory, routes_metrics):
    app.include_router(module.router)


@app.exception_handler(Exception)
async def failure(request: Request, exc: Exception):
    return JSONResponse(
        status_code=503, content={"detail": "Platform integration unavailable"}
    )


@app.get("/api/health")
def health():
    return {"status": "ok"}


def interface(path, name):
    try:
        definitions = ast.parse((ROOT / path).read_text()).body
        return (
            "Interface present"
            if any(
                isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
                and node.name == name
                for node in definitions
            )
            else "Pending"
        )
    except (OSError, SyntaxError):
        return "Unavailable"


@app.get("/api/status")
def status():
    active = mode()
    return {
        "mode": active,
        "prompts": mocks.PROMPTS,
        "integrations": {
            "Model": {
                "mock": "Deterministic simulator",
                "api_demo": "External API testing",
                "sovereign": "Unverified vLLM endpoint",
            }[active],
            "B1 preprocessing": interface("brique1_nlp/preprocess.py", "preprocess"),
            "B3 retrieval": interface("brique3_rag/rag_service.py", "search_rag"),
            "B4 agent": interface("brique4_agent/agent.py", "run_agent"),
            "B5 guard": interface("brique5_sec_eval/garde_entree.py", "check_input")
            if find_spec("numpy")
            else "Requires NumPy",
        },
    }
