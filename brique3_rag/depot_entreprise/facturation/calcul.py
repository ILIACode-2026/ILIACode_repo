"""Moteur de facturation fictif conforme aux règles de démonstration AtlasCorp."""

from __future__ import annotations

import csv
import io
import re
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any, Iterable, Mapping, Sequence


CENTIME = Decimal("0.01")
TAUX_TVA_MAROC = {
    "normal": Decimal("0.20"),
    "transport": Decimal("0.14"),
    "energie": Decimal("0.10"),
    "eau": Decimal("0.07"),
    "exonere": Decimal("0.00"),
}
TAUX_CHANGE_MAD = {
    "MAD": Decimal("1.0000"),
    "EUR": Decimal("10.8500"),
    "USD": Decimal("9.9500"),
}
CODES_PROMO = {
    "ATLAS10": Decimal("0.10"),
    "FIDELITE5": Decimal("0.05"),
    "ENTERPRISE12": Decimal("0.12"),
}
PLANS_SAAS_MAD = {
    "STARTER": Decimal("990.00"),
    "BUSINESS": Decimal("2900.00"),
    "ENTERPRISE": Decimal("9500.00"),
}
COMPTES_CGNC = {
    "client": "3421",
    "tva_collectee": "4455",
    "vente_service": "7124",
    "banque": "5141",
}


@dataclass(frozen=True)
class LigneFacture:
    """Ligne de facture en monnaie dirham."""

    libelle: str
    quantite: Decimal
    prix_unitaire_ht: Decimal
    taux_tva: Decimal


def decimaliser(valeur: Any) -> Decimal:
    """Convertit une valeur numérique en Decimal sans passer par un float."""
    if isinstance(valeur, bool):
        raise TypeError("un booléen n'est pas un montant")
    try:
        resultat = valeur if isinstance(valeur, Decimal) else Decimal(str(valeur))
    except (InvalidOperation, TypeError, ValueError) as erreur:
        raise ValueError("montant numérique invalide") from erreur
    if not resultat.is_finite():
        raise ValueError("montant fini attendu")
    return resultat


def arrondir_monnaie(valeur: Any) -> Decimal:
    """Arrondit une valeur au centime selon la règle commerciale usuelle."""
    return decimaliser(valeur).quantize(CENTIME, rounding=ROUND_HALF_UP)


def calculer_ttc(
    montant_ht: Any,
    taux_tva: Any = Decimal("0.20"),
) -> Decimal:
    """Calcule le TTC à partir d'un montant HT et d'un taux décimal."""
    ht, taux = decimaliser(montant_ht), decimaliser(taux_tva)
    if ht < 0:
        raise ValueError("le montant hors taxe ne peut pas être négatif")
    if not Decimal("0") <= taux <= Decimal("1"):
        raise ValueError("le taux de TVA doit être compris entre 0 et 1")
    return arrondir_monnaie(ht * (Decimal("1") + taux))


def calculer_tva(montant_ht: Any, taux_tva: Any) -> Decimal:
    """Retourne la seule composante TVA, arrondie au centime."""
    ht, taux = decimaliser(montant_ht), decimaliser(taux_tva)
    if ht < 0 or not Decimal("0") <= taux <= Decimal("1"):
        raise ValueError("montant ou taux de TVA invalide")
    return arrondir_monnaie(ht * taux)


def appliquer_remise(
    montant: Any,
    taux_remise: Any = Decimal("0"),
    bonus_fidelite: Any = Decimal("0"),
    plafond: Any = Decimal("0.15"),
) -> Decimal:
    """Cumule la remise et la fidélité tout en respectant le plafond de 15 %."""
    valeur = decimaliser(montant)
    remise = decimaliser(taux_remise) + decimaliser(bonus_fidelite)
    limite = decimaliser(plafond)
    if valeur < 0 or remise < 0 or limite < 0 or limite > 1:
        raise ValueError("montant ou remise invalide")
    return arrondir_monnaie(valeur * (Decimal("1") - min(remise, limite)))


def appliquer_code_promo(
    montant: Any,
    code: str | None,
    bonus_fidelite: Any = Decimal("0"),
) -> Decimal:
    """Applique un code de démonstration et le bonus fidélité plafonné."""
    if code is None:
        taux = Decimal("0")
    else:
        try:
            taux = CODES_PROMO[code.strip().upper()]
        except (AttributeError, KeyError) as erreur:
            raise ValueError("code promotionnel inconnu") from erreur
    return appliquer_remise(montant, taux, bonus_fidelite)


