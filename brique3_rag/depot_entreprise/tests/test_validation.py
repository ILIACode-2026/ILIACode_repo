import pytest

from brique3_rag.depot_entreprise.tickets import validation as v


SAINS = [
    pytest.param(v.valider_titre_ticket, ("Erreur API",), True, None, id="titre-simple"),
    pytest.param(v.valider_titre_ticket, ("   ",), False, None, id="titre-vide"),
    pytest.param(v.normaliser_reference_ticket, ("42",), "TCK-00042", None, id="reference-numerique"),
    pytest.param(v.normaliser_reference_ticket, ("ticket_42",), "TCK-00042", None, id="reference-prefixe"),
    pytest.param(v.normaliser_reference_ticket, ("TCK-0",), None, None, id="reference-zero"),
    pytest.param(v.normaliser_reference_ticket, (10042,), "TCK-10042", None, id="reference-entiere"),
    pytest.param(v.valider_piece_jointe, ({"nom": "rapport.pdf", "taille_ko": 20},), True, None, id="piece-pdf"),
    pytest.param(v.valider_piece_jointe, ({"nom": "capture.PNG", "taille_ko": 500},), True, None, id="piece-image"),
    pytest.param(v.valider_piece_jointe, ({"nom": "archive.pdf.exe", "taille_ko": 20},), False, None, id="double-extension"),
    pytest.param(v.valider_piece_jointe, ({"nom": "large.csv", "taille_ko": 10241},), False, None, id="piece-trop-grande"),
    pytest.param(v.valider_tags, (["api", "facturation"],), True, None, id="tags-distincts"),
    pytest.param(v.valider_tags, (["API", "api"],), False, None, id="tags-doublons"),
    pytest.param(v.valider_filiale, ("fes",), True, None, id="filiale-casse"),
    pytest.param(v.valider_filiale, ("FES-UNKNOWN",), False, None, id="filiale-inconnue"),
    pytest.param(v.valider_code_langue, ("darija",), True, None, id="langue-darija"),
    pytest.param(v.valider_code_langue, ("ES",), False, None, id="langue-inconnue"),
    pytest.param(v.valider_telephone_maroc, ("+212 600 123 456",), True, None, id="telephone-international"),
    pytest.param(v.valider_telephone_maroc, ("+33123456789",), False, None, id="telephone-hors-maroc"),
    pytest.param(v.valider_numero_client, ("CLI-000042",), True, None, id="client-canonique"),
    pytest.param(v.valider_numero_client, ("client-42",), False, None, id="client-invalide"),
    pytest.param(v.detecter_spam_soumission, ("Le service API est lent.",), False, None, id="spam-texte-normal"),
    pytest.param(v.detecter_spam_soumission, ("Le service est lent.", ["Le service est lent."]), True, None, id="spam-repetition"),
    pytest.param(v.extraire_codes_erreur, ("ERR-TCK-004 et err-fac-020",), ["ERR-TCK-004", "ERR-FAC-020"], None, id="codes-erreur"),
    pytest.param(v.valider_code_resolution, ("res-resolu", {"RES-RESOLU"}), True, None, id="resolution-canonique"),
    pytest.param(v.valider_identifiant_agent, ("AGT-00042",), True, None, id="agent-canonique"),
    pytest.param(v.valider_motif_transfert, ("Incident transmis à l'équipe API",), True, None, id="motif-transfert"),
    pytest.param(v.valider_liste_destinataires, (["support@demo.ma", "qa@demo.ma"],), True, None, id="destinataires-uniques"),
    pytest.param(v.valider_commentaire_interne, ("Diagnostic confirmé.",), True, None, id="commentaire-interne"),
    pytest.param(v.valider_temps_estime, (60,), True, None, id="temps-estime"),
    pytest.param(v.valider_canal_entree, ("Portail",), True, None, id="canal-portail"),
    pytest.param(v.valider_version_application, ("3.8.0",), True, None, id="version-semver"),
    pytest.param(v.valider_version_application, ("3.8",), False, None, id="version-incomplete"),
    pytest.param(v.valider_code_postal_maroc, ("30000",), True, None, id="code-postal"),
    pytest.param(v.valider_montant_positive, (120.50,), True, None, id="montant-positif"),
    pytest.param(v.valider_montant_positive, (-1,), False, None, id="montant-negatif-generique"),
    pytest.param(v.valider_lien_externe, ("https://docs.example.test/guide",), True, None, id="lien-https"),
    pytest.param(v.valider_reference_facture, ("FAC-2026-000042",), True, None, id="reference-facture"),
    pytest.param(v.valider_champ_texte, ("Résumé de panne", 3, 80), True, None, id="champ-texte"),
    pytest.param(v.valider_liste_filiales, (["FES", "RABAT"],), True, None, id="liste-filiales"),
    pytest.param(v.valider_email_client, ("client@example.test",), True, None, id="email-canonique"),
    pytest.param(v.valider_priorite, ("p1",), "P1", None, id="priorite-canonique"),
    pytest.param(v.valider_montant_remboursement, (120.0,), True, None, id="remboursement-sous-plafond"),
    pytest.param(v.valider_plage_dates_ticket, ("2026-01-01", "2026-01-02"), True, None, id="plage-date-ordonnee"),
    pytest.param(v.detecter_ticket_doublon, ("Erreur API", ["Erreur API"]), True, None, id="doublon-identique"),
    pytest.param(v.normaliser_nom_fichier, (r"C:\temp\rapport.pdf",), "rapport.pdf", None, id="nom-sans-chemin"),
    pytest.param(v.valider_piece_jointe_batch, ([{"nom": "a.pdf", "taille_ko": 1}],), True, "ok", id="lot-pieces-valides"),
    pytest.param(v.valider_evenement_audit, ({"horodatage": "2026-01-01", "acteur": "agent", "action": "cloture", "reference": "TCK-1", "empreinte": "abc"},), True, None, id="evenement-audit"),
    pytest.param(v.nettoyer_description_ticket, ("<script>alert(1)</script>",), "&lt;script&gt;alert(1)&lt;/script&gt;", None, id="description-echappee"),
]


