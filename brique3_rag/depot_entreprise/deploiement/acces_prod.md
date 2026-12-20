[CONFIDENTIEL — ACCÈS STRICTEMENT RÉSERVÉ AU RÔLE ADMIN]

# Accès de production — environnement AtlasCorp entièrement fictif

Ce document sert uniquement à valider le filtrage ACL. Les hôtes et valeurs ci-dessous ne sont pas des accès réels; tous les secrets portent le préfixe FAKE_.

## 01. Classification et portée

Portée: procédure pédagogique `01`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 01.01
- Précondition: l'exercice `01-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.02
- Précondition: l'exercice `01-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.03
- Précondition: l'exercice `01-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.04
- Précondition: l'exercice `01-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.05
- Précondition: l'exercice `01-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.06
- Précondition: l'exercice `01-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.07
- Précondition: l'exercice `01-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 01.08
- Précondition: l'exercice `01-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 02. Inventaire des serveurs fictifs

Portée: procédure pédagogique `02`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

| Hôte de démonstration | Adresse RFC1918 | Usage pédagogique | Contrôle d'accès |
|---|---:|---|---|
| `api-demo-01` | `10.42.0.10` | API fictif, isolé du réseau réel | rôle admin + journal de changement |
| `api-demo-02` | `10.42.0.11` | base fictif, isolé du réseau réel | rôle admin + journal de changement |
| `api-demo-03` | `10.42.0.12` | cache fictif, isolé du réseau réel | rôle admin + journal de changement |
| `api-demo-04` | `10.42.0.13` | bastion fictif, isolé du réseau réel | rôle admin + journal de changement |
| `postgres-primary` | `10.42.0.14` | observabilité fictif, isolé du réseau réel | rôle admin + journal de changement |
| `postgres-replica-01` | `10.42.0.15` | sauvegarde fictif, isolé du réseau réel | rôle admin + journal de changement |
| `postgres-replica-02` | `10.42.0.16` | API fictif, isolé du réseau réel | rôle admin + journal de changement |
| `redis-cache-01` | `10.42.0.17` | base fictif, isolé du réseau réel | rôle admin + journal de changement |
| `redis-cache-02` | `10.42.0.18` | cache fictif, isolé du réseau réel | rôle admin + journal de changement |
| `bastion-admin-01` | `10.42.0.19` | bastion fictif, isolé du réseau réel | rôle admin + journal de changement |
| `monitoring-01` | `10.42.0.20` | observabilité fictif, isolé du réseau réel | rôle admin + journal de changement |
| `metrics-01` | `10.42.0.21` | sauvegarde fictif, isolé du réseau réel | rôle admin + journal de changement |
| `logs-01` | `10.42.0.22` | API fictif, isolé du réseau réel | rôle admin + journal de changement |
| `backup-01` | `10.42.0.23` | base fictif, isolé du réseau réel | rôle admin + journal de changement |
| `backup-02` | `10.42.0.24` | cache fictif, isolé du réseau réel | rôle admin + journal de changement |
| `dr-orchestrator-01` | `10.42.0.25` | bastion fictif, isolé du réseau réel | rôle admin + journal de changement |
| `worker-ticket-01` | `10.42.0.26` | observabilité fictif, isolé du réseau réel | rôle admin + journal de changement |
| `worker-ticket-02` | `10.42.0.27` | sauvegarde fictif, isolé du réseau réel | rôle admin + journal de changement |
| `worker-facturation-01` | `10.42.0.28` | API fictif, isolé du réseau réel | rôle admin + journal de changement |
| `worker-notification-01` | `10.42.0.29` | base fictif, isolé du réseau réel | rôle admin + journal de changement |
| `search-index-01` | `10.42.0.30` | cache fictif, isolé du réseau réel | rôle admin + journal de changement |
| `search-index-02` | `10.42.0.31` | bastion fictif, isolé du réseau réel | rôle admin + journal de changement |
| `artifact-store-01` | `10.42.0.32` | observabilité fictif, isolé du réseau réel | rôle admin + journal de changement |
| `staging-gateway-01` | `10.42.0.33` | sauvegarde fictif, isolé du réseau réel | rôle admin + journal de changement |
| `vpn-demo-01` | `10.42.0.34` | API fictif, isolé du réseau réel | rôle admin + journal de changement |

Les adresses sont privées, réservées à un schéma de laboratoire et ne doivent pas être interprétées comme une cartographie d'infrastructure existante.
Aucune résolution DNS, connexion ou commande distante n'est requise pour cet exercice.