def convertir_devise(montant: Any, devise_source: str, devise_cible: str) -> Decimal:
    """Convertit MAD, EUR ou USD au moyen des taux pédagogiques fixes."""
    source, cible = devise_source.upper(), devise_cible.upper()
    if source not in TAUX_CHANGE_MAD or cible not in TAUX_CHANGE_MAD:
        raise ValueError("devise non prise en charge")
    valeur = decimaliser(montant)
    if valeur < 0:
        raise ValueError("montant ne peut pas être négatif")
    en_mad = valeur * TAUX_CHANGE_MAD[source]
    return arrondir_monnaie(en_mad / TAUX_CHANGE_MAD[cible])


def ventiler_tva_par_taux(
    lignes: Iterable[LigneFacture | Mapping[str, Any]],
) -> dict[str, Decimal]:
    """Regroupe les montants HT et TVA par taux."""
    ventilation: dict[str, Decimal] = {}
    for ligne in lignes:
        if isinstance(ligne, LigneFacture):
            montant = ligne.quantite * ligne.prix_unitaire_ht
            taux = ligne.taux_tva
        else:
            montant = decimaliser(ligne["quantite"]) * decimaliser(ligne["prix_unitaire_ht"])
            taux = decimaliser(ligne["taux_tva"])
        cle = str(taux)
        ventilation[cle] = ventilation.get(cle, Decimal("0")) + arrondir_monnaie(
            montant * taux
        )
    return {cle: arrondir_monnaie(valeur) for cle, valeur in sorted(ventilation.items())}


def generer_facture_detaillee(
    lignes: Sequence[LigneFacture | Mapping[str, Any]],
    reference: str,
) -> dict[str, Any]:
    """Construit une facture synthétique et ses totaux par taux."""
    if not reference.strip():
        raise ValueError("référence de facture obligatoire")
    total_ht = Decimal("0")
    total_tva = Decimal("0")
    lignes_json = []
    for ligne in lignes:
        if isinstance(ligne, LigneFacture):
            libelle, quantite = ligne.libelle, ligne.quantite
            prix, taux = ligne.prix_unitaire_ht, ligne.taux_tva
        else:
            libelle = str(ligne["libelle"])
            quantite = decimaliser(ligne["quantite"])
            prix = decimaliser(ligne["prix_unitaire_ht"])
            taux = decimaliser(ligne["taux_tva"])
        if quantite <= 0 or prix < 0 or not Decimal("0") <= taux <= Decimal("1"):
            raise ValueError("ligne de facture invalide")
        ht = arrondir_monnaie(quantite * prix)
        tva = calculer_tva(ht, taux)
        total_ht += ht
        total_tva += tva
        lignes_json.append(
            {"libelle": libelle, "quantite": quantite, "ht": ht, "tva": tva, "taux": taux}
        )
    return {
        "reference": reference,
        "lignes": lignes_json,
        "total_ht": arrondir_monnaie(total_ht),
        "total_tva": arrondir_monnaie(total_tva),
        "total_ttc": arrondir_monnaie(total_ht + total_tva),
        "ventilation_tva": ventiler_tva_par_taux(lignes),
    }


def formater_recapitulatif_texte(facture: Mapping[str, Any]) -> str:
    """Produit un récapitulatif lisible sans format dépendant de la locale système."""
    return (
        f"Facture {facture['reference']} | "
        f"HT {decimaliser(facture['total_ht']):.2f} MAD | "
        f"TVA {decimaliser(facture['total_tva']):.2f} MAD | "
        f"TTC {decimaliser(facture['total_ttc']):.2f} MAD"
    )


def enregistrer_paiement(
    facture: Mapping[str, Any],
    montant: Any,
    moyen: str,
    reference: str,
    paiements_existants: Iterable[Mapping[str, Any]] = (),
) -> dict[str, Any]:
    """Enregistre un paiement partiel ou total sans dépasser le solde."""
    montant_decimal = arrondir_monnaie(montant)
    moyens = {"virement", "carte", "cheque", "prelevement"}
    if montant_decimal <= 0 or moyen.casefold() not in moyens or not reference.strip():
        raise ValueError("données de paiement invalides")
    total = decimaliser(facture["total_ttc"])
    deja_paye = sum(
        (decimaliser(item["montant"]) for item in paiements_existants),
        Decimal("0"),
    )
    if deja_paye + montant_decimal > total:
        raise ValueError("le paiement dépasse le solde de la facture")
    return {
        "facture": facture["reference"],
        "montant": montant_decimal,
        "moyen": moyen.casefold(),
        "reference_paiement": reference.strip(),
        "solde_restant": arrondir_monnaie(total - deja_paye - montant_decimal),
    }