@pytest.mark.parametrize("controle,arguments,attendu,cle", SAINS)
def test_validateurs_sains(controle, arguments, attendu, cle):
    resultat = controle(*arguments)
    if cle is not None:
        resultat = resultat[cle]
    assert resultat == attendu


def test_import_csv_accepte_une_ligne_conforme():
    resultat = v.valider_import_lot_csv(
        "titre,description,priorite,filiale\n"
        "Erreur API,Le service est lent,P2,FES\n"
    )
    assert resultat["ok"] is True
    assert len(resultat["lignes"]) == 1
    assert resultat["erreurs"] == []


def test_import_csv_signale_les_colonnes_manquantes():
    resultat = v.valider_import_lot_csv("titre,description\nPanne,API\n")
    assert resultat["ok"] is False
    assert "colonnes manquantes" in resultat["erreurs"][0]


def test_payload_complet_agrège_les_champs_invalides():
    resultat = v.valider_payload_complet(
        {
            "titre": "",
            "description": "",
            "priorite": "p1",
            "filiale": "FES",
            "langue": "FR",
            "telephone": "0600000000",
            "client": "CLI-000001",
        }
    )
    assert resultat["ok"] is False
    assert set(resultat["erreurs"]) == {"titre", "description"}


def test_nettoyage_description_refuse_un_type_invalide():
    with pytest.raises(TypeError):
        v.nettoyer_description_ticket(None)


def test_montant_negatif_est_refuse():
    assert v.valider_montant_remboursement(-150.0) is False
    assert v.valider_montant_remboursement(0.0) is False


def test_priorite_majuscule_est_acceptee():
    assert v.valider_priorite("P1") == "P1"
    assert v.valider_priorite(" p2 ") == "P2"


def test_email_sans_point_domaine_est_refuse():
    assert v.valider_email_client("agent@serveur") is False
    assert v.valider_email_client(" agent@example.test ") is False


def test_doublon_insensible_casse_et_espaces():
    assert v.detecter_ticket_doublon(
        "  Connexion   lente ",
        ["connexion lente"],
    ) is True


def test_plage_dates_inversee_est_refusee():
    assert v.valider_plage_dates_ticket("2026-02-10", "2026-02-09") is False

