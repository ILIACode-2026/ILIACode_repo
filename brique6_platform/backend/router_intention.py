import re

from .config import SETTINGS


def detecter_type(question):
    for intent, pattern in (
        (
            "agent_outil",
            r"run|lance|شغل|chgh?el|corrig|fix|répar|selleh|صلح|صلّح|search|cherche",
        ),
        ("tests", r"test|اختبار|جرّب|jerr?eb"),
        ("fonction", r"fonction|function|write|implément|kteb|كتب|دالة"),
    ):
        if re.search(pattern, question, re.I):
            return intent
    return "explication"


def parameters(intent):
    from brique2_serving.client_vllm import charger_reglages

    return charger_reglages(SETTINGS)[intent]