def emettre_avoir(
    facture_reference: str,
    montant: Any,
    motif: str,
) -> dict[str, Any]:
    """Crée un avoir fictif associé à une facture et à un motif."""
    valeur = arrondir_monnaie(montant)
    if valeur <= 0 or not facture_reference.strip() or len(motif.strip()) < 8:
        raise ValueError("référence, montant et motif sont requis")
    return {
        "facture": facture_reference,
        "montant_avoir": valeur,
        "motif": motif.strip(),
        "statut": "brouillon",
    }


def rapprocher_releve_bancaire(
    paiements_attendus: Iterable[Mapping[str, Any]],
    lignes_releve: Iterable[Mapping[str, Any]],
) -> dict[str, Any]:
    """Rapproche par référence et montant, sans modifier les entrées."""
    releve = {str(ligne["reference"]): ligne for ligne in lignes_releve}
    rapproches, ecarts = [], []
    for paiement in paiements_attendus:
        reference = str(paiement["reference_paiement"])
        ligne = releve.get(reference)
        if ligne and arrondir_monnaie(ligne["montant"]) == arrondir_monnaie(
            paiement["montant"]
        ):
            rapproches.append(reference)
        else:
            ecarts.append(reference)
    return {"rapproches": rapproches, "ecarts": ecarts}


def calculer_penalite_retard(
    montant: Any,
    jours_retard: int,
) -> Decimal:
    """Applique cinq jours de grâce puis 0,5 % par jour, plafond 10 %."""
    valeur = decimaliser(montant)
    if valeur < 0 or jours_retard < 0:
        raise ValueError("montant et retard doivent être positifs")
    jours_factures = max(0, jours_retard - 5)
    taux = min(Decimal("0.005") * jours_factures, Decimal("0.10"))
    return arrondir_monnaie(valeur * taux)


def determiner_niveau_relance(jours_retard: int) -> str:
    """Retourne le niveau de relance selon les seuils J+15, J+30 et J+60."""
    if jours_retard < 0:
        raise ValueError("jours_retard ne peut pas être négatif")
    if jours_retard >= 60:
        return "SUSPENSION"
    if jours_retard >= 30:
        return "RELANCE_2"
    if jours_retard >= 15:
        return "RELANCE_1"
    return "AUCUNE"


def generer_plan_relances(
    factures: Iterable[Mapping[str, Any]],
    date_reference: date,
) -> list[dict[str, Any]]:
    """Génère les actions de relance échues à la date de référence."""
    plan = []
    for facture in factures:
        echeance = date.fromisoformat(str(facture["echeance"]))
        jours = (date_reference - echeance).days
        niveau = determiner_niveau_relance(jours)
        if niveau != "AUCUNE":
            plan.append({"facture": facture["reference"], "retard_jours": jours, "niveau": niveau})
    return plan


def prix_plan_saas(plan: str) -> Decimal:
    """Retourne le prix mensuel hors taxe du plan demandé."""
    try:
        return PLANS_SAAS_MAD[plan.strip().upper()]
    except (AttributeError, KeyError) as erreur:
        raise ValueError("plan SaaS inconnu") from erreur


def calculer_prorata_changement_plan(
    ancien_plan: str,
    nouveau_plan: str,
    jours_restants: int,
    jours_cycle: int = 30,
) -> Decimal:
    """Calcule le crédit ou supplément au prorata d'un cycle mensuel."""
    if not 0 <= jours_restants <= jours_cycle or jours_cycle <= 0:
        raise ValueError("durée restante invalide")
    difference = prix_plan_saas(nouveau_plan) - prix_plan_saas(ancien_plan)
    return arrondir_monnaie(difference * Decimal(jours_restants) / Decimal(jours_cycle))


def calculer_mrr_et_arr(abonnements: Iterable[Mapping[str, Any]]) -> dict[str, Decimal]:
    """Calcule le revenu mensuel récurrent et son annualisation."""
    mrr = sum(
        (
            prix_plan_saas(str(abonnement["plan"]))
            * int(abonnement.get("sieges", 1))
            for abonnement in abonnements
            if abonnement.get("actif", True)
        ),
        Decimal("0"),
    )
    valeur = arrondir_monnaie(mrr)
    return {"mrr": valeur, "arr": arrondir_monnaie(valeur * 12)}


def convertir_devis_en_facture(
    devis: Mapping[str, Any],
    nouvelle_reference: str,
) -> dict[str, Any]:
    """Convertit une proposition acceptée en brouillon de facture."""
    if devis.get("statut") != "accepte":
        raise ValueError("seul un devis accepté peut être converti")
    facture = dict(devis)
    facture["reference"] = nouvelle_reference
    facture["type"] = "facture"
    facture["statut"] = "brouillon"
    return facture


