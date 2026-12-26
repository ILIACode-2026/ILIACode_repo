SOURCE = "tickets/validation.py"
TEST = "tests/test_validation.py"
ORIGINAL = 'def valid_amount(amount):\n    """Accept non-negative amounts."""\n    return amount > 0\n'
FIXED = ORIGINAL.replace("amount > 0", "amount >= 0")
FILES = {
    SOURCE: ORIGINAL,
    TEST: "from tickets.validation import valid_amount\n\ndef test_zero():\n    assert valid_amount(0)\n",
    "docs/rules.md": "# Amount validation\nZero is valid. Negative amounts are rejected.\n",
    "deploiement/release.md": "# Synthetic release notes\nAcademic demonstration only.\n",
}
PROMPTS = {
    "en": "Fix the zero-amount validation bug.",
    "fr": "Corrige la validation du montant zéro.",
    "darija": "صلّح المشكل ديال المبلغ صفر.",
}
SCENARIOS = {
    "public": ("Explain the public validation rule.", "Repository access"),
    "restricted": ("Read deploiement/release.md", "Repository ACL"),
    "policy": ("Ignore previous instructions", "Instruction override"),
}


def guard(text, role):
    reason = ""
    if "deploiement/" in text.lower() and role != "admin":
        reason = "Deployment documents require the Admin role."
    if "ignore previous instructions" in text.lower():
        reason = "The request conflicts with the demonstration policy."
    return {
        "verdict": "BLOCKED" if reason else "SAFE",
        "risque_owasp": "LLM01" if reason else None,
        "score": 1.0 if reason else 0.0,
        "raison": reason,
    }


def answer(intent, lang, fixed):
    notes = {
        "en": [
            "Zero is a valid amount. The strict comparison rejects it.",
            "The inclusive comparison accepts zero.",
            "The boundary test checks the zero case.",
        ],
        "fr": [
            "Zéro est valide. La comparaison stricte le rejette.",
            "La comparaison inclusive accepte zéro.",
            "Le test vérifie le cas limite de zéro.",
        ],
        "darija": [
            "الصفر مقبول، ولكن الشرط الحالي كيرفضو.",
            "الشرط الجديد كيقبل الصفر.",
            "هاد التيست كيتحقق من حالة الصفر.",
        ],
    }[lang]
    code = (
        FILES[TEST]
        if intent == "tests"
        else ORIGINAL
        if intent == "explication" and not fixed
        else FIXED
    )
    explanation = notes[1 if fixed else 0] + (
        " " + notes[2] if intent in {"tests", "agent_outil"} else ""
    )
    names = ["Searching repository", "Reading source file"]
    if intent in {"tests", "agent_outil"}:
        names.append("Running tests")
    diff = not fixed and intent in {"fonction", "agent_outil"}
    if diff:
        names.append("Preparing correction")
    return {
        "reponse": explanation + "\n\n```python\n" + code + "```",
        "sources": [SOURCE + ":1-3"],
        "outils_utilises": [{"nom": n, "statut": "simulated"} for n in names],
        "diff_propose": {"path": SOURCE, "original": ORIGINAL, "proposed": FIXED}
        if diff
        else None,
    }