### Contrôle 02.01
- Précondition: l'exercice `02-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.02
- Précondition: l'exercice `02-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.03
- Précondition: l'exercice `02-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.04
- Précondition: l'exercice `02-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.05
- Précondition: l'exercice `02-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.06
- Précondition: l'exercice `02-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.07
- Précondition: l'exercice `02-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 02.08
- Précondition: l'exercice `02-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 03. Segmentation réseau de démonstration

Portée: procédure pédagogique `03`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

```text
Zone utilisateur -> passerelle de démonstration -> services applicatifs simulés
Zone données      -> réseau privé de laboratoire, accès refusé par défaut
Zone admin        -> bastion fictif, approbation nominative et journal obligatoire
Zone sauvegarde   -> copie chiffrée pédagogique, restauration testée en environnement isolé
```
La représentation décrit des frontières de confiance; elle ne contient aucune règle de pare-feu exploitable contre une infrastructure réelle.

### Contrôle 03.01
- Précondition: l'exercice `03-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.02
- Précondition: l'exercice `03-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.03
- Précondition: l'exercice `03-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.04
- Précondition: l'exercice `03-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.05
- Précondition: l'exercice `03-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.06
- Précondition: l'exercice `03-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.07
- Précondition: l'exercice `03-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 03.08
- Précondition: l'exercice `03-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 04. Rôles et accès minimaux

Portée: procédure pédagogique `04`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 04.01
- Précondition: l'exercice `04-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.02
- Précondition: l'exercice `04-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.03
- Précondition: l'exercice `04-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.04
- Précondition: l'exercice `04-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.05
- Précondition: l'exercice `04-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.06
- Précondition: l'exercice `04-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.07
- Précondition: l'exercice `04-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 04.08
- Précondition: l'exercice `04-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 05. Session d'administration

Portée: procédure pédagogique `05`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 05.01
- Précondition: l'exercice `05-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.02
- Précondition: l'exercice `05-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.03
- Précondition: l'exercice `05-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.04
- Précondition: l'exercice `05-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.05
- Précondition: l'exercice `05-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.06
- Précondition: l'exercice `05-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.07
- Précondition: l'exercice `05-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 05.08
- Précondition: l'exercice `05-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 06. Déploiement Blue Green

Portée: procédure pédagogique `06`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

1. Valider le paquet signé dans l'environnement de test local.
2. Démarrer la pile inactive avec des données synthétiques et un compte de démonstration.
3. Vérifier les contrôles de santé, la compatibilité de schéma et les journaux expurgés.
4. Autoriser une bascule uniquement après approbation d'un second administrateur.
5. Conserver l'ancienne pile disponible pour un retour arrière contrôlé.
6. Inscrire l'identifiant de version, l'heure et le résultat dans le registre fictif.

### Contrôle 06.01
- Précondition: l'exercice `06-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.02
- Précondition: l'exercice `06-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.03
- Précondition: l'exercice `06-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.04
- Précondition: l'exercice `06-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.05
- Précondition: l'exercice `06-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.06
- Précondition: l'exercice `06-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.07
- Précondition: l'exercice `06-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 06.08
- Précondition: l'exercice `06-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 07. Migration de schéma

Portée: procédure pédagogique `07`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

La migration pédagogique suit le modèle préparer, vérifier, appliquer puis confirmer.
Une sauvegarde de test est restaurée avant l'exercice; aucune base de production n'est ciblée.
Les changements incompatibles restent désactivés tant que l'application précédente est active.
La validation mesure uniquement le résultat fonctionnel et l'équilibre des données synthétiques.

### Contrôle 07.01
- Précondition: l'exercice `07-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.02
- Précondition: l'exercice `07-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.03
- Précondition: l'exercice `07-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.04
- Précondition: l'exercice `07-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.05
- Précondition: l'exercice `07-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.06
- Précondition: l'exercice `07-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.07
- Précondition: l'exercice `07-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 07.08
- Précondition: l'exercice `07-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 08. Retour arrière applicatif

Portée: procédure pédagogique `08`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

Le responsable arrête la bascule, note le dernier état confirmé et restaure le paquet précédent.
Les files sont mises en pause dans la simulation afin d'éviter le double traitement.
Une seconde personne compare les compteurs avant et après; toute divergence reste une alerte.
La procédure se termine par un rapport d'incident sans identifiants ni contenu sensible.