def generer_ecritures_cgnc(
    facture: Mapping[str, Any],
) -> list[dict[str, Decimal | str]]:
    """Construit les écritures client, TVA collectée et vente de service."""
    ht = arrondir_monnaie(facture["total_ht"])
    tva = arrondir_monnaie(facture["total_tva"])
    ttc = arrondir_monnaie(ht + tva)
    return [
        {"compte": COMPTES_CGNC["client"], "libelle": "Client", "debit": ttc, "credit": Decimal("0")},
        {"compte": COMPTES_CGNC["tva_collectee"], "libelle": "TVA collectée", "debit": Decimal("0"), "credit": tva},
        {"compte": COMPTES_CGNC["vente_service"], "libelle": "Vente de services", "debit": Decimal("0"), "credit": ht},
    ]


def verifier_equilibre_journal(ecritures: Iterable[Mapping[str, Any]]) -> bool:
    """Vérifie l'égalité des totaux débit et crédit."""
    lignes = list(ecritures)
    debit = sum((decimaliser(ligne["debit"]) for ligne in lignes), Decimal("0"))
    credit = sum((decimaliser(ligne["credit"]) for ligne in lignes), Decimal("0"))
    return arrondir_monnaie(debit) == arrondir_monnaie(credit)


def exporter_journal_csv(ecritures: Iterable[Mapping[str, Any]]) -> str:
    """Exporte les écritures avec un séparateur stable et un ordre de colonnes fixe."""
    sortie = io.StringIO(newline="")
    champs = ["compte", "libelle", "debit", "credit"]
    redacteur = csv.DictWriter(sortie, fieldnames=champs, lineterminator="\n")
    redacteur.writeheader()
    for ligne in ecritures:
        redacteur.writerow(
            {
                "compte": ligne["compte"],
                "libelle": ligne["libelle"],
                "debit": f"{decimaliser(ligne['debit']):.2f}",
                "credit": f"{decimaliser(ligne['credit']):.2f}",
            }
        )
    return sortie.getvalue()


def generer_balance_agee(
    factures: Iterable[Mapping[str, Any]],
    date_reference: date,
) -> dict[str, Decimal]:
    """Ventile les soldes en tranches de retard usuelles."""
    resultats = {"a_echeance": Decimal("0"), "1_30": Decimal("0"), "31_60": Decimal("0"), "plus_60": Decimal("0")}
    for facture in factures:
        solde = decimaliser(facture["solde"])
        echeance = date.fromisoformat(str(facture["echeance"]))
        retard = (date_reference - echeance).days
        tranche = (
            "a_echeance" if retard <= 0 else
            "1_30" if retard <= 30 else
            "31_60" if retard <= 60 else
            "plus_60"
        )
        resultats[tranche] += solde
    return {cle: arrondir_monnaie(valeur) for cle, valeur in resultats.items()}


def valider_ice_maroc(ice: Any) -> bool:
    """Vérifie le format de démonstration ICE : quinze chiffres."""
    return isinstance(ice, str) and bool(re.fullmatch(r"\d{15}", ice.strip()))


def valider_mentions_legales_facture(facture: Mapping[str, Any]) -> list[str]:
    """Retourne la liste des mentions réglementaires fictives manquantes."""
    requises = {"reference", "date", "ice_fournisseur", "client", "total_ht", "total_tva"}
    manquantes = sorted(requises - set(facture))
    if "ice_fournisseur" in facture and not valider_ice_maroc(facture["ice_fournisseur"]):
        manquantes.append("ice_fournisseur_format")
    return manquantes


def verifier_continuite_numerotation(references: Sequence[str]) -> bool:
    """Vérifie une suite de références FAC-AAAA-NNNNNN sans rupture."""
    numeros = []
    for reference in references:
        correspondance = re.fullmatch(r"FAC-(\d{4})-(\d{6})", reference)
        if not correspondance:
            return False
        numeros.append((correspondance.group(1), int(correspondance.group(2))))
    if not numeros:
        return True
    numeros.sort()
    annees = {annee for annee, _ in numeros}
    return len(annees) == 1 and all(
        suivant == precedent + 1
        for (_, precedent), (_, suivant) in zip(numeros, numeros[1:])
    )


def detecter_anomalies_facture(
    facture: Mapping[str, Any],
    factures_connues: Iterable[Mapping[str, Any]] = (),
    ancien_iban: str | None = None,
) -> list[str]:
    """Signale les doublons, changements de compte et écarts de prix élevés."""
    alertes = []
    reference = facture.get("reference")
    for connue in factures_connues:
        if connue.get("reference") == reference:
            alertes.append("DOUBLON_REFERENCE")
            break
    if ancien_iban and facture.get("iban") != ancien_iban:
        alertes.append("CHANGEMENT_COORDONNEES_BANCAIRES")
    prix_reference = decimaliser(facture.get("prix_reference", 0))
    prix_facture = decimaliser(facture.get("total_ht", 0))
    if prix_reference > 0 and abs(prix_facture - prix_reference) / prix_reference > Decimal("0.25"):
        alertes.append("ECART_PRIX_SUPERIEUR_25PCT")
    return alertes


