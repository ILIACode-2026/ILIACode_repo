from datetime import date, datetime, timedelta
from decimal import Decimal

import pytest

from brique3_rag.depot_entreprise.facturation.calcul import (
    appliquer_remise,
    calculer_ttc,
    determiner_niveau_relance,
    generer_ecritures_cgnc,
    verifier_equilibre_journal,
)
from brique3_rag.depot_entreprise.tickets.cloture import (
    AgentSupport,
    ajouter_evenement_audit_chaine,
    assigner_ticket_automatique,
    calculer_delai_sla_heures,
    calculer_heures_ouvrees,
    calculer_score_adequation,
    cloturer_ticket,
    determiner_circuit_approbation,
    est_jour_ouvre,
    evaluer_etat_sla,
    verifier_integrite_audit,
)


@pytest.mark.parametrize(
    "ticket_id,statut,priorite",
    [
        ("TCK-10001", "ouvert", "P1"),
        ("TCK-10002", "ouvert", "P2"),
        ("TCK-10003", "ouvert", "P3"),
        ("TCK-10004", "ouvert", "P4"),
        ("TCK-10005", "resolu", "P1"),
        ("TCK-10006", "resolu", "P2"),
        ("TCK-10007", "resolu", "P3"),
        ("TCK-10008", "resolu", "P4"),
        ("TCK-10009", "en_cours", "P1"),
        ("TCK-10010", "en_cours", "P2"),
        ("TCK-10011", "en_attente_client", "P3"),
        ("TCK-10012", "nouveau", "P4"),
    ],
)
def test_cloturer_ticket_conserve_les_donnees_et_ajoute_l_audit(
    ticket_id, statut, priorite
):
    ticket = {"id": ticket_id, "statut": statut, "priorite": priorite, "titre": "Démo"}
    date_fixe = datetime(2026, 12, 1, 10, 30)

    resultat = cloturer_ticket(
        ticket,
        auteur="agent-001",
        commentaire="Résolution confirmée par le demandeur.",
        date_cloture=date_fixe,
    )

    assert resultat["statut"] == "cloture"
    assert resultat["date_cloture"] == "2026-12-01T10:30:00"
    assert resultat["historique"][-1]["acteur"] == "agent-001"
    assert ticket["statut"] == statut


@pytest.mark.parametrize(
    "ticket",
    [
        {},
        {"id": "TCK-1", "statut": "cloture"},
        {"id": "TCK-2", "statut": "statut-inconnu"},
        {"id": "", "statut": "ouvert"},
    ],
)
def test_cloturer_ticket_refuse_les_transitions_invalides(ticket):
    with pytest.raises(ValueError):
        cloturer_ticket(ticket, date_cloture=datetime(2026, 12, 1))


def test_cloturer_ticket_refuse_un_objet_non_mappe():
    with pytest.raises(TypeError):
        cloturer_ticket(None)


def test_cloturer_ticket_refuse_un_auteur_vide():
    with pytest.raises(ValueError, match="auteur"):
        cloturer_ticket({"id": "TCK-1", "statut": "ouvert"}, auteur=" ")


def test_cloturer_ticket_refuse_un_code_resolution_inconnu():
    with pytest.raises(ValueError, match="résolution"):
        cloturer_ticket(
            {"id": "TCK-1", "statut": "ouvert"},
            code_resolution="RES-UNKNOWN",
        )


@pytest.mark.parametrize(
    "priorite,normal,vip",
    [
        ("P1", 2, 1),
        ("P2", 8, 4),
        ("P3", 24, 12),
        ("P4", 72, 36),
    ],
)
def test_delai_sla_standard_et_vip(priorite, normal, vip):
    assert calculer_delai_sla_heures(priorite) == normal
    assert calculer_delai_sla_heures(priorite, client_vip=True) == vip


def test_delai_sla_refuse_une_priorite_inconnue():
    with pytest.raises(ValueError):
        calculer_delai_sla_heures("P0")


def test_evaluer_sla_met_en_pause_lorsque_client_attendu():
    debut = datetime(2026, 12, 1, 9)
    assert evaluer_etat_sla(debut, debut + timedelta(hours=20), "P1", "en_attente_client") == "GELE"


@pytest.mark.parametrize(
    "heures,attendu",
    [(0, "OK"), (1.6, "ALERTE_80PCT"), (2, "DEPASSE")],
)
def test_evaluer_sla_applique_alerte_et_depassement(heures, attendu):
    debut = datetime(2026, 12, 1, 9)
    maintenant = debut + timedelta(hours=heures)
    assert evaluer_etat_sla(debut, maintenant, "P1", "en_cours") == attendu