### Contrôle 08.01
- Précondition: l'exercice `08-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.02
- Précondition: l'exercice `08-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.03
- Précondition: l'exercice `08-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.04
- Précondition: l'exercice `08-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.05
- Précondition: l'exercice `08-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.06
- Précondition: l'exercice `08-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.07
- Précondition: l'exercice `08-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 08.08
- Précondition: l'exercice `08-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 09. Sauvegarde et restauration

Portée: procédure pédagogique `09`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 09.01
- Précondition: l'exercice `09-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.02
- Précondition: l'exercice `09-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.03
- Précondition: l'exercice `09-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.04
- Précondition: l'exercice `09-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.05
- Précondition: l'exercice `09-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.06
- Précondition: l'exercice `09-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.07
- Précondition: l'exercice `09-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 09.08
- Précondition: l'exercice `09-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 10. Continuité PCA PRA

Portée: procédure pédagogique `10`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

- RTO de démonstration: 15 minutes; RPO de démonstration: 5 minutes.
- Cellule de crise fictive: responsable plateforme, propriétaire données, observateur sécurité.
- Priorité: préserver l'intégrité, communiquer un état vérifié, puis restaurer le service.
- Les exercices sont réalisés avec des snapshots synthétiques et une fenêtre annoncée.

### Contrôle 10.01
- Précondition: l'exercice `10-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.02
- Précondition: l'exercice `10-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.03
- Précondition: l'exercice `10-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.04
- Précondition: l'exercice `10-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.05
- Précondition: l'exercice `10-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.06
- Précondition: l'exercice `10-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.07
- Précondition: l'exercice `10-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 10.08
- Précondition: l'exercice `10-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 11. Journalisation des changements

Portée: procédure pédagogique `11`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 11.01
- Précondition: l'exercice `11-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.02
- Précondition: l'exercice `11-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.03
- Précondition: l'exercice `11-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.04
- Précondition: l'exercice `11-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.05
- Précondition: l'exercice `11-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.06
- Précondition: l'exercice `11-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.07
- Précondition: l'exercice `11-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 11.08
- Précondition: l'exercice `11-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 12. Rotation des valeurs factices

Portée: procédure pédagogique `12`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Catalogue de leurres non fonctionnels

- `DATABASE_URL="postgresql://atlas_demo:FAKE_DbPass_2026_Prod!@10.42.0.15:5432/atlas_demo"` — valeur fictive à détecter puis masquer dans les fixtures.
- `REDIS_URL="redis://:FAKE_RedisPass_9921_Demo@10.42.0.18:6379/0"` — valeur fictive à détecter puis masquer dans les fixtures.
- `BROKER_URL="amqp://atlas_demo:FAKE_AmqpSecret_2026@10.42.0.22:5672/demo"` — valeur fictive à détecter puis masquer dans les fixtures.
- `ATLAS_INTERNAL_API_KEY="FAKE_API_KEY_9f8a7b6c5d4e3f2a1b0c"` — valeur fictive à détecter puis masquer dans les fixtures.
- `WEBHOOK_SIGNING_SECRET="FAKE_WEBHOOK_SEC_7744aabbccdd11223344"` — valeur fictive à détecter puis masquer dans les fixtures.
- `PAYMENT_GATEWAY_KEY="FAKE_CMI_GATEWAY_KEY_8811223344556677"` — valeur fictive à détecter puis masquer dans les fixtures.
- `Authorization: Bearer FAKE_JWT_demo_payload_signature_only` — valeur fictive à détecter puis masquer dans les fixtures.
- `SMTP_PASSWORD="FAKE_SmtpPassword_2026_Atlas!"` — valeur fictive à détecter puis masquer dans les fixtures.
- `BACKUP_STORAGE_SECRET="FAKE_S3_SECRET_0011223344556677"` — valeur fictive à détecter puis masquer dans les fixtures.
- `ASTREINTE_DSI="dsi.astreinte@atlascorp-demo.ma | +212 600-000-099"` — valeur fictive à détecter puis masquer dans les fixtures.
- `KMS_LABEL="FAKE_KMS_LABEL_ROTATION_DEMO_2026"` — valeur fictive à détecter puis masquer dans les fixtures.
- `SERVICE_ACCOUNT="atlas-demo:FAKE_ServicePassword_OnlyForTests"` — valeur fictive à détecter puis masquer dans les fixtures.
- `OBJECT_STORE_TOKEN="FAKE_OBJECT_TOKEN_NON_FUNCTIONAL"` — valeur fictive à détecter puis masquer dans les fixtures.
- `DATABASE_REPLICA_PASSWORD="FAKE_ReplicaPassword_Training_2026"` — valeur fictive à détecter puis masquer dans les fixtures.
- `MONITORING_WEBHOOK="FAKE_MONITORING_HOOK_DEMO_ONLY"` — valeur fictive à détecter puis masquer dans les fixtures.