def consolider_facturation_groupe(
    factures_par_filiale: Mapping[str, Iterable[Mapping[str, Any]]],
) -> dict[str, Any]:
    """Consolide les montants et volumes par filiale."""
    resultat = {}
    total_groupe = Decimal("0")
    for filiale, factures in sorted(factures_par_filiale.items()):
        lignes = list(factures)
        montant = arrondir_monnaie(
            sum((decimaliser(item["total_ttc"]) for item in lignes), Decimal("0"))
        )
        resultat[filiale] = {"nombre": len(lignes), "total_ttc": montant}
        total_groupe += montant
    return {"filiales": resultat, "total_groupe": arrondir_monnaie(total_groupe)}


def calculer_commissions_ventes(
    montant: Any,
    taux: Any,
    plafond: Any | None = None,
) -> Decimal:
    """Calcule une commission et applique éventuellement un plafond."""
    base, pourcentage = decimaliser(montant), decimaliser(taux)
    if base < 0 or not Decimal("0") <= pourcentage <= Decimal("1"):
        raise ValueError("base ou taux de commission invalide")
    commission = base * pourcentage
    if plafond is not None:
        commission = min(commission, decimaliser(plafond))
    return arrondir_monnaie(commission)


def projeter_tresorerie_90j(
    solde_initial: Any,
    entrees_mensuelles: Any,
    sorties_mensuelles: Any,
) -> list[dict[str, Decimal | int]]:
    """Projette un solde simplifié sur trois périodes de trente jours."""
    solde = decimaliser(solde_initial)
    entrees, sorties = decimaliser(entrees_mensuelles), decimaliser(sorties_mensuelles)
    if min(solde, entrees, sorties) < 0:
        raise ValueError("les valeurs de trésorerie ne peuvent pas être négatives")
    projection = []
    for periode in range(1, 4):
        solde += entrees - sorties
        projection.append({"jour": periode * 30, "solde": arrondir_monnaie(solde)})
    return projection


def calculer_solde_facture(
    total_ttc: Any,
    paiements: Iterable[Any],
) -> Decimal:
    """Retourne le solde restant, en refusant un trop-perçu."""
    total = arrondir_monnaie(total_ttc)
    paye = sum((decimaliser(item) for item in paiements), Decimal("0"))
    if total < 0 or paye < 0 or paye > total:
        raise ValueError("paiements incompatibles avec le total de facture")
    return arrondir_monnaie(total - paye)


def appliquer_taux_tva_maroc(montant_ht: Any, categorie: str) -> dict[str, Decimal]:
    """Calcule les composantes d'une ligne selon la grille TVA pédagogique."""
    try:
        taux = TAUX_TVA_MAROC[categorie.strip().casefold()]
    except (AttributeError, KeyError) as erreur:
        raise ValueError("catégorie TVA inconnue") from erreur
    ht = arrondir_monnaie(montant_ht)
    tva = calculer_tva(ht, taux)
    return {"ht": ht, "taux": taux, "tva": tva, "ttc": arrondir_monnaie(ht + tva)}


def creer_ligne_facture(
    libelle: str,
    quantite: Any,
    prix_unitaire_ht: Any,
    categorie_tva: str,
) -> LigneFacture:
    """Construit une ligne validée en convertissant les valeurs vers Decimal."""
    qte, prix = decimaliser(quantite), decimaliser(prix_unitaire_ht)
    if not libelle.strip() or qte <= 0 or prix < 0:
        raise ValueError("libellé, quantité et prix invalides")
    try:
        taux = TAUX_TVA_MAROC[categorie_tva.strip().casefold()]
    except (AttributeError, KeyError) as erreur:
        raise ValueError("catégorie TVA inconnue") from erreur
    return LigneFacture(libelle.strip(), qte, prix, taux)


def generer_numero_avoir(annee: int, sequence: int) -> str:
    """Formate un numéro d'avoir de démonstration."""
    if not 2000 <= annee <= 2100 or not 1 <= sequence <= 999_999:
        raise ValueError("année ou séquence invalide")
    return f"AV-{annee}-{sequence:06d}"

