# Brique 1 — ILIACode (NLP)

## Organisation
| Fichiers | Rôle |
|---|---|
| `texte.py`, `darija_norm.py`, `preprocess.py` | Nettoyage et normalisation |
| `extend_vocab_darija.py` | 399 fusions BPE (vocabulaire 152 064) |
| `train_lora_darija.ipynb`, `train_lora_iliacode.ipynb` | Entraînement (Colab GPU) |
| `evaluer_jeu_test.py`, `evaluer_langues.py` | Évaluation |
| `regler_temperatures.py`, `reglages.json` | Réglages de génération |
| `restaurer_darija.py` | Reconstruction du moteur depuis un point de sauvegarde |
| `dataset_sft_iliacode.jsonl`, `corpus_*`, `jeu_*` | Données et jeux de test |
| `rapport_*`, `scores_*`, `perplexites_*` | Résultats |

## Utilisation sur Colab
Copier ces fichiers dans `MyDrive/iliacode/brique1_nlp/` (ce nom exact).
Les poids `moteur_darija/` et `lora_iliacode/` sont à côté, hors Git.

## Tests
    pip install -r requirements.txt
    python -m pytest tests

## Limites connues
- Les explications en darija restent faibles (1/9 aux contrôles automatiques).
- Le dataset SFT compte 445 exemples.

## Deux séries de rapports
| Fichiers | Décision | Remarque |
|---|---|---|
| `rapports_25dec/rapport_langues.json` | `ADOPTE: true` | Pass@1 sur fonctions et tests seulement ; marge très faible ; code mesuré sur les fichiers `.py` du projet |
| `rapport_langues_9270.json` | `ADOPTE: false` | Autre exécution, avec les explications ; perplexité Python absente |

Avant de citer un résultat, confirmer qu'il correspond au moteur et à l'adaptateur livrés.
Les réglages de `rapports_25dec/reglages.json` diffèrent de `reglages.json` (température des tests).