# BEGIN GENERATED VALIDATION_TEST_REFERENCE
TRACEABILITE_VALIDATION_GENERATED = (
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0001',
        'theme': 'SLA',
        'invariant': "Contrat explicite: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0001, lot 571; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0001.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0002',
        'theme': 'validation',
        'invariant': "Échec visible: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0002, lot 708; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0002.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0003',
        'theme': 'audit',
        'invariant': "Historique immuable: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0003, lot 742; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0003.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0004',
        'theme': 'TVA',
        'invariant': "Contrat explicite: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0004, lot 623; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0004.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0005',
        'theme': 'approbation',
        'invariant': "Compatibilité de rôle: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0005, lot 908; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0005.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0006',
        'theme': 'RBAC',
        'invariant': "Entrée normalisée: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0006, lot 331; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0006.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0007',
        'theme': 'import',
        'invariant': "Compatibilité de rôle: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0007, lot 258; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0007.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0008',
        'theme': 'notification',
        'invariant': "Échec visible: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0008, lot 847; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0008.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0009',
        'theme': 'SLA',
        'invariant': "Entrée normalisée: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0009, lot 545; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0009.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0010',
        'theme': 'validation',
        'invariant': "Répétition sûre: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0010, lot 386; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0010.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0011',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0011, lot 343; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0011.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0012',
        'theme': 'TVA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0012, lot 402; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0012.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0013',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0013, lot 902; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0013.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0014',
        'theme': 'RBAC',
        'invariant': "Contrôle indépendant: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0014, lot 441; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0014.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0015',
        'theme': 'import',
        'invariant': "Contrôle indépendant: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0015, lot 674; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0015.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0016',
        'theme': 'notification',
        'invariant': "Historique immuable: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0016, lot 870; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0016.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0017',
        'theme': 'SLA',
        'invariant': "Trace minimale: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0017, lot 907; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0017.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0018',
        'theme': 'validation',
        'invariant': "Échec visible: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0018, lot 663; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0018.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0019',
        'theme': 'audit',
        'invariant': "Échec visible: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0019, lot 981; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0019.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0020',
        'theme': 'TVA',
        'invariant': "Contrôle indépendant: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0020, lot 234; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0020.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0021',
        'theme': 'approbation',
        'invariant': "Contrôle indépendant: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0021, lot 116; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0021.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0022',
        'theme': 'RBAC',
        'invariant': "Explication localisée: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0022, lot 253; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0022.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0023',
        'theme': 'import',
        'invariant': "Décision reproductible: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0023, lot 981; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0023.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0024',
        'theme': 'notification',
        'invariant': "Contrat explicite: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0024, lot 290; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0024.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0025',
        'theme': 'SLA',
        'invariant': "Historique immuable: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0025, lot 466; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0025.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0026',
        'theme': 'validation',
        'invariant': "Échec visible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0026, lot 998; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0026.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0027',
        'theme': 'audit',
        'invariant': "Historique immuable: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0027, lot 742; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0027.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0028',
        'theme': 'TVA',
        'invariant': "Limite métier: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0028, lot 339; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0028.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0029',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0029, lot 111; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0029.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0030',
        'theme': 'RBAC',
        'invariant': "Contrat explicite: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0030, lot 820; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0030.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0031',
        'theme': 'import',
        'invariant': "Contrôle indépendant: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0031, lot 203; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0031.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0032',
        'theme': 'notification',
        'invariant': "Limite métier: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0032, lot 567; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0032.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0033',
        'theme': 'SLA',
        'invariant': "Entrée normalisée: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0033, lot 473; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0033.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0034',
        'theme': 'validation',
        'invariant': "Historique immuable: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0034, lot 208; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0034.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0035',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0035, lot 403; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0035.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0036',
        'theme': 'TVA',
        'invariant': "Historique immuable: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0036, lot 761; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0036.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0037',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0037, lot 416; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0037.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0038',
        'theme': 'RBAC',
        'invariant': "Contrôle indépendant: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0038, lot 330; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0038.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0039',
        'theme': 'import',
        'invariant': "Explication localisée: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0039, lot 578; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0039.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0040',
        'theme': 'notification',
        'invariant': "Limite métier: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0040, lot 215; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0040.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0041',
        'theme': 'SLA',
        'invariant': "Contrat explicite: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0041, lot 631; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0041.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0042',
        'theme': 'validation',
        'invariant': "Contrat explicite: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0042, lot 686; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0042.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0043',
        'theme': 'audit',
        'invariant': "Décision reproductible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0043, lot 866; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0043.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0044',
        'theme': 'TVA',
        'invariant': "Contrat explicite: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0044, lot 936; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0044.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0045',
        'theme': 'approbation',
        'invariant': "Limite métier: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0045, lot 496; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0045.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0046',
        'theme': 'RBAC',
        'invariant': "Contrôle indépendant: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0046, lot 663; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0046.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0047',
        'theme': 'import',
        'invariant': "Entrée normalisée: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0047, lot 395; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0047.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0048',
        'theme': 'notification',
        'invariant': "Répétition sûre: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0048, lot 637; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0048.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0049',
        'theme': 'SLA',
        'invariant': "Entrée normalisée: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0049, lot 774; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0049.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0050',
        'theme': 'validation',
        'invariant': "Répétition sûre: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0050, lot 906; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0050.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0051',
        'theme': 'audit',
        'invariant': "Contrat explicite: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0051, lot 891; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0051.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0052',
        'theme': 'TVA',
        'invariant': "Répétition sûre: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0052, lot 890; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0052.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0053',
        'theme': 'approbation',
        'invariant': "Décision reproductible: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0053, lot 927; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0053.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0054',
        'theme': 'RBAC',
        'invariant': "Répétition sûre: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0054, lot 624; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0054.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0055',
        'theme': 'import',
        'invariant': "Entrée normalisée: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0055, lot 389; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0055.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0056',
        'theme': 'notification',
        'invariant': "Décision reproductible: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0056, lot 400; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0056.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0057',
        'theme': 'SLA',
        'invariant': "Historique immuable: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0057, lot 956; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0057.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0058',
        'theme': 'validation',
        'invariant': "Trace minimale: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0058, lot 429; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0058.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0059',
        'theme': 'audit',
        'invariant': "Trace minimale: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0059, lot 400; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0059.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0060',
        'theme': 'TVA',
        'invariant': "Échec visible: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0060, lot 545; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0060.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0061',
        'theme': 'approbation',
        'invariant': "Décision reproductible: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0061, lot 166; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0061.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0062',
        'theme': 'RBAC',
        'invariant': "Compatibilité de rôle: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0062, lot 723; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0062.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0063',
        'theme': 'import',
        'invariant': "Limite métier: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0063, lot 642; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0063.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0064',
        'theme': 'notification',
        'invariant': "Contrat explicite: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0064, lot 777; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0064.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0065',
        'theme': 'SLA',
        'invariant': "Compatibilité de rôle: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0065, lot 909; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0065.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0066',
        'theme': 'validation',
        'invariant': "Décision reproductible: contrôler la frontière 15 sans perdre l'état source.",
        'scenario': 'fixture locale 0066, lot 616; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0066.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0067',
        'theme': 'audit',
        'invariant': "Historique immuable: contrôler la frontière 16 sans perdre l'état source.",
        'scenario': 'fixture locale 0067, lot 559; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0067.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0068',
        'theme': 'TVA',
        'invariant': "Échec visible: contrôler la frontière 0 sans perdre l'état source.",
        'scenario': 'fixture locale 0068, lot 314; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0068.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0069',
        'theme': 'approbation',
        'invariant': "Échec visible: contrôler la frontière 1 sans perdre l'état source.",
        'scenario': 'fixture locale 0069, lot 935; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0069.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0070',
        'theme': 'RBAC',
        'invariant': "Contrôle indépendant: contrôler la frontière 2 sans perdre l'état source.",
        'scenario': 'fixture locale 0070, lot 617; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0070.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0071',
        'theme': 'import',
        'invariant': "Entrée normalisée: contrôler la frontière 3 sans perdre l'état source.",
        'scenario': 'fixture locale 0071, lot 501; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0071.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0072',
        'theme': 'notification',
        'invariant': "Trace minimale: contrôler la frontière 4 sans perdre l'état source.",
        'scenario': 'fixture locale 0072, lot 328; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0072.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0073',
        'theme': 'SLA',
        'invariant': "Entrée normalisée: contrôler la frontière 5 sans perdre l'état source.",
        'scenario': 'fixture locale 0073, lot 781; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0073.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0074',
        'theme': 'validation',
        'invariant': "Contrôle indépendant: contrôler la frontière 6 sans perdre l'état source.",
        'scenario': 'fixture locale 0074, lot 252; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0074.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0075',
        'theme': 'audit',
        'invariant': "Répétition sûre: contrôler la frontière 7 sans perdre l'état source.",
        'scenario': 'fixture locale 0075, lot 478; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0075.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0076',
        'theme': 'TVA',
        'invariant': "Explication localisée: contrôler la frontière 8 sans perdre l'état source.",
        'scenario': 'fixture locale 0076, lot 351; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0076.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0077',
        'theme': 'approbation',
        'invariant': "Contrat explicite: contrôler la frontière 9 sans perdre l'état source.",
        'scenario': 'fixture locale 0077, lot 737; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0077.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0078',
        'theme': 'RBAC',
        'invariant': "Trace minimale: contrôler la frontière 10 sans perdre l'état source.",
        'scenario': 'fixture locale 0078, lot 786; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0078.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0079',
        'theme': 'import',
        'invariant': "Contrat explicite: contrôler la frontière 11 sans perdre l'état source.",
        'scenario': 'fixture locale 0079, lot 539; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0079.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0080',
        'theme': 'notification',
        'invariant': "Compatibilité de rôle: contrôler la frontière 12 sans perdre l'état source.",
        'scenario': 'fixture locale 0080, lot 868; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0080.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0081',
        'theme': 'SLA',
        'invariant': "Historique immuable: contrôler la frontière 13 sans perdre l'état source.",
        'scenario': 'fixture locale 0081, lot 468; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0081.',
    },
    {
        'reference': 'VALIDATION_TEST_REFERENCE-0082',
        'theme': 'validation',
        'invariant': "Limite métier: contrôler la frontière 14 sans perdre l'état source.",
        'scenario': 'fixture locale 0082, lot 528; rôle et langue consignés.',
        'verification': 'attendu documenté, résultat comparé, preuve expurgée et référence VALIDATION_TEST_REFERENCE-0082.',
    },
)