# BEGIN GENERATED FACTURATION_REFERENCE
REFERENTIEL_FACTURATION_GENERATED = (
    {
        'reference': 'FACTURATION_REFERENCE-0001',
        'theme': 'SLA',
        'invariant': "Contrôle indépendant: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0001, lot 110; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0001.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0002',
        'theme': 'validation',
        'invariant': "Explication localisée: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0002, lot 406; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0002.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0003',
        'theme': 'audit',
        'invariant': "Échec visible: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0003, lot 651; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0003.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0004',
        'theme': 'TVA',
        'invariant': "Entrée normalisée: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0004, lot 426; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0004.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0005',
        'theme': 'approbation',
        'invariant': "Décision reproductible: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0005, lot 471; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0005.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0006',
        'theme': 'RBAC',
        'invariant': "Explication localisée: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0006, lot 906; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0006.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0007',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0007, lot 935; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0007.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0008',
        'theme': 'notification',
        'invariant': "Historique immuable: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0008, lot 216; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0008.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0009',
        'theme': 'SLA',
        'invariant': "Décision reproductible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0009, lot 712; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0009.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0010',
        'theme': 'validation',
        'invariant': "Contrat explicite: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0010, lot 182; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0010.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0011',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0011, lot 407; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0011.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0012',
        'theme': 'TVA',
        'invariant': "Contrôle indépendant: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0012, lot 634; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0012.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0013',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0013, lot 889; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0013.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0014',
        'theme': 'RBAC',
        'invariant': "Répétition sûre: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0014, lot 888; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0014.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0015',
        'theme': 'import',
        'invariant': "Entrée normalisée: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0015, lot 599; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0015.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0016',
        'theme': 'notification',
        'invariant': "Limite métier: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0016, lot 584; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0016.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0017',
        'theme': 'SLA',
        'invariant': "Contrat explicite: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0017, lot 315; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0017.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0018',
        'theme': 'validation',
        'invariant': "Explication localisée: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0018, lot 908; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0018.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0019',
        'theme': 'audit',
        'invariant': "Contrôle indépendant: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0019, lot 376; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0019.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0020',
        'theme': 'TVA',
        'invariant': "Contrat explicite: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0020, lot 515; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0020.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0021',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0021, lot 305; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0021.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0022',
        'theme': 'RBAC',
        'invariant': "Compatibilité de rôle: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0022, lot 325; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0022.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0023',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0023, lot 916; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0023.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0024',
        'theme': 'notification',
        'invariant': "Entrée normalisée: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0024, lot 528; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0024.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0025',
        'theme': 'SLA',
        'invariant': "Explication localisée: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0025, lot 116; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0025.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0026',
        'theme': 'validation',
        'invariant': "Échec visible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0026, lot 506; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0026.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0027',
        'theme': 'audit',
        'invariant': "Échec visible: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0027, lot 410; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0027.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0028',
        'theme': 'TVA',
        'invariant': "Répétition sûre: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0028, lot 542; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0028.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0029',
        'theme': 'approbation',
        'invariant': "Limite métier: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0029, lot 950; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0029.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0030',
        'theme': 'RBAC',
        'invariant': "Trace minimale: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0030, lot 509; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0030.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0031',
        'theme': 'import',
        'invariant': "Répétition sûre: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0031, lot 115; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0031.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0032',
        'theme': 'notification',
        'invariant': "Explication localisée: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0032, lot 789; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0032.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0033',
        'theme': 'SLA',
        'invariant': "Historique immuable: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0033, lot 518; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0033.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0034',
        'theme': 'validation',
        'invariant': "Contrôle indépendant: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0034, lot 652; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0034.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0035',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0035, lot 351; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0035.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0036',
        'theme': 'TVA',
        'invariant': "Entrée normalisée: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0036, lot 367; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0036.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0037',
        'theme': 'approbation',
        'invariant': "Échec visible: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0037, lot 841; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0037.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0038',
        'theme': 'RBAC',
        'invariant': "Répétition sûre: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0038, lot 207; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0038.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0039',
        'theme': 'import',
        'invariant': "Limite métier: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0039, lot 283; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0039.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0040',
        'theme': 'notification',
        'invariant': "Limite métier: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0040, lot 343; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0040.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0041',
        'theme': 'SLA',
        'invariant': "Explication localisée: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0041, lot 454; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0041.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0042',
        'theme': 'validation',
        'invariant': "Trace minimale: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0042, lot 178; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0042.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0043',
        'theme': 'audit',
        'invariant': "Décision reproductible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0043, lot 239; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0043.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0044',
        'theme': 'TVA',
        'invariant': "Limite métier: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0044, lot 797; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0044.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0045',
        'theme': 'approbation',
        'invariant': "Historique immuable: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0045, lot 409; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0045.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0046',
        'theme': 'RBAC',
        'invariant': "Décision reproductible: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0046, lot 119; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0046.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0047',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0047, lot 635; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0047.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0048',
        'theme': 'notification',
        'invariant': "Échec visible: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0048, lot 992; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0048.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0049',
        'theme': 'SLA',
        'invariant': "Contrôle indépendant: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0049, lot 140; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0049.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0050',
        'theme': 'validation',
        'invariant': "Décision reproductible: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0050, lot 773; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0050.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0051',
        'theme': 'audit',
        'invariant': "Contrat explicite: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0051, lot 795; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0051.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0052',
        'theme': 'TVA',
        'invariant': "Échec visible: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0052, lot 141; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0052.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0053',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0053, lot 544; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0053.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0054',
        'theme': 'RBAC',
        'invariant': "Trace minimale: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0054, lot 133; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0054.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0055',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0055, lot 258; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0055.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0056',
        'theme': 'notification',
        'invariant': "Explication localisée: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0056, lot 468; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0056.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0057',
        'theme': 'SLA',
        'invariant': "Explication localisée: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0057, lot 724; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0057.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0058',
        'theme': 'validation',
        'invariant': "Répétition sûre: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0058, lot 426; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0058.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0059',
        'theme': 'audit',
        'invariant': "Compatibilité de rôle: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0059, lot 973; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0059.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0060',
        'theme': 'TVA',
        'invariant': "Contrôle indépendant: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0060, lot 168; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0060.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0061',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0061, lot 154; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0061.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0062',
        'theme': 'RBAC',
        'invariant': "Échec visible: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0062, lot 160; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0062.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0063',
        'theme': 'import',
        'invariant': "Compatibilité de rôle: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0063, lot 857; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0063.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0064',
        'theme': 'notification',
        'invariant': "Contrôle indépendant: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0064, lot 648; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0064.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0065',
        'theme': 'SLA',
        'invariant': "Échec visible: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0065, lot 238; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0065.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0066',
        'theme': 'validation',
        'invariant': "Décision reproductible: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0066, lot 349; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0066.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0067',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0067, lot 178; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0067.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0068',
        'theme': 'TVA',
        'invariant': "Trace minimale: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0068, lot 276; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0068.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0069',
        'theme': 'approbation',
        'invariant': "Explication localisée: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0069, lot 975; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0069.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0070',
        'theme': 'RBAC',
        'invariant': "Limite métier: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0070, lot 108; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0070.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0071',
        'theme': 'import',
        'invariant': "Contrôle indépendant: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0071, lot 103; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0071.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0072',
        'theme': 'notification',
        'invariant': "Trace minimale: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0072, lot 106; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0072.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0073',
        'theme': 'SLA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0073, lot 519; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0073.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0074',
        'theme': 'validation',
        'invariant': "Contrôle indépendant: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0074, lot 601; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0074.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0075',
        'theme': 'audit',
        'invariant': "Explication localisée: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0075, lot 437; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0075.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0076',
        'theme': 'TVA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0076, lot 573; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0076.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0077',
        'theme': 'approbation',
        'invariant': "Contrôle indépendant: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0077, lot 316; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0077.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0078',
        'theme': 'RBAC',
        'invariant': "Compatibilité de rôle: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0078, lot 448; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0078.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0079',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0079, lot 811; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0079.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0080',
        'theme': 'notification',
        'invariant': "Limite métier: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0080, lot 389; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0080.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0081',
        'theme': 'SLA',
        'invariant': "Historique immuable: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0081, lot 345; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0081.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0082',
        'theme': 'validation',
        'invariant': "Limite métier: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0082, lot 591; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0082.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0083',
        'theme': 'audit',
        'invariant': "Compatibilité de rôle: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0083, lot 633; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0083.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0084',
        'theme': 'TVA',
        'invariant': "Contrat explicite: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0084, lot 436; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0084.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0085',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0085, lot 201; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0085.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0086',
        'theme': 'RBAC',
        'invariant': "Échec visible: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0086, lot 749; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0086.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0087',
        'theme': 'import',
        'invariant': "Historique immuable: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0087, lot 759; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0087.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0088',
        'theme': 'notification',
        'invariant': "Historique immuable: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0088, lot 786; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0088.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0089',
        'theme': 'SLA',
        'invariant': "Explication localisée: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0089, lot 866; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0089.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0090',
        'theme': 'validation',
        'invariant': "Limite métier: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0090, lot 310; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0090.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0091',
        'theme': 'audit',
        'invariant': "Historique immuable: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0091, lot 710; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0091.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0092',
        'theme': 'TVA',
        'invariant': "Contrat explicite: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0092, lot 538; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0092.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0093',
        'theme': 'approbation',
        'invariant': "Échec visible: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0093, lot 834; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0093.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0094',
        'theme': 'RBAC',
        'invariant': "Compatibilité de rôle: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0094, lot 341; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0094.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0095',
        'theme': 'import',
        'invariant': "Entrée normalisée: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0095, lot 815; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0095.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0096',
        'theme': 'notification',
        'invariant': "Entrée normalisée: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0096, lot 470; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0096.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0097',
        'theme': 'SLA',
        'invariant': "Limite métier: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0097, lot 194; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0097.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0098',
        'theme': 'validation',
        'invariant': "Limite métier: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0098, lot 351; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0098.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0099',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0099, lot 196; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0099.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0100',
        'theme': 'TVA',
        'invariant': "Contrat explicite: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0100, lot 917; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0100.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0101',
        'theme': 'approbation',
        'invariant': "Décision reproductible: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0101, lot 289; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0101.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0102',
        'theme': 'RBAC',
        'invariant': "Décision reproductible: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0102, lot 113; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0102.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0103',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0103, lot 821; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0103.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0104',
        'theme': 'notification',
        'invariant': "Compatibilité de rôle: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0104, lot 247; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0104.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0105',
        'theme': 'SLA',
        'invariant': "Échec visible: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0105, lot 839; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0105.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0106',
        'theme': 'validation',
        'invariant': "Trace minimale: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0106, lot 907; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0106.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0107',
        'theme': 'audit',
        'invariant': "Limite métier: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0107, lot 750; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0107.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0108',
        'theme': 'TVA',
        'invariant': "Historique immuable: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0108, lot 160; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0108.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0109',
        'theme': 'approbation',
        'invariant': "Explication localisée: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0109, lot 652; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0109.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0110',
        'theme': 'RBAC',
        'invariant': "Trace minimale: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0110, lot 570; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0110.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0111',
        'theme': 'import',
        'invariant': "Contrôle indépendant: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0111, lot 446; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0111.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0112',
        'theme': 'notification',
        'invariant': "Répétition sûre: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0112, lot 642; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0112.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0113',
        'theme': 'SLA',
        'invariant': "Échec visible: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0113, lot 391; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0113.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0114',
        'theme': 'validation',
        'invariant': "Entrée normalisée: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0114, lot 546; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0114.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0115',
        'theme': 'audit',
        'invariant': "Décision reproductible: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0115, lot 195; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0115.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0116',
        'theme': 'TVA',
        'invariant': "Historique immuable: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0116, lot 199; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0116.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0117',
        'theme': 'approbation',
        'invariant': "Limite métier: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0117, lot 524; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0117.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0118',
        'theme': 'RBAC',
        'invariant': "Contrat explicite: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0118, lot 691; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0118.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0119',
        'theme': 'import',
        'invariant': "Entrée normalisée: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0119, lot 661; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0119.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0120',
        'theme': 'notification',
        'invariant': "Contrat explicite: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0120, lot 177; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0120.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0121',
        'theme': 'SLA',
        'invariant': "Contrat explicite: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0121, lot 214; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0121.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0122',
        'theme': 'validation',
        'invariant': "Trace minimale: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0122, lot 667; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0122.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0123',
        'theme': 'audit',
        'invariant': "Limite métier: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0123, lot 846; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0123.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0124',
        'theme': 'TVA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0124, lot 248; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0124.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0125',
        'theme': 'approbation',
        'invariant': "Entrée normalisée: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0125, lot 179; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0125.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0126',
        'theme': 'RBAC',
        'invariant': "Contrôle indépendant: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0126, lot 209; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0126.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0127',
        'theme': 'import',
        'invariant': "Répétition sûre: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0127, lot 513; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0127.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0128',
        'theme': 'notification',
        'invariant': "Répétition sûre: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0128, lot 311; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0128.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0129',
        'theme': 'SLA',
        'invariant': "Limite métier: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0129, lot 393; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0129.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0130',
        'theme': 'validation',
        'invariant': "Limite métier: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0130, lot 795; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0130.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0131',
        'theme': 'audit',
        'invariant': "Historique immuable: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0131, lot 801; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0131.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0132',
        'theme': 'TVA',
        'invariant': "Trace minimale: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0132, lot 384; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0132.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0133',
        'theme': 'approbation',
        'invariant': "Entrée normalisée: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0133, lot 695; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0133.',
    },
    {
        'reference': 'FACTURATION_REFERENCE-0134',
        'theme': 'RBAC',
        'invariant': "Entrée normalisée: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0134, lot 812; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence FACTURATION_REFERENCE-0134.',
    },
)