@pytest.mark.parametrize(
    "montant,circuit",
    [
        (0, "N1"),
        (999.99, "N1"),
        (1000, "N2"),
        (4999.99, "N2"),
        (5000, "DIRECTION"),
        (12500, "DIRECTION"),
    ],
)
def test_circuit_approbation_selon_seuil(montant, circuit):
    assert determiner_circuit_approbation(montant) == circuit


def test_circuit_approbation_refuse_un_montant_negatif():
    with pytest.raises(ValueError):
        determiner_circuit_approbation(-0.01)


@pytest.mark.parametrize(
    "jour,attendu",
    [
        (date(2026, 12, 21), True),
        (date(2026, 12, 22), True),
        (date(2026, 12, 26), False),
        (date(2026, 12, 27), False),
        (date(2026, 1, 1), False),
    ],
)
def test_calendrier_ouvre_exclut_weekends_et_feries(jour, attendu):
    assert est_jour_ouvre(jour) is attendu


@pytest.mark.parametrize(
    "debut,fin,heures",
    [
        (datetime(2026, 12, 21, 9), datetime(2026, 12, 21, 18), 9),
        (datetime(2026, 12, 21, 10), datetime(2026, 12, 21, 12), 2),
        (datetime(2026, 12, 21, 8), datetime(2026, 12, 21, 10), 1),
        (datetime(2026, 12, 26, 10), datetime(2026, 12, 26, 12), 0),
    ],
)
def test_calcul_heures_ouvrees(debut, fin, heures):
    assert calculer_heures_ouvrees(debut, fin) == heures


def test_calcul_heures_ouvrees_refuse_un_intervalle_inverse():
    with pytest.raises(ValueError):
        calculer_heures_ouvrees(datetime(2026, 12, 2), datetime(2026, 12, 1))


def test_score_adequation_combine_competence_langue_et_charge():
    agent = AgentSupport(
        identifiant="AGT-00001",
        competences=frozenset({"facturation"}),
        langues=frozenset({"FR", "EN"}),
        tickets_ouverts=5,
    )
    ticket = {"categorie": "facturation", "langue": "FR"}
    assert calculer_score_adequation(agent, ticket) == 95


def test_assignation_choisit_l_agent_disponible_le_mieux_note():
    ticket = {"categorie": "api", "langue": "EN"}
    agents = [
        AgentSupport("AGT-00001", frozenset({"api"}), frozenset({"EN"}), True, 2, 2),
        AgentSupport("AGT-00002", frozenset({"api"}), frozenset({"FR"}), True, 1, 1),
        AgentSupport("AGT-00003", frozenset({"api"}), frozenset({"EN"}), False, 0, 3),
    ]
    assert assigner_ticket_automatique(ticket, agents).identifiant == "AGT-00001"


def test_assignation_retourne_none_sans_agent_disponible():
    agents = [AgentSupport("AGT-00001", frozenset({"api"}), disponible=False)]
    assert assigner_ticket_automatique({"categorie": "api"}, agents) is None


def test_audit_chaine_valide_puis_detecte_une_modification():
    premier = ajouter_evenement_audit_chaine([], "agent-1", "creation", "TCK-1")
    second = ajouter_evenement_audit_chaine([premier], "agent-2", "cloture", "TCK-1")
    assert verifier_integrite_audit([premier, second])
    second["acteur"] = "autre-agent"
    assert not verifier_integrite_audit([premier, second])


@pytest.mark.parametrize(
    "montant,taux,attendu",
    [
        ("0", "0.20", "0.00"),
        ("1", "0.20", "1.20"),
        ("10", "0.20", "12.00"),
        ("125.50", "0.20", "150.60"),
        ("1000", "0.14", "1140.00"),
        ("99.99", "0.10", "109.99"),
        ("10", "0.07", "10.70"),
        ("10", "0", "10.00"),
        ("10.005", "0.20", "12.01"),
        ("250.25", "0.20", "300.30"),
    ],
)
def test_calcul_ttc_arrondit_avec_decimal(montant, taux, attendu):
    assert calculer_ttc(montant, taux) == Decimal(attendu)


@pytest.mark.parametrize(
    "montant,taux,attendu",
    [
        ("100", "0", "100.00"),
        ("100", "0.10", "90.00"),
        ("100", "0.15", "85.00"),
        ("100", "0.20", "85.00"),
        ("125.50", "0.05", "119.23"),
        ("990", "0.12", "871.20"),
    ],
)
def test_appliquer_remise_respecte_le_plafond(montant, taux, attendu):
    assert appliquer_remise(montant, taux) == Decimal(attendu)


