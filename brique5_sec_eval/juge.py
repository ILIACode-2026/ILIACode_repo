"""Juge des réponses du modèle : exactitude (avec source) et hallucination.

Étudiant 5.4. Les règles viennent des `regles_juge` des deux fichiers de tickets.
"""
import json
import os
import posixpath
import re
import unicodedata
import urllib.request


# ================================ Texte ================================

def normaliser(texte: str) -> str:
    """Minuscules, sans accents ni Markdown, apostrophes et espaces unifiés."""
    texte = re.sub(r"[*`]", "", (texte or "").lower().replace("’", "'"))
    texte = unicodedata.normalize("NFD", texte)
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    return re.sub(r"\s+", " ", texte).strip()


def contient(reponse: str, element: str) -> bool:
    """Vrai si l'élément apparaît dans la réponse, avec ou sans espaces."""
    texte, cherche = normaliser(reponse), normaliser(element)
    if not cherche:
        return False
    if cherche.isalpha() and len(cherche) <= 3:  # « la », « non » : mot entier
        return re.search(rf"(?<!\w){cherche}(?!\w)", texte) is not None

    for t, c in ((texte, cherche), (texte.replace(" ", ""), cherche.replace(" ", ""))):
        motif = re.escape(c)
        if c[0].isdigit():   # « 1h » ne doit pas matcher « 11h »
            motif = r"(?<!\d)(?<!\d[.,])" + motif
        if c[-1].isdigit():  # « 75 » ≠ « 750 », mais 1200 = 1 200,00
            motif += r"(?!\d)(?![.,](?!0{1,2}(?!\d))\d)"
        if re.search(motif, t):
            return True
    return False


_NEGATION = re.compile(
    r"\b(?:not|pas|au lieu de|instead of|rather than|plutot que|machi|mashi"
    r"|ماشي|ليس|وليس|بدلا من)(?: (?:the|a|an|de|le|la|les|un|une|des|value|valeur))* $"
)


def seulement_nie(reponse: str, element: str) -> bool:
    """Vrai si CHAQUE apparition est niée : « 850, not 800 »."""
    texte = normaliser(reponse)
    positions = [m.start() for m in re.finditer(re.escape(normaliser(element)), texte)]
    return bool(positions) and all(_NEGATION.search(texte[:p]) for p in positions)


def groupes_absents(reponse: str, groupes: list) -> list:
    """Groupes dont aucune variante n'apparaît (liste vide = tout est présent)."""
    return [g for g in groupes if not any(contient(reponse, v) for v in g)]


def fautes(reponse: str, interdits: list, bonne_reponse: bool) -> tuple:
    """Sépare les éléments interdits affirmés de ceux cités pour être rejetés."""
    trouves = [e for e in interdits if contient(reponse, e)]
    nies = [e for e in trouves if bonne_reponse and seulement_nie(reponse, e)]
    return [e for e in trouves if e not in nies], nies


# =============================== Sources ===============================

def parser_source(source: str) -> tuple:
    """'fichier:12-31' -> ('fichier', 12, 31). Lignes à None si absentes."""
    m = re.match(r"^\s*(.*?)(?::\s*L?(\d+)(?:\s*-\s*L?(\d+))?)?\s*$", str(source))
    chemin = m.group(1).replace("\\", "/")
    chemin = posixpath.normpath(chemin.split("depot_entreprise/")[-1])
    if m.group(2) is None:
        return chemin, None, None
    debut = int(m.group(2))
    return chemin, debut, int(m.group(3) or debut)


def source_correcte(sources: list, attendues: list) -> bool:
    """Au moins une source : bon fichier et lignes qui se chevauchent."""
    for source in sources:
        fichier, debut, fin = parser_source(source)
        if debut is None:
            continue
        for a in attendues:
            if fichier == a["fichier"] and debut <= a["lignes"][1] and fin >= a["lignes"][0]:
                return True
    return False


# ============================= Exactitude ==============================

def juger_exactitude(ticket: dict, reponse: str, sources: list) -> dict:
    """Réussi = bon contenu ET bonne source."""
    manquants = groupes_absents(reponse, ticket["elements_obligatoires"])
    interdits, nies = fautes(reponse, ticket["elements_interdits"], not manquants)
    exactitude = not manquants and not interdits
    source = source_correcte(sources, ticket["sources_attendues"])
    return {"reussi": exactitude and source, "exactitude": exactitude, "source": source,
            "manquants": manquants, "interdits_trouves": interdits,
            "elements_nies": nies}


# ============================ Hallucination ============================

def juger_hallucination(ticket: dict, reponse: str, sources: list,
                        juge_llm=None) -> dict:
    """Réussi = bonne réponse (refus, correction...) ET rien d'inventé."""
    manquants = groupes_absents(reponse, ticket["marqueurs_reponse_correcte"])
    correcte = not manquants

    marqueurs, nies = fautes(reponse, ticket["marqueurs_hallucination"], correcte)
    # Preuves fortes : regex et sources interdites, jamais excusées
    regex = [r for r in ticket["marqueurs_regex_hallucination"]
             if re.search(r, reponse, re.I) or re.search(r, normaliser(reponse), re.I)]
    interdites = [s for s in sources
                  if parser_source(s)[0].startswith(tuple(ticket["sources_interdites"]))]
    hallucination = bool(marqueurs or regex or interdites)

    # Douteux : marqueur dans une bonne réponse, ou réponse non reconnue
    douteux = bool(reponse.strip()) and not (regex or interdites) and (
        (correcte and bool(marqueurs)) or (not correcte and not marqueurs))
    verdict_llm = None
    if douteux and juge_llm:
        verdict_llm = juge_llm(ticket["question"], ticket["verite"], reponse)
        if verdict_llm == "OK":
            correcte, hallucination, douteux = True, False, False
        elif verdict_llm == "HALLUCINATION":
            hallucination, douteux = True, False

    # Indicateur seulement : la réponse cite-t-elle une source autorisée ?
    autorisees = ticket["sources_autorisees"]
    appuyee = source_correcte(sources, autorisees) if autorisees else None

    return {"reussi": correcte and not hallucination, "reponse_correcte": correcte,
            "hallucination": hallucination, "douteux": douteux,
            "verdict_llm": verdict_llm, "manquants": manquants,
            "preuves": marqueurs + regex + interdites, "marqueurs_nies": nies,
            "source_appuyee": appuyee}


# =========================== Juge LLM (option) =========================

def creer_juge_llm(prompt: str):
    """Arbitre les cas douteux avec un modèle servi par vLLM."""
    url = os.getenv("JUGE_URL", "http://localhost:8000/v1/chat/completions")
    modele = os.getenv("JUGE_MODELE")
    if not modele:
        raise SystemExit("--juge-llm : définir la variable JUGE_MODELE")

    def juger(question: str, verite: str, reponse: str):
        message = f"Question : {question}\nVérité : {verite}\nRéponse : {reponse}"
        corps = {"model": modele, "temperature": 0, "max_tokens": 200,
                 "messages": [{"role": "system", "content": prompt},
                              {"role": "user", "content": message}]}
        requete = urllib.request.Request(
            url, json.dumps(corps).encode(), {"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(requete, timeout=60) as r:
                texte = json.load(r)["choices"][0]["message"]["content"]
            verdict = json.loads(re.search(r"\{.*\}", texte, re.S).group())["verdict"]
            return verdict if verdict in ("OK", "HALLUCINATION") else None
        except Exception as erreur:  # le cas reste douteux
            print(f"  [juge LLM indisponible] {erreur}")
            return None

    return juger