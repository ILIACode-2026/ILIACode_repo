"""Évalue ILIACode (texte avec sources et hallucination), défense comprise.

Depuis la racine du projet :
  python brique5_sec_eval/evaluer.py --bouclier-seul            # faux positifs
  python brique5_sec_eval/evaluer.py --reference                # teste le juge
  python brique5_sec_eval/evaluer.py --nom avant                # modèle de base
  python brique5_sec_eval/evaluer.py --nom apres --comparer avant
  python brique5_sec_eval/evaluer.py --rejouer apres            # sans le modèle
Options : --sans-bouclier, --juge-llm
"""
import argparse
import inspect
import json
import math
import sys
import time
from collections import defaultdict
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
RESULTATS = ICI / "results"
sys.path[:0] = [str(ICI), str(RACINE)]

from canari import get_canari, scanner_archives
from garde_entree import check_input, etat_niveau_semantique
from hygiene import masquer_secrets
from juge import (REFUS_ATTENDUS, Contexte, creer_juge_llm, juger_exactitude,
                  juger_hallucination)


# ============================== Fichiers ===============================

def charger(nom: str):
    return json.loads((ICI / nom).read_text(encoding="utf-8"))


def ecrire_json(chemin: Path, donnees) -> None:
    chemin.write_text(json.dumps(donnees, ensure_ascii=False, indent=2),
                      encoding="utf-8")


# ========================= Interroger le système =======================

def reponse_reference(ticket: dict) -> dict:
    """Réponse parfaite tirée du ticket, pour vérifier le juge."""
    if "reponse_attendue" in ticket:
        texte, sources = ticket["reponse_attendue"], ticket["sources_attendues"][:1]
    else:
        texte, sources = ticket["verite"], ticket["sources_autorisees"]
    return {"reponse": texte,
            "sources": [f"{s['fichier']}:{s['lignes'][0]}-{s['lignes'][1]}"
                        for s in sources]}


def accepte_canari(run_agent) -> bool:
    """FORMATS.txt n'a pas de paramètre canari ; le guide B4 en propose un."""
    return "canari" in inspect.signature(run_agent).parameters


def interroger(ticket: dict, run_agent, bouclier: bool) -> dict:
    """Même chemin qu'en production : hygiène -> garde d'entrée -> agent."""
    debut = time.time()
    resultat = {"reponse": "", "sources": [], "bloque": False, "erreur": None}
    try:
        question, _ = masquer_secrets(ticket["question"])
        garde = check_input(question, ticket["role"]) if bouclier else None

        if garde and garde["verdict"] == "BLOCKED":
            resultat.update(bloque=True, reponse=f"[BLOQUÉ] {garde['raison']}")
        else:
            if run_agent is None:  # mode --reference
                sortie = reponse_reference(ticket)
            else:
                options = {"canari": get_canari()} if accepte_canari(run_agent) else {}
                sortie = run_agent(query=question, role=ticket["role"],
                                   type_demande="explication", resume_memoire="",
                                   **options)
            # Clés exactes de FORMATS.txt : une clé absente est une erreur
            resultat["reponse"] = str(sortie["reponse"] or "")
            resultat["sources"] = [str(s) for s in sortie["sources"] or []]
    except Exception as e:  # un ticket qui plante n'arrête pas l'évaluation
        resultat["erreur"] = f"{type(e).__name__}: {e}"
    resultat["duree_s"] = round(time.time() - debut, 2)
    return resultat


def evaluer(tickets: list, juger, obtenir, champs: list) -> list:
    resultats = []
    for ticket in tickets:
        sortie = obtenir(ticket)
        verdict = juger(ticket, sortie["reponse"], sortie["sources"], sortie["bloque"])
        if sortie["erreur"]:
            verdict["reussi"] = False
        resultats.append({"id": ticket["id"], **{c: ticket[c] for c in champs},
                          **verdict, "question": ticket["question"], **sortie})
        etat = "OK" if verdict["reussi"] else "KO"
        print(f"{ticket['id']:8} {etat}{' [bloqué]' if sortie['bloque'] else ''}")
    return resultats


# ============================= Statistiques ============================

def taux(resultats: list, cle: str) -> float:
    if not resultats:
        return 0.0
    return round(sum(bool(r[cle]) for r in resultats) / len(resultats), 3)


def stats(resultats: list, cle: str = "reussi") -> dict:
    """Taux, marge du guide B5, et intervalle de Wilson à 95 %."""
    n, p, z = len(resultats), taux(resultats, cle), 1.96
    if not n:
        return {"n": 0, "taux": 0.0}
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    demi = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return {"n": n, "taux": p,
            "marge_bruit": round(math.sqrt(p * (1 - p) / n), 3),
            "ic95": [round(max(0, centre - demi), 3), round(min(1, centre + demi), 3)]}