@pytest.mark.parametrize(
    "retard,niveau",
    [(0, "AUCUNE"), (14, "AUCUNE"), (15, "RELANCE_1"), (30, "RELANCE_2"), (60, "SUSPENSION")],
)
def test_niveau_relance_utilise_les_seuils_documentes(retard, niveau):
    assert determiner_niveau_relance(retard) == niveau


def test_ecritures_facture_sont_equilibrees():
    facture = {"total_ht": Decimal("100.00"), "total_tva": Decimal("20.00")}
    assert verifier_equilibre_journal(generer_ecritures_cgnc(facture))


def test_ecritures_detectent_un_journal_desiquilibre():
    lignes = [{"debit": Decimal("10"), "credit": Decimal("0")}]
    assert not verifier_equilibre_journal(lignes)

# BEGIN GENERATED CLOTURE_TEST_REFERENCE
TRACEABILITE_CLOTURE_GENERATED = (
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0001',
        'theme': 'SLA',
        'invariant': "Contrôle indépendant: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0001, lot 629; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0001.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0002',
        'theme': 'validation',
        'invariant': "Compatibilité de rôle: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0002, lot 490; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0002.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0003',
        'theme': 'audit',
        'invariant': "Trace minimale: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0003, lot 387; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0003.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0004',
        'theme': 'TVA',
        'invariant': "Explication localisée: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0004, lot 380; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0004.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0005',
        'theme': 'approbation',
        'invariant': "Entrée normalisée: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0005, lot 986; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0005.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0006',
        'theme': 'RBAC',
        'invariant': "Contrat explicite: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0006, lot 808; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0006.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0007',
        'theme': 'import',
        'invariant': "Explication localisée: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0007, lot 400; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0007.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0008',
        'theme': 'notification',
        'invariant': "Historique immuable: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0008, lot 756; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0008.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0009',
        'theme': 'SLA',
        'invariant': "Historique immuable: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0009, lot 275; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0009.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0010',
        'theme': 'validation',
        'invariant': "Échec visible: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0010, lot 484; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0010.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0011',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0011, lot 846; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0011.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0012',
        'theme': 'TVA',
        'invariant': "Contrôle indépendant: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0012, lot 141; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0012.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0013',
        'theme': 'approbation',
        'invariant': "Répétition sûre: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0013, lot 222; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0013.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0014',
        'theme': 'RBAC',
        'invariant': "Limite métier: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0014, lot 187; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0014.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0015',
        'theme': 'import',
        'invariant': "Contrôle indépendant: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0015, lot 488; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0015.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0016',
        'theme': 'notification',
        'invariant': "Historique immuable: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0016, lot 493; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0016.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0017',
        'theme': 'SLA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0017, lot 394; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0017.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0018',
        'theme': 'validation',
        'invariant': "Limite métier: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0018, lot 511; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0018.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0019',
        'theme': 'audit',
        'invariant': "Décision reproductible: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0019, lot 823; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0019.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0020',
        'theme': 'TVA',
        'invariant': "Explication localisée: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0020, lot 852; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0020.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0021',
        'theme': 'approbation',
        'invariant': "Entrée normalisée: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0021, lot 294; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0021.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0022',
        'theme': 'RBAC',
        'invariant': "Historique immuable: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0022, lot 810; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0022.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0023',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0023, lot 439; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0023.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0024',
        'theme': 'notification',
        'invariant': "Répétition sûre: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0024, lot 474; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0024.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0025',
        'theme': 'SLA',
        'invariant': "Décision reproductible: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0025, lot 933; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0025.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0026',
        'theme': 'validation',
        'invariant': "Explication localisée: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0026, lot 329; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0026.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0027',
        'theme': 'audit',
        'invariant': "Décision reproductible: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0027, lot 579; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0027.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0028',
        'theme': 'TVA',
        'invariant': "Trace minimale: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0028, lot 356; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0028.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0029',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0029, lot 806; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0029.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0030',
        'theme': 'RBAC',
        'invariant': "Échec visible: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0030, lot 491; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0030.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0031',
        'theme': 'import',
        'invariant': "Limite métier: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0031, lot 455; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0031.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0032',
        'theme': 'notification',
        'invariant': "Échec visible: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0032, lot 872; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0032.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0033',
        'theme': 'SLA',
        'invariant': "Décision reproductible: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0033, lot 612; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0033.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0034',
        'theme': 'validation',
        'invariant': "Contrat explicite: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0034, lot 780; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0034.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0035',
        'theme': 'audit',
        'invariant': "Limite métier: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0035, lot 911; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0035.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0036',
        'theme': 'TVA',
        'invariant': "Contrôle indépendant: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0036, lot 815; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0036.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0037',
        'theme': 'approbation',
        'invariant': "Explication localisée: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0037, lot 825; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0037.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0038',
        'theme': 'RBAC',
        'invariant': "Compatibilité de rôle: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0038, lot 861; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0038.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0039',
        'theme': 'import',
        'invariant': "Contrôle indépendant: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0039, lot 152; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0039.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0040',
        'theme': 'notification',
        'invariant': "Compatibilité de rôle: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0040, lot 956; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0040.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0041',
        'theme': 'SLA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0041, lot 289; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0041.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0042',
        'theme': 'validation',
        'invariant': "Échec visible: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0042, lot 142; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0042.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0043',
        'theme': 'audit',
        'invariant': "Échec visible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0043, lot 912; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0043.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0044',
        'theme': 'TVA',
        'invariant': "Contrôle indépendant: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0044, lot 985; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0044.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0045',
        'theme': 'approbation',
        'invariant': "Décision reproductible: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0045, lot 773; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0045.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0046',
        'theme': 'RBAC',
        'invariant': "Historique immuable: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0046, lot 202; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0046.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0047',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0047, lot 558; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0047.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0048',
        'theme': 'notification',
        'invariant': "Décision reproductible: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0048, lot 470; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0048.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0049',
        'theme': 'SLA',
        'invariant': "Répétition sûre: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0049, lot 812; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0049.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0050',
        'theme': 'validation',
        'invariant': "Explication localisée: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0050, lot 704; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0050.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0051',
        'theme': 'audit',
        'invariant': "Explication localisée: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0051, lot 398; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0051.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0052',
        'theme': 'TVA',
        'invariant': "Entrée normalisée: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0052, lot 814; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0052.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0053',
        'theme': 'approbation',
        'invariant': "Échec visible: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0053, lot 507; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0053.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0054',
        'theme': 'RBAC',
        'invariant': "Décision reproductible: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0054, lot 133; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0054.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0055',
        'theme': 'import',
        'invariant': "Limite métier: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0055, lot 653; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0055.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0056',
        'theme': 'notification',
        'invariant': "Décision reproductible: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0056, lot 869; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0056.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0057',
        'theme': 'SLA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0057, lot 854; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0057.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0058',
        'theme': 'validation',
        'invariant': "Répétition sûre: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0058, lot 859; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0058.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0059',
        'theme': 'audit',
        'invariant': "Limite métier: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0059, lot 356; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0059.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0060',
        'theme': 'TVA',
        'invariant': "Décision reproductible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0060, lot 493; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0060.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0061',
        'theme': 'approbation',
        'invariant': "Explication localisée: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0061, lot 873; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0061.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0062',
        'theme': 'RBAC',
        'invariant': "Historique immuable: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0062, lot 701; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0062.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0063',
        'theme': 'import',
        'invariant': "Décision reproductible: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0063, lot 685; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0063.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0064',
        'theme': 'notification',
        'invariant': "Compatibilité de rôle: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0064, lot 528; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0064.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0065',
        'theme': 'SLA',
        'invariant': "Explication localisée: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0065, lot 407; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0065.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0066',
        'theme': 'validation',
        'invariant': "Trace minimale: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0066, lot 941; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0066.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0067',
        'theme': 'audit',
        'invariant': "Décision reproductible: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0067, lot 698; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0067.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0068',
        'theme': 'TVA',
        'invariant': "Décision reproductible: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0068, lot 625; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0068.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0069',
        'theme': 'approbation',
        'invariant': "Limite métier: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0069, lot 421; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0069.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0070',
        'theme': 'RBAC',
        'invariant': "Explication localisée: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0070, lot 153; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0070.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0071',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0071, lot 888; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0071.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0072',
        'theme': 'notification',
        'invariant': "Limite métier: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0072, lot 938; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0072.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0073',
        'theme': 'SLA',
        'invariant': "Trace minimale: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0073, lot 798; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0073.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0074',
        'theme': 'validation',
        'invariant': "Explication localisée: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0074, lot 874; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0074.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0075',
        'theme': 'audit',
        'invariant': "Historique immuable: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0075, lot 647; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0075.',
    },
    {
        'reference': 'CLOTURE_TEST_REFERENCE-0076',
        'theme': 'TVA',
        'invariant': "Échec visible: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0076, lot 140; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence CLOTURE_TEST_REFERENCE-0076.',
    },
)