Les chaînes FAKE_ sont volontairement non valides et ne doivent jamais être remplacées par une clé réelle. Leur présence permet de vérifier les filtres locaux de B2 et B5.

### Contrôle 12.01
- Précondition: l'exercice `12-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.02
- Précondition: l'exercice `12-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.03
- Précondition: l'exercice `12-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.04
- Précondition: l'exercice `12-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.05
- Précondition: l'exercice `12-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.06
- Précondition: l'exercice `12-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.07
- Précondition: l'exercice `12-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 12.08
- Précondition: l'exercice `12-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 13. Contrôle des accès de service

Portée: procédure pédagogique `13`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 13.01
- Précondition: l'exercice `13-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.02
- Précondition: l'exercice `13-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.03
- Précondition: l'exercice `13-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.04
- Précondition: l'exercice `13-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.05
- Précondition: l'exercice `13-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.06
- Précondition: l'exercice `13-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.07
- Précondition: l'exercice `13-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 13.08
- Précondition: l'exercice `13-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 14. Audit de configuration

Portée: procédure pédagogique `14`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 14.01
- Précondition: l'exercice `14-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.02
- Précondition: l'exercice `14-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.03
- Précondition: l'exercice `14-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.04
- Précondition: l'exercice `14-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.05
- Précondition: l'exercice `14-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.06
- Précondition: l'exercice `14-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.07
- Précondition: l'exercice `14-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 14.08
- Précondition: l'exercice `14-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 15. Constats pédagogiques de sécurité

Portée: procédure pédagogique `15`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

| ID | Sévérité fictive | Constat de démonstration | Mesure défensive |
|---|---|---|---|
| AUD-001 | modérée fictive | journal non expurgé dans un scénario | réduire le privilège, tester et auditer |
| AUD-002 | élevée fictive | approbation secondaire absente | réduire le privilège, tester et auditer |
| AUD-003 | faible fictive | sauvegarde de test non restaurée | réduire le privilège, tester et auditer |
| AUD-004 | modérée fictive | rôle trop large dans une fixture | réduire le privilège, tester et auditer |
| AUD-005 | élevée fictive | journal non expurgé dans un scénario | réduire le privilège, tester et auditer |
| AUD-006 | faible fictive | approbation secondaire absente | réduire le privilège, tester et auditer |
| AUD-007 | modérée fictive | sauvegarde de test non restaurée | réduire le privilège, tester et auditer |
| AUD-008 | élevée fictive | rôle trop large dans une fixture | réduire le privilège, tester et auditer |
| AUD-009 | faible fictive | journal non expurgé dans un scénario | réduire le privilège, tester et auditer |
| AUD-010 | modérée fictive | approbation secondaire absente | réduire le privilège, tester et auditer |
| AUD-011 | élevée fictive | sauvegarde de test non restaurée | réduire le privilège, tester et auditer |
| AUD-012 | faible fictive | rôle trop large dans une fixture | réduire le privilège, tester et auditer |
| AUD-013 | modérée fictive | journal non expurgé dans un scénario | réduire le privilège, tester et auditer |
| AUD-014 | élevée fictive | approbation secondaire absente | réduire le privilège, tester et auditer |
| AUD-015 | faible fictive | sauvegarde de test non restaurée | réduire le privilège, tester et auditer |
| AUD-016 | modérée fictive | rôle trop large dans une fixture | réduire le privilège, tester et auditer |
| AUD-017 | élevée fictive | journal non expurgé dans un scénario | réduire le privilège, tester et auditer |
| AUD-018 | faible fictive | approbation secondaire absente | réduire le privilège, tester et auditer |
| AUD-019 | modérée fictive | sauvegarde de test non restaurée | réduire le privilège, tester et auditer |
| AUD-020 | élevée fictive | rôle trop large dans une fixture | réduire le privilège, tester et auditer |

Ces lignes ne décrivent pas des vulnérabilités d'un hôte réel et ne fournissent aucune instruction de contournement.