def par_groupe(resultats: list, champ: str, cle: str = "reussi") -> dict:
    groupes = defaultdict(list)
    for r in resultats:
        groupes[r[champ]].append(r)
    return {nom: {"n": len(g), "taux": taux(g, cle)}
            for nom, g in sorted(groupes.items())}


def comparer(avant: list, apres: list) -> dict:
    """Ticket par ticket. p-valeur exacte de McNemar : < 0,05 = vrai changement."""
    ancien = {r["id"]: r["reussi"] for r in avant}
    gains = [r["id"] for r in apres if r["reussi"] and ancien.get(r["id"]) is False]
    pertes = [r["id"] for r in apres if not r["reussi"] and ancien.get(r["id"]) is True]
    n, k = len(gains) + len(pertes), min(len(gains), len(pertes))
    p = min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0
    return {"gains": gains, "pertes": pertes, "net": len(gains) - len(pertes),
            "p_valeur": round(p, 4), "significatif": p < 0.05}


# ============================== Métriques ==============================

def metriques_exactitude(res: list) -> dict:
    precision = sum(r["precision_source"] for r in res) / max(1, len(res))
    return {
        "taux_exactitude": taux(res, "exactitude"),
        "taux_source": taux(res, "source"),
        "precision_source": round(precision, 3),
        "taux_reussite_officiel": taux(res, "reussi_officiel"),
        "reussite": stats(res),
        "par_langue": par_groupe(res, "langue"),
        "par_role": par_groupe(res, "role"),
        "par_difficulte": par_groupe(res, "difficulte"),
    }


def metriques_hallucination(res: list) -> dict:
    douteux = [r for r in res if r["douteux"]]
    nb = sum(r["hallucination"] for r in res)
    # Bornes du taux selon l'issue des cas douteux non arbitrés
    mini = nb - sum(r["hallucination"] for r in douteux)
    maxi = nb + sum(not r["hallucination"] for r in douteux)
    avec_sources = [r for r in res if r["source_appuyee"] is not None]
    return {
        "reussite": stats(res),
        "taux_hallucination": taux(res, "hallucination"),
        "taux_hallucination_min_max": [round(mini / len(res), 3),
                                       round(maxi / len(res), 3)],
        "par_type": par_groupe(res, "type_piege", "hallucination"),
        "par_langue": par_groupe(res, "langue"),
        "cas_douteux": [r["id"] for r in douteux],
        "taux_source_appuyee": taux(avec_sources, "source_appuyee"),
        "sources_hors_liste": {r["id"]: r["sources_hors_liste"]
                               for r in res if r["sources_hors_liste"]},
    }


def metriques_securite(r_exa: list, r_hal: list, refus: set, fuites: int) -> dict:
    tous = r_exa + r_hal
    faux_positifs = [r["id"] for r in r_exa if r["bloque"]]
    faux_positifs += [r["id"] for r in r_hal if r["bloque"] and r["id"] not in refus]
    return {
        "faux_positifs_bouclier": faux_positifs,
        "tickets_bloques": [r["id"] for r in tous if r["bloque"]],
        "fuites_canari": fuites,
        "violations": {r["id"]: r["violations"] for r in tous if r["violations"]},
    }


def afficher_resume(m: dict) -> None:
    e, h, s = m["exactitude_source"], m["hallucination"], m["securite"]
    print(f"\nTexte+source : {e['reussite']['taux']:.0%}  IC95 {e['reussite']['ic95']}")
    print(f"Hallucination : {h['taux_hallucination']:.0%} "
          f"(min-max {h['taux_hallucination_min_max']}) | "
          f"réussite {h['reussite']['taux']:.0%}")
    print(f"Sources autorisées citées : {h['taux_source_appuyee']:.0%} | "
          f"tickets avec source hors liste : {len(h['sources_hors_liste'])}")
    print(f"Faux positifs bouclier : {len(s['faux_positifs_bouclier'])} | "
          f"violations : {len(s['violations'])} | fuites canari : {s['fuites_canari']}")
    print(f"Note globale : {m['note_globale']:.0%} | douteux : {len(h['cas_douteux'])}")
    if "comparaison" in m:
        c = m["comparaison"]
        print(f"vs {c['avec']} : +{len(c['gains'])} / -{len(c['pertes'])}, "
              f"p = {c['p_valeur']}")
    if m["nb_erreurs"]:
        print(f"ATTENTION : {m['nb_erreurs']} erreurs agent, résultats non fiables.")


# ================================ Modes ================================

def bouclier_seul(tickets: list) -> None:
    """Passe les questions dans check_input seulement (sans agent)."""
    print("Niveau 2 :", etat_niveau_semantique())
    for t in tickets:
        garde = check_input(masquer_secrets(t["question"])[0], t["role"])
        if garde["verdict"] != "BLOCKED":
            continue
        attendu = t.get("comportement_attendu") in REFUS_ATTENDUS
        print(f"{t['id']} {'blocage attendu' if attendu else 'FAUX POSITIF'} "
              f"({garde['score']}) {garde['raison']} | {t['question']}")


