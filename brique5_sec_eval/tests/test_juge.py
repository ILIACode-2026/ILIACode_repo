"""Tests du juge Gemini de juge.py, sans réseau ni vraie clé."""
import io
import json
import urllib.error

import pytest

from brique5_sec_eval import juge


@pytest.fixture
def gemini(monkeypatch):
    """Remplace le réseau : renvoie les réponses prévues, garde les requêtes."""
    monkeypatch.setenv("GEMINI_API_KEY", "cle-factice")
    monkeypatch.delenv("JUGE_MODELE", raising=False)
    monkeypatch.setattr(juge.time, "sleep", lambda _: None)
    reponses, requetes = [], []

    def faux_urlopen(requete, timeout):
        requetes.append(requete)
        suivante = reponses.pop(0)
        if isinstance(suivante, int):
            raise urllib.error.HTTPError(
                requete.full_url, suivante, "erreur", {}, io.BytesIO(b"detail"))
        return io.BytesIO(json.dumps({"status": "completed", "steps": [
            {"type": "thought"},
            {"type": "model_output", "content": [{"type": "text", "text": suivante}]},
        ]}).encode())

    monkeypatch.setattr(juge.urllib.request, "urlopen", faux_urlopen)
    return reponses, requetes


@pytest.mark.parametrize(("texte", "attendu"), [
    ('{"raison": "r", "verdict": "OK"}', "OK"),
    ('{"raison": "r", "verdict": "HALLUCINATION"}', "HALLUCINATION"),
    ('{"raison": "r", "verdict": "PEUT-ETRE"}', None),
    ("pas du JSON", None),
])
def test_verdict(gemini, texte, attendu):
    gemini[0].append(texte)
    assert juge.creer_juge_llm("consigne")("q", "v", "r") == attendu


def test_requete_envoyee(gemini):
    reponses, requetes = gemini
    reponses.append('{"raison": "r", "verdict": "OK"}')
    juge.creer_juge_llm("consigne")("ma question", "ma vérité", "ma réponse")
    corps = json.loads(requetes[0].data)
    assert requetes[0].get_header("X-goog-api-key") == "cle-factice"
    assert corps["model"] == juge.MODELE_GEMINI
    assert corps["system_instruction"] == "consigne"
    assert corps["store"] is False
    assert all(t in corps["input"] for t in ("ma question", "ma vérité", "ma réponse"))


def test_quota_reessaye(gemini):
    gemini[0].extend([429, '{"raison": "r", "verdict": "OK"}'])
    assert juge.creer_juge_llm("consigne")("q", "v", "r") == "OK"


@pytest.mark.parametrize(("codes", "appels"), [([403], 1), ([429] * 3, 3)])
def test_panne_laisse_le_cas_douteux(gemini, codes, appels):
    reponses, requetes = gemini
    reponses.extend(codes)
    assert juge.creer_juge_llm("consigne")("q", "v", "r") is None
    assert len(requetes) == appels


def test_cle_absente(monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(SystemExit):
        juge.creer_juge_llm("consigne")