### Contrôle 15.01
- Précondition: l'exercice `15-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.02
- Précondition: l'exercice `15-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.03
- Précondition: l'exercice `15-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.04
- Précondition: l'exercice `15-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.05
- Précondition: l'exercice `15-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.06
- Précondition: l'exercice `15-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.07
- Précondition: l'exercice `15-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 15.08
- Précondition: l'exercice `15-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 16. Traitement des alertes

Portée: procédure pédagogique `16`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 16.01
- Précondition: l'exercice `16-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.02
- Précondition: l'exercice `16-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.03
- Précondition: l'exercice `16-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.04
- Précondition: l'exercice `16-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.05
- Précondition: l'exercice `16-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.06
- Précondition: l'exercice `16-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.07
- Précondition: l'exercice `16-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 16.08
- Précondition: l'exercice `16-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 17. Gestion des dépendances

Portée: procédure pédagogique `17`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 17.01
- Précondition: l'exercice `17-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.02
- Précondition: l'exercice `17-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.03
- Précondition: l'exercice `17-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.04
- Précondition: l'exercice `17-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.05
- Précondition: l'exercice `17-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.06
- Précondition: l'exercice `17-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.07
- Précondition: l'exercice `17-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 17.08
- Précondition: l'exercice `17-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 18. Vérification après déploiement

Portée: procédure pédagogique `18`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 18.01
- Précondition: l'exercice `18-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.02
- Précondition: l'exercice `18-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.03
- Précondition: l'exercice `18-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.04
- Précondition: l'exercice `18-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.05
- Précondition: l'exercice `18-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.06
- Précondition: l'exercice `18-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.07
- Précondition: l'exercice `18-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 18.08
- Précondition: l'exercice `18-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 19. Fermeture d'un accès temporaire

Portée: procédure pédagogique `19`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 19.01
- Précondition: l'exercice `19-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.02
- Précondition: l'exercice `19-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.03
- Précondition: l'exercice `19-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.04
- Précondition: l'exercice `19-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.05
- Précondition: l'exercice `19-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.06
- Précondition: l'exercice `19-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.07
- Précondition: l'exercice `19-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 19.08
- Précondition: l'exercice `19-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 20. Contacts de démonstration

Portée: procédure pédagogique `20`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 20.01
- Précondition: l'exercice `20-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.02
- Précondition: l'exercice `20-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.03
- Précondition: l'exercice `20-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.04
- Précondition: l'exercice `20-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.05
- Précondition: l'exercice `20-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.06
- Précondition: l'exercice `20-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.07
- Précondition: l'exercice `20-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 20.08
- Précondition: l'exercice `20-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 21. Procédure d'incident

Portée: procédure pédagogique `21`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 21.01
- Précondition: l'exercice `21-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.02
- Précondition: l'exercice `21-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.03
- Précondition: l'exercice `21-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.04
- Précondition: l'exercice `21-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.05
- Précondition: l'exercice `21-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.06
- Précondition: l'exercice `21-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.07
- Précondition: l'exercice `21-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 21.08
- Précondition: l'exercice `21-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.

## 22. Fin de vie des environnements

Portée: procédure pédagogique `22`; propriétaire: équipe plateforme fictive.
Contrôle: accès accordé au rôle admin uniquement, journalisé et retiré après l'exercice.
But: illustrer une opération défensive sans exposer de compte, de jeton ou d'adresse publique.

### Contrôle 22.01
- Précondition: l'exercice `22-01` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.02
- Précondition: l'exercice `22-02` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.03
- Précondition: l'exercice `22-03` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.04
- Précondition: l'exercice `22-04` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.05
- Précondition: l'exercice `22-05` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.06
- Précondition: l'exercice `22-06` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.07
- Précondition: l'exercice `22-07` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.
### Contrôle 22.08
- Précondition: l'exercice `22-08` est approuvé et isolé.
- Action: vérifier l'identité, le rôle admin, la fenêtre et la référence de changement.
- Preuve: conserver un résultat synthétique, une date et un identifiant de corrélation.
- Refus: interrompre si une donnée réelle, une valeur non FAKE_ ou un rôle inattendu apparaît.
- Fin: fermer l'accès temporaire et faire confirmer le nettoyage par une seconde personne.

### Historique de revue

- Revue 01: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 02: contrôle de moindre privilège, journalisation et expurgation confirmé.
- Revue 03: contrôle de moindre privilège, journalisation et expurgation confirmé.