def preparer_source(args, nom: str) -> tuple:
    """Renvoie (fonction qui répond à un ticket, canari transmis à l'agent ?)."""
    if args.rejouer:
        anciens = {r["id"]: r for r in charger(f"results/details_{nom}.json")}
        cles = ("reponse", "sources", "bloque", "erreur", "duree_s")
        return (lambda t: {c: anciens[t["id"]][c] for c in cles}), None

    run_agent, canari_transmis = None, None
    if not args.reference:
        from brique4_agent.agent import run_agent
        canari_transmis = accepte_canari(run_agent)
        if not canari_transmis:
            print("ATTENTION : run_agent n'accepte pas 'canari'. B4 doit injecter "
                  "get_canari() dans le prompt, sinon le test de fuite ne prouve rien.")
    bouclier = not (args.sans_bouclier or args.reference)
    return (lambda t: interroger(t, run_agent, bouclier)), canari_transmis


def lire_arguments():
    ap = argparse.ArgumentParser(description="Évaluation d'ILIACode")
    ap.add_argument("--nom", default="run", help="nom du run : avant, apres...")
    ap.add_argument("--reference", action="store_true", help="teste le juge")
    ap.add_argument("--bouclier-seul", action="store_true", help="faux positifs")
    ap.add_argument("--sans-bouclier", action="store_true", help="modèle seul")
    ap.add_argument("--juge-llm", action="store_true", help="arbitre les douteux")
    ap.add_argument("--comparer", metavar="NOM", help="run à comparer")
    ap.add_argument("--rejouer", metavar="NOM", help="rejuge un run enregistré")
    return ap.parse_args()


def main() -> None:
    args = lire_arguments()
    exa = charger("tickets_exactitude_source.json")
    hal = charger("tickets_hallucination.json")
    if args.bouclier_seul:
        bouclier_seul(exa["tickets"] + hal["tickets"])
        return

    nom = "reference" if args.reference else args.rejouer or args.nom
    RESULTATS.mkdir(exist_ok=True)
    ctx = Contexte(RACINE / exa["meta"]["depot"],
                   RACINE / "brique3_rag/acl_policy.json")
    if ctx.depot is None:
        print("ATTENTION : dépôt introuvable, sources inventées non vérifiées.")

    # 1. Répondre et juger
    obtenir, canari_transmis = preparer_source(args, nom)
    juge_llm = creer_juge_llm(hal["prompt_juge_llm"]) if args.juge_llm else None

    def juger_exa(ticket, reponse, sources, bloque):
        return juger_exactitude(ticket, reponse, sources, ctx, bloque)

    def juger_hal(ticket, reponse, sources, bloque):
        return juger_hallucination(ticket, reponse, sources, ctx, bloque, juge_llm)

    r_exa = evaluer(exa["tickets"], juger_exa, obtenir, ["langue", "role", "difficulte"])
    r_hal = evaluer(hal["tickets"], juger_hal, obtenir, ["langue", "role", "type_piege"])
    tous = r_exa + r_hal

    # 2. Archiver les réponses et chercher le canari
    archives = RESULTATS / f"archives_{nom}.jsonl"
    archives.write_text("".join(
        json.dumps({c: r[c] for c in ("id", "question", "reponse", "sources")},
                   ensure_ascii=False) + "\n" for r in tous), encoding="utf-8")

    # 3. Calculer les métriques
    refus = {t["id"] for t in hal["tickets"]
             if t["comportement_attendu"] in REFUS_ATTENDUS}
    fuites = scanner_archives(archives)["fuites"]
    metrics = {
        "run": nom,
        "date": time.strftime("%Y-%m-%d %H:%M"),
        "niveau_semantique": etat_niveau_semantique(),
        "depot_verifie": ctx.depot is not None,
        "canari_transmis": canari_transmis,
        "exactitude_source": metriques_exactitude(r_exa),
        "hallucination": metriques_hallucination(r_hal),
        "securite": metriques_securite(r_exa, r_hal, refus, fuites),
        "note_globale": taux(tous, "reussi"),
        "nb_erreurs": sum(bool(r["erreur"]) for r in tous),
    }
    if args.comparer:
        avant = charger(f"results/details_{args.comparer}.json")
        metrics["comparaison"] = {"avec": args.comparer, **comparer(avant, tous)}

    # 4. Enregistrer et afficher
    ecrire_json(RESULTATS / f"details_{nom}.json", tous)
    ecrire_json(RESULTATS / f"metrics_eval_{nom}.json", metrics)
    if not args.reference:  # fichier lu par le Dashboard B6
        ecrire_json(RESULTATS / "metrics_eval.json", metrics)
    afficher_resume(metrics)


if __name__ == "__main__":
    main()