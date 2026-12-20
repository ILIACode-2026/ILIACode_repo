# Conventions techniques et métier AtlasCorp

Référentiel fictif pour les exercices de la Brique 3. Les nombres et identifiants sont des règles de démonstration, pas des procédures d'une entreprise réelle.

## 01. Principes d'ingénierie et responsabilité

**Référence:** `POL-001` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « principes d'ingénierie et responsabilité » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** décrire la précondition avant l'action; refuser les états incomplets avec une erreur traçable.

### Règles opérationnelles
1. **Contrat explicite — POL-001-01.**
   Contexte: la règle porte sur principes d'ingénierie et responsabilité et le seuil de référence `14` du jeu de données `POL-001`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-001-T01`.
   Exemple FR: « Principes d'ingénierie et responsabilité — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
2. **Entrée normalisée — POL-001-02.**
   Contexte: la règle porte sur principes d'ingénierie et responsabilité et le seuil de référence `90` du jeu de données `POL-001`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-001-T02`.
   Exemple FR: « Principes d'ingénierie et responsabilité — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
3. **Décision reproductible — POL-001-03.**
   Contexte: la règle porte sur principes d'ingénierie et responsabilité et le seuil de référence `15` du jeu de données `POL-001`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-001-T03`.
   Exemple FR: « Principes d'ingénierie et responsabilité — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
4. **Trace minimale — POL-001-04.**
   Contexte: la règle porte sur principes d'ingénierie et responsabilité et le seuil de référence `20` du jeu de données `POL-001`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-001-T04`.
   Exemple FR: « Principes d'ingénierie et responsabilité — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
5. **Contrôle indépendant — POL-001-05.**
   Contexte: la règle porte sur principes d'ingénierie et responsabilité et le seuil de référence `25` du jeu de données `POL-001`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-001-T05`.
   Exemple FR: « Principes d'ingénierie et responsabilité — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
6. **Limite métier — POL-001-06.**
   Contexte: la règle porte sur principes d'ingénierie et responsabilité et le seuil de référence `30` du jeu de données `POL-001`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-001-T06`.
   Exemple FR: « Principes d'ingénierie et responsabilité — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-001` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-001`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si principes d'ingénierie et responsabilité échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is principes d'ingénierie et responsabilité verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 02. Nommage métier en français

**Référence:** `POL-002` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « nommage métier en français » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** traiter espaces et casse au point d'entrée; garder la valeur d'origine dans l'audit si elle est utile.

### Règles opérationnelles
1. **Entrée normalisée — POL-002-01.**
   Contexte: la règle porte sur nommage métier en français et le seuil de référence `14` du jeu de données `POL-002`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-002-T01`.
   Exemple FR: « Nommage métier en français — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
2. **Décision reproductible — POL-002-02.**
   Contexte: la règle porte sur nommage métier en français et le seuil de référence `90` du jeu de données `POL-002`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-002-T02`.
   Exemple FR: « Nommage métier en français — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
3. **Trace minimale — POL-002-03.**
   Contexte: la règle porte sur nommage métier en français et le seuil de référence `15` du jeu de données `POL-002`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-002-T03`.
   Exemple FR: « Nommage métier en français — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
4. **Contrôle indépendant — POL-002-04.**
   Contexte: la règle porte sur nommage métier en français et le seuil de référence `20` du jeu de données `POL-002`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-002-T04`.
   Exemple FR: « Nommage métier en français — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
5. **Limite métier — POL-002-05.**
   Contexte: la règle porte sur nommage métier en français et le seuil de référence `25` du jeu de données `POL-002`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-002-T05`.
   Exemple FR: « Nommage métier en français — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
6. **Échec visible — POL-002-06.**
   Contexte: la règle porte sur nommage métier en français et le seuil de référence `30` du jeu de données `POL-002`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-002-T06`.
   Exemple FR: « Nommage métier en français — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-002` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-002`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si nommage métier en français échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is nommage métier en français verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 03. Architecture tickets et facturation

**Référence:** `POL-003` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « architecture tickets et facturation » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fixer horodatage et jeu de données dans le test; éviter les dépendances à l'heure ou à la locale de la machine.

### Règles opérationnelles
1. **Décision reproductible — POL-003-01.**
   Contexte: la règle porte sur architecture tickets et facturation et le seuil de référence `14` du jeu de données `POL-003`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-003-T01`.
   Exemple FR: « Architecture tickets et facturation — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
2. **Trace minimale — POL-003-02.**
   Contexte: la règle porte sur architecture tickets et facturation et le seuil de référence `90` du jeu de données `POL-003`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-003-T02`.
   Exemple FR: « Architecture tickets et facturation — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
3. **Contrôle indépendant — POL-003-03.**
   Contexte: la règle porte sur architecture tickets et facturation et le seuil de référence `15` du jeu de données `POL-003`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-003-T03`.
   Exemple FR: « Architecture tickets et facturation — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
4. **Limite métier — POL-003-04.**
   Contexte: la règle porte sur architecture tickets et facturation et le seuil de référence `20` du jeu de données `POL-003`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-003-T04`.
   Exemple FR: « Architecture tickets et facturation — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
5. **Échec visible — POL-003-05.**
   Contexte: la règle porte sur architecture tickets et facturation et le seuil de référence `25` du jeu de données `POL-003`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-003-T05`.
   Exemple FR: « Architecture tickets et facturation — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
6. **Répétition sûre — POL-003-06.**
   Contexte: la règle porte sur architecture tickets et facturation et le seuil de référence `30` du jeu de données `POL-003`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-003-T06`.
   Exemple FR: « Architecture tickets et facturation — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-003` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-003`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si architecture tickets et facturation échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is architecture tickets et facturation verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 04. Cycle de vie du ticket

**Référence:** `POL-004` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « cycle de vie du ticket » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** associer l'action à une référence de ticket; ne jamais copier de secret ou de donnée personnelle dans le journal.

### Règles opérationnelles
1. **Trace minimale — POL-004-01.**
   Contexte: la règle porte sur cycle de vie du ticket et le seuil de référence `14` du jeu de données `POL-004`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-004-T01`.
   Exemple FR: « Cycle de vie du ticket — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
2. **Contrôle indépendant — POL-004-02.**
   Contexte: la règle porte sur cycle de vie du ticket et le seuil de référence `90` du jeu de données `POL-004`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-004-T02`.
   Exemple FR: « Cycle de vie du ticket — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
3. **Limite métier — POL-004-03.**
   Contexte: la règle porte sur cycle de vie du ticket et le seuil de référence `15` du jeu de données `POL-004`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-004-T03`.
   Exemple FR: « Cycle de vie du ticket — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
4. **Échec visible — POL-004-04.**
   Contexte: la règle porte sur cycle de vie du ticket et le seuil de référence `20` du jeu de données `POL-004`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-004-T04`.
   Exemple FR: « Cycle de vie du ticket — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
5. **Répétition sûre — POL-004-05.**
   Contexte: la règle porte sur cycle de vie du ticket et le seuil de référence `25` du jeu de données `POL-004`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-004-T05`.
   Exemple FR: « Cycle de vie du ticket — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
6. **Compatibilité de rôle — POL-004-06.**
   Contexte: la règle porte sur cycle de vie du ticket et le seuil de référence `30` du jeu de données `POL-004`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-004-T06`.
   Exemple FR: « Cycle de vie du ticket — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-004` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-004`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si cycle de vie du ticket échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is cycle de vie du ticket verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 05. Priorités et délais SLA

**Référence:** `POL-005` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « priorités et délais sla » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** faire vérifier le résultat par une règle distincte; conserver la preuve et l'identifiant de corrélation.

### Règles opérationnelles
1. **Contrôle indépendant — POL-005-01.**
   Contexte: la règle porte sur priorités et délais sla et le seuil de référence `14` du jeu de données `POL-005`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-005-T01`.
   Exemple FR: « Priorités et délais SLA — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
2. **Limite métier — POL-005-02.**
   Contexte: la règle porte sur priorités et délais sla et le seuil de référence `90` du jeu de données `POL-005`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-005-T02`.
   Exemple FR: « Priorités et délais SLA — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
3. **Échec visible — POL-005-03.**
   Contexte: la règle porte sur priorités et délais sla et le seuil de référence `15` du jeu de données `POL-005`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-005-T03`.
   Exemple FR: « Priorités et délais SLA — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
4. **Répétition sûre — POL-005-04.**
   Contexte: la règle porte sur priorités et délais sla et le seuil de référence `20` du jeu de données `POL-005`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-005-T04`.
   Exemple FR: « Priorités et délais SLA — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
5. **Compatibilité de rôle — POL-005-05.**
   Contexte: la règle porte sur priorités et délais sla et le seuil de référence `25` du jeu de données `POL-005`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-005-T05`.
   Exemple FR: « Priorités et délais SLA — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
6. **Explication localisée — POL-005-06.**
   Contexte: la règle porte sur priorités et délais sla et le seuil de référence `30` du jeu de données `POL-005`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-005-T06`.
   Exemple FR: « Priorités et délais SLA — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-005` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-005`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si priorités et délais sla échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is priorités et délais sla verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 06. Calendrier ouvré marocain

**Référence:** `POL-006` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « calendrier ouvré marocain » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester les valeurs juste avant et après le seuil; documenter la borne incluse ou exclue.

### Règles opérationnelles
1. **Limite métier — POL-006-01.**
   Contexte: la règle porte sur calendrier ouvré marocain et le seuil de référence `14` du jeu de données `POL-006`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-006-T01`.
   Exemple FR: « Calendrier ouvré marocain — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
2. **Échec visible — POL-006-02.**
   Contexte: la règle porte sur calendrier ouvré marocain et le seuil de référence `90` du jeu de données `POL-006`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-006-T02`.
   Exemple FR: « Calendrier ouvré marocain — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
3. **Répétition sûre — POL-006-03.**
   Contexte: la règle porte sur calendrier ouvré marocain et le seuil de référence `15` du jeu de données `POL-006`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-006-T03`.
   Exemple FR: « Calendrier ouvré marocain — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
4. **Compatibilité de rôle — POL-006-04.**
   Contexte: la règle porte sur calendrier ouvré marocain et le seuil de référence `20` du jeu de données `POL-006`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-006-T04`.
   Exemple FR: « Calendrier ouvré marocain — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
5. **Explication localisée — POL-006-05.**
   Contexte: la règle porte sur calendrier ouvré marocain et le seuil de référence `25` du jeu de données `POL-006`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-006-T05`.
   Exemple FR: « Calendrier ouvré marocain — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
6. **Historique immuable — POL-006-06.**
   Contexte: la règle porte sur calendrier ouvré marocain et le seuil de référence `30` du jeu de données `POL-006`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-006-T06`.
   Exemple FR: « Calendrier ouvré marocain — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-006` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-006`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si calendrier ouvré marocain échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is calendrier ouvré marocain verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 07. Traitement des clients VIP

**Référence:** `POL-007` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « traitement des clients vip » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** retourner une erreur explicite plutôt qu'un succès par défaut; ne pas masquer un défaut derrière une valeur de repli.

### Règles opérationnelles
1. **Échec visible — POL-007-01.**
   Contexte: la règle porte sur traitement des clients vip et le seuil de référence `14` du jeu de données `POL-007`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-007-T01`.
   Exemple FR: « Traitement des clients VIP — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
2. **Répétition sûre — POL-007-02.**
   Contexte: la règle porte sur traitement des clients vip et le seuil de référence `90` du jeu de données `POL-007`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-007-T02`.
   Exemple FR: « Traitement des clients VIP — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
3. **Compatibilité de rôle — POL-007-03.**
   Contexte: la règle porte sur traitement des clients vip et le seuil de référence `15` du jeu de données `POL-007`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-007-T03`.
   Exemple FR: « Traitement des clients VIP — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
4. **Explication localisée — POL-007-04.**
   Contexte: la règle porte sur traitement des clients vip et le seuil de référence `20` du jeu de données `POL-007`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-007-T04`.
   Exemple FR: « Traitement des clients VIP — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
5. **Historique immuable — POL-007-05.**
   Contexte: la règle porte sur traitement des clients vip et le seuil de référence `25` du jeu de données `POL-007`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-007-T05`.
   Exemple FR: « Traitement des clients VIP — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
6. **Contrat explicite — POL-007-06.**
   Contexte: la règle porte sur traitement des clients vip et le seuil de référence `30` du jeu de données `POL-007`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-007-T06`.
   Exemple FR: « Traitement des clients VIP — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-007` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-007`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si traitement des clients vip échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is traitement des clients vip verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 08. Transitions de statut autorisées

**Référence:** `POL-008` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « transitions de statut autorisées » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester deux exécutions du même scénario; préserver l'idempotence et l'état initial.

### Règles opérationnelles
1. **Répétition sûre — POL-008-01.**
   Contexte: la règle porte sur transitions de statut autorisées et le seuil de référence `14` du jeu de données `POL-008`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-008-T01`.
   Exemple FR: « Transitions de statut autorisées — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
2. **Compatibilité de rôle — POL-008-02.**
   Contexte: la règle porte sur transitions de statut autorisées et le seuil de référence `90` du jeu de données `POL-008`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-008-T02`.
   Exemple FR: « Transitions de statut autorisées — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
3. **Explication localisée — POL-008-03.**
   Contexte: la règle porte sur transitions de statut autorisées et le seuil de référence `15` du jeu de données `POL-008`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-008-T03`.
   Exemple FR: « Transitions de statut autorisées — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
4. **Historique immuable — POL-008-04.**
   Contexte: la règle porte sur transitions de statut autorisées et le seuil de référence `20` du jeu de données `POL-008`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-008-T04`.
   Exemple FR: « Transitions de statut autorisées — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
5. **Contrat explicite — POL-008-05.**
   Contexte: la règle porte sur transitions de statut autorisées et le seuil de référence `25` du jeu de données `POL-008`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-008-T05`.
   Exemple FR: « Transitions de statut autorisées — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
6. **Entrée normalisée — POL-008-06.**
   Contexte: la règle porte sur transitions de statut autorisées et le seuil de référence `30` du jeu de données `POL-008`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-008-T06`.
   Exemple FR: « Transitions de statut autorisées — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-008` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-008`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si transitions de statut autorisées échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is transitions de statut autorisées verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 09. Réouverture et rétention

**Référence:** `POL-009` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « réouverture et rétention » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** vérifier le rôle nécessaire à l'opération; refuser une opération sans privilège minimal.

### Règles opérationnelles
1. **Compatibilité de rôle — POL-009-01.**
   Contexte: la règle porte sur réouverture et rétention et le seuil de référence `14` du jeu de données `POL-009`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-009-T01`.
   Exemple FR: « Réouverture et rétention — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
2. **Explication localisée — POL-009-02.**
   Contexte: la règle porte sur réouverture et rétention et le seuil de référence `90` du jeu de données `POL-009`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-009-T02`.
   Exemple FR: « Réouverture et rétention — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
3. **Historique immuable — POL-009-03.**
   Contexte: la règle porte sur réouverture et rétention et le seuil de référence `15` du jeu de données `POL-009`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-009-T03`.
   Exemple FR: « Réouverture et rétention — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
4. **Contrat explicite — POL-009-04.**
   Contexte: la règle porte sur réouverture et rétention et le seuil de référence `20` du jeu de données `POL-009`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-009-T04`.
   Exemple FR: « Réouverture et rétention — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
5. **Entrée normalisée — POL-009-05.**
   Contexte: la règle porte sur réouverture et rétention et le seuil de référence `25` du jeu de données `POL-009`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-009-T05`.
   Exemple FR: « Réouverture et rétention — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
6. **Décision reproductible — POL-009-06.**
   Contexte: la règle porte sur réouverture et rétention et le seuil de référence `30` du jeu de données `POL-009`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-009-T06`.
   Exemple FR: « Réouverture et rétention — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-009` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-009`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si réouverture et rétention échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is réouverture et rétention verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 10. Assignation et compétences

**Référence:** `POL-010` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « assignation et compétences » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fournir une réponse FR, EN ou Darija; conserver les codes d'erreur indépendants de la langue.

### Règles opérationnelles
1. **Explication localisée — POL-010-01.**
   Contexte: la règle porte sur assignation et compétences et le seuil de référence `14` du jeu de données `POL-010`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-010-T01`.
   Exemple FR: « Assignation et compétences — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
2. **Historique immuable — POL-010-02.**
   Contexte: la règle porte sur assignation et compétences et le seuil de référence `90` du jeu de données `POL-010`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-010-T02`.
   Exemple FR: « Assignation et compétences — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
3. **Contrat explicite — POL-010-03.**
   Contexte: la règle porte sur assignation et compétences et le seuil de référence `15` du jeu de données `POL-010`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-010-T03`.
   Exemple FR: « Assignation et compétences — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
4. **Entrée normalisée — POL-010-04.**
   Contexte: la règle porte sur assignation et compétences et le seuil de référence `20` du jeu de données `POL-010`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-010-T04`.
   Exemple FR: « Assignation et compétences — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
5. **Décision reproductible — POL-010-05.**
   Contexte: la règle porte sur assignation et compétences et le seuil de référence `25` du jeu de données `POL-010`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-010-T05`.
   Exemple FR: « Assignation et compétences — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
6. **Trace minimale — POL-010-06.**
   Contexte: la règle porte sur assignation et compétences et le seuil de référence `30` du jeu de données `POL-010`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-010-T06`.
   Exemple FR: « Assignation et compétences — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-010` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-010`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si assignation et compétences échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is assignation et compétences verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 11. Escalade N1 N2 N3

**Référence:** `POL-011` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « escalade n1 n2 n3 » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** ajouter un événement au lieu d'écraser l'ancien; lier les entrées consécutives par une empreinte.

### Règles opérationnelles
1. **Historique immuable — POL-011-01.**
   Contexte: la règle porte sur escalade n1 n2 n3 et le seuil de référence `14` du jeu de données `POL-011`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-011-T01`.
   Exemple FR: « Escalade N1 N2 N3 — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
2. **Contrat explicite — POL-011-02.**
   Contexte: la règle porte sur escalade n1 n2 n3 et le seuil de référence `90` du jeu de données `POL-011`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-011-T02`.
   Exemple FR: « Escalade N1 N2 N3 — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
3. **Entrée normalisée — POL-011-03.**
   Contexte: la règle porte sur escalade n1 n2 n3 et le seuil de référence `15` du jeu de données `POL-011`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-011-T03`.
   Exemple FR: « Escalade N1 N2 N3 — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
4. **Décision reproductible — POL-011-04.**
   Contexte: la règle porte sur escalade n1 n2 n3 et le seuil de référence `20` du jeu de données `POL-011`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-011-T04`.
   Exemple FR: « Escalade N1 N2 N3 — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
5. **Trace minimale — POL-011-05.**
   Contexte: la règle porte sur escalade n1 n2 n3 et le seuil de référence `25` du jeu de données `POL-011`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-011-T05`.
   Exemple FR: « Escalade N1 N2 N3 — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
6. **Contrôle indépendant — POL-011-06.**
   Contexte: la règle porte sur escalade n1 n2 n3 et le seuil de référence `30` du jeu de données `POL-011`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-011-T06`.
   Exemple FR: « Escalade N1 N2 N3 — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-011` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-011`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si escalade n1 n2 n3 échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is escalade n1 n2 n3 verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 12. Séparation des pouvoirs

**Référence:** `POL-012` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « séparation des pouvoirs » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** décrire la précondition avant l'action; refuser les états incomplets avec une erreur traçable.

### Règles opérationnelles
1. **Contrat explicite — POL-012-01.**
   Contexte: la règle porte sur séparation des pouvoirs et le seuil de référence `14` du jeu de données `POL-012`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-012-T01`.
   Exemple FR: « Séparation des pouvoirs — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
2. **Entrée normalisée — POL-012-02.**
   Contexte: la règle porte sur séparation des pouvoirs et le seuil de référence `90` du jeu de données `POL-012`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-012-T02`.
   Exemple FR: « Séparation des pouvoirs — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
3. **Décision reproductible — POL-012-03.**
   Contexte: la règle porte sur séparation des pouvoirs et le seuil de référence `15` du jeu de données `POL-012`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-012-T03`.
   Exemple FR: « Séparation des pouvoirs — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
4. **Trace minimale — POL-012-04.**
   Contexte: la règle porte sur séparation des pouvoirs et le seuil de référence `20` du jeu de données `POL-012`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-012-T04`.
   Exemple FR: « Séparation des pouvoirs — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
5. **Contrôle indépendant — POL-012-05.**
   Contexte: la règle porte sur séparation des pouvoirs et le seuil de référence `25` du jeu de données `POL-012`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-012-T05`.
   Exemple FR: « Séparation des pouvoirs — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
6. **Limite métier — POL-012-06.**
   Contexte: la règle porte sur séparation des pouvoirs et le seuil de référence `30` du jeu de données `POL-012`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-012-T06`.
   Exemple FR: « Séparation des pouvoirs — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-012` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-012`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si séparation des pouvoirs échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is séparation des pouvoirs verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 13. Approbation des remboursements

**Référence:** `POL-013` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « approbation des remboursements » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** traiter espaces et casse au point d'entrée; garder la valeur d'origine dans l'audit si elle est utile.

### Règles opérationnelles
1. **Entrée normalisée — POL-013-01.**
   Contexte: la règle porte sur approbation des remboursements et le seuil de référence `14` du jeu de données `POL-013`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-013-T01`.
   Exemple FR: « Approbation des remboursements — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
2. **Décision reproductible — POL-013-02.**
   Contexte: la règle porte sur approbation des remboursements et le seuil de référence `90` du jeu de données `POL-013`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-013-T02`.
   Exemple FR: « Approbation des remboursements — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
3. **Trace minimale — POL-013-03.**
   Contexte: la règle porte sur approbation des remboursements et le seuil de référence `15` du jeu de données `POL-013`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-013-T03`.
   Exemple FR: « Approbation des remboursements — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
4. **Contrôle indépendant — POL-013-04.**
   Contexte: la règle porte sur approbation des remboursements et le seuil de référence `20` du jeu de données `POL-013`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-013-T04`.
   Exemple FR: « Approbation des remboursements — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
5. **Limite métier — POL-013-05.**
   Contexte: la règle porte sur approbation des remboursements et le seuil de référence `25` du jeu de données `POL-013`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-013-T05`.
   Exemple FR: « Approbation des remboursements — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
6. **Échec visible — POL-013-06.**
   Contexte: la règle porte sur approbation des remboursements et le seuil de référence `30` du jeu de données `POL-013`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-013-T06`.
   Exemple FR: « Approbation des remboursements — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-013` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-013`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si approbation des remboursements échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is approbation des remboursements verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 14. Notifications multilingues

**Référence:** `POL-014` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « notifications multilingues » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fixer horodatage et jeu de données dans le test; éviter les dépendances à l'heure ou à la locale de la machine.

### Règles opérationnelles
1. **Décision reproductible — POL-014-01.**
   Contexte: la règle porte sur notifications multilingues et le seuil de référence `14` du jeu de données `POL-014`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-014-T01`.
   Exemple FR: « Notifications multilingues — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
2. **Trace minimale — POL-014-02.**
   Contexte: la règle porte sur notifications multilingues et le seuil de référence `90` du jeu de données `POL-014`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-014-T02`.
   Exemple FR: « Notifications multilingues — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
3. **Contrôle indépendant — POL-014-03.**
   Contexte: la règle porte sur notifications multilingues et le seuil de référence `15` du jeu de données `POL-014`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-014-T03`.
   Exemple FR: « Notifications multilingues — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
4. **Limite métier — POL-014-04.**
   Contexte: la règle porte sur notifications multilingues et le seuil de référence `20` du jeu de données `POL-014`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-014-T04`.
   Exemple FR: « Notifications multilingues — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
5. **Échec visible — POL-014-05.**
   Contexte: la règle porte sur notifications multilingues et le seuil de référence `25` du jeu de données `POL-014`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-014-T05`.
   Exemple FR: « Notifications multilingues — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
6. **Répétition sûre — POL-014-06.**
   Contexte: la règle porte sur notifications multilingues et le seuil de référence `30` du jeu de données `POL-014`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-014-T06`.
   Exemple FR: « Notifications multilingues — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-014` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-014`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si notifications multilingues échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is notifications multilingues verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 15. Quota et délivrabilité

**Référence:** `POL-015` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « quota et délivrabilité » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** associer l'action à une référence de ticket; ne jamais copier de secret ou de donnée personnelle dans le journal.

### Règles opérationnelles
1. **Trace minimale — POL-015-01.**
   Contexte: la règle porte sur quota et délivrabilité et le seuil de référence `14` du jeu de données `POL-015`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-015-T01`.
   Exemple FR: « Quota et délivrabilité — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
2. **Contrôle indépendant — POL-015-02.**
   Contexte: la règle porte sur quota et délivrabilité et le seuil de référence `90` du jeu de données `POL-015`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-015-T02`.
   Exemple FR: « Quota et délivrabilité — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
3. **Limite métier — POL-015-03.**
   Contexte: la règle porte sur quota et délivrabilité et le seuil de référence `15` du jeu de données `POL-015`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-015-T03`.
   Exemple FR: « Quota et délivrabilité — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
4. **Échec visible — POL-015-04.**
   Contexte: la règle porte sur quota et délivrabilité et le seuil de référence `20` du jeu de données `POL-015`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-015-T04`.
   Exemple FR: « Quota et délivrabilité — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
5. **Répétition sûre — POL-015-05.**
   Contexte: la règle porte sur quota et délivrabilité et le seuil de référence `25` du jeu de données `POL-015`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-015-T05`.
   Exemple FR: « Quota et délivrabilité — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
6. **Compatibilité de rôle — POL-015-06.**
   Contexte: la règle porte sur quota et délivrabilité et le seuil de référence `30` du jeu de données `POL-015`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-015-T06`.
   Exemple FR: « Quota et délivrabilité — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-015` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-015`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si quota et délivrabilité échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is quota et délivrabilité verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 16. Traçabilité SHA-256

**Référence:** `POL-016` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « traçabilité sha-256 » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** faire vérifier le résultat par une règle distincte; conserver la preuve et l'identifiant de corrélation.

### Règles opérationnelles
1. **Contrôle indépendant — POL-016-01.**
   Contexte: la règle porte sur traçabilité sha-256 et le seuil de référence `14` du jeu de données `POL-016`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-016-T01`.
   Exemple FR: « Traçabilité SHA-256 — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
2. **Limite métier — POL-016-02.**
   Contexte: la règle porte sur traçabilité sha-256 et le seuil de référence `90` du jeu de données `POL-016`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-016-T02`.
   Exemple FR: « Traçabilité SHA-256 — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
3. **Échec visible — POL-016-03.**
   Contexte: la règle porte sur traçabilité sha-256 et le seuil de référence `15` du jeu de données `POL-016`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-016-T03`.
   Exemple FR: « Traçabilité SHA-256 — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
4. **Répétition sûre — POL-016-04.**
   Contexte: la règle porte sur traçabilité sha-256 et le seuil de référence `20` du jeu de données `POL-016`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-016-T04`.
   Exemple FR: « Traçabilité SHA-256 — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
5. **Compatibilité de rôle — POL-016-05.**
   Contexte: la règle porte sur traçabilité sha-256 et le seuil de référence `25` du jeu de données `POL-016`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-016-T05`.
   Exemple FR: « Traçabilité SHA-256 — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
6. **Explication localisée — POL-016-06.**
   Contexte: la règle porte sur traçabilité sha-256 et le seuil de référence `30` du jeu de données `POL-016`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-016-T06`.
   Exemple FR: « Traçabilité SHA-256 — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-016` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-016`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si traçabilité sha-256 échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is traçabilité sha-256 verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 17. Journal comptable CGNC

**Référence:** `POL-017` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « journal comptable cgnc » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester les valeurs juste avant et après le seuil; documenter la borne incluse ou exclue.

### Règles opérationnelles
1. **Limite métier — POL-017-01.**
   Contexte: la règle porte sur journal comptable cgnc et le seuil de référence `14` du jeu de données `POL-017`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-017-T01`.
   Exemple FR: « Journal comptable CGNC — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
2. **Échec visible — POL-017-02.**
   Contexte: la règle porte sur journal comptable cgnc et le seuil de référence `90` du jeu de données `POL-017`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-017-T02`.
   Exemple FR: « Journal comptable CGNC — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
3. **Répétition sûre — POL-017-03.**
   Contexte: la règle porte sur journal comptable cgnc et le seuil de référence `15` du jeu de données `POL-017`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-017-T03`.
   Exemple FR: « Journal comptable CGNC — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
4. **Compatibilité de rôle — POL-017-04.**
   Contexte: la règle porte sur journal comptable cgnc et le seuil de référence `20` du jeu de données `POL-017`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-017-T04`.
   Exemple FR: « Journal comptable CGNC — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
5. **Explication localisée — POL-017-05.**
   Contexte: la règle porte sur journal comptable cgnc et le seuil de référence `25` du jeu de données `POL-017`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-017-T05`.
   Exemple FR: « Journal comptable CGNC — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
6. **Historique immuable — POL-017-06.**
   Contexte: la règle porte sur journal comptable cgnc et le seuil de référence `30` du jeu de données `POL-017`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-017-T06`.
   Exemple FR: « Journal comptable CGNC — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-017` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-017`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si journal comptable cgnc échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is journal comptable cgnc verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 18. Précision financière Decimal

**Référence:** `POL-018` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « précision financière decimal » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** retourner une erreur explicite plutôt qu'un succès par défaut; ne pas masquer un défaut derrière une valeur de repli.

### Règles opérationnelles
1. **Échec visible — POL-018-01.**
   Contexte: la règle porte sur précision financière decimal et le seuil de référence `14` du jeu de données `POL-018`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-018-T01`.
   Exemple FR: « Précision financière Decimal — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
2. **Répétition sûre — POL-018-02.**
   Contexte: la règle porte sur précision financière decimal et le seuil de référence `90` du jeu de données `POL-018`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-018-T02`.
   Exemple FR: « Précision financière Decimal — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
3. **Compatibilité de rôle — POL-018-03.**
   Contexte: la règle porte sur précision financière decimal et le seuil de référence `15` du jeu de données `POL-018`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-018-T03`.
   Exemple FR: « Précision financière Decimal — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
4. **Explication localisée — POL-018-04.**
   Contexte: la règle porte sur précision financière decimal et le seuil de référence `20` du jeu de données `POL-018`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-018-T04`.
   Exemple FR: « Précision financière Decimal — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
5. **Historique immuable — POL-018-05.**
   Contexte: la règle porte sur précision financière decimal et le seuil de référence `25` du jeu de données `POL-018`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-018-T05`.
   Exemple FR: « Précision financière Decimal — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
6. **Contrat explicite — POL-018-06.**
   Contexte: la règle porte sur précision financière decimal et le seuil de référence `30` du jeu de données `POL-018`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-018-T06`.
   Exemple FR: « Précision financière Decimal — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-018` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-018`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si précision financière decimal échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is précision financière decimal verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 19. Grille TVA pédagogique

**Référence:** `POL-019` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « grille tva pédagogique » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester deux exécutions du même scénario; préserver l'idempotence et l'état initial.

### Règles opérationnelles
1. **Répétition sûre — POL-019-01.**
   Contexte: la règle porte sur grille tva pédagogique et le seuil de référence `14` du jeu de données `POL-019`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-019-T01`.
   Exemple FR: « Grille TVA pédagogique — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
2. **Compatibilité de rôle — POL-019-02.**
   Contexte: la règle porte sur grille tva pédagogique et le seuil de référence `90` du jeu de données `POL-019`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-019-T02`.
   Exemple FR: « Grille TVA pédagogique — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
3. **Explication localisée — POL-019-03.**
   Contexte: la règle porte sur grille tva pédagogique et le seuil de référence `15` du jeu de données `POL-019`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-019-T03`.
   Exemple FR: « Grille TVA pédagogique — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
4. **Historique immuable — POL-019-04.**
   Contexte: la règle porte sur grille tva pédagogique et le seuil de référence `20` du jeu de données `POL-019`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-019-T04`.
   Exemple FR: « Grille TVA pédagogique — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
5. **Contrat explicite — POL-019-05.**
   Contexte: la règle porte sur grille tva pédagogique et le seuil de référence `25` du jeu de données `POL-019`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-019-T05`.
   Exemple FR: « Grille TVA pédagogique — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
6. **Entrée normalisée — POL-019-06.**
   Contexte: la règle porte sur grille tva pédagogique et le seuil de référence `30` du jeu de données `POL-019`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-019-T06`.
   Exemple FR: « Grille TVA pédagogique — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-019` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-019`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si grille tva pédagogique échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is grille tva pédagogique verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 20. Remises et fidélité

**Référence:** `POL-020` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « remises et fidélité » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** vérifier le rôle nécessaire à l'opération; refuser une opération sans privilège minimal.

### Règles opérationnelles
1. **Compatibilité de rôle — POL-020-01.**
   Contexte: la règle porte sur remises et fidélité et le seuil de référence `14` du jeu de données `POL-020`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-020-T01`.
   Exemple FR: « Remises et fidélité — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
2. **Explication localisée — POL-020-02.**
   Contexte: la règle porte sur remises et fidélité et le seuil de référence `90` du jeu de données `POL-020`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-020-T02`.
   Exemple FR: « Remises et fidélité — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
3. **Historique immuable — POL-020-03.**
   Contexte: la règle porte sur remises et fidélité et le seuil de référence `15` du jeu de données `POL-020`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-020-T03`.
   Exemple FR: « Remises et fidélité — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
4. **Contrat explicite — POL-020-04.**
   Contexte: la règle porte sur remises et fidélité et le seuil de référence `20` du jeu de données `POL-020`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-020-T04`.
   Exemple FR: « Remises et fidélité — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
5. **Entrée normalisée — POL-020-05.**
   Contexte: la règle porte sur remises et fidélité et le seuil de référence `25` du jeu de données `POL-020`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-020-T05`.
   Exemple FR: « Remises et fidélité — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
6. **Décision reproductible — POL-020-06.**
   Contexte: la règle porte sur remises et fidélité et le seuil de référence `30` du jeu de données `POL-020`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-020-T06`.
   Exemple FR: « Remises et fidélité — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-020` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-020`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si remises et fidélité échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is remises et fidélité verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 21. Codes promotionnels

**Référence:** `POL-021` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « codes promotionnels » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fournir une réponse FR, EN ou Darija; conserver les codes d'erreur indépendants de la langue.

### Règles opérationnelles
1. **Explication localisée — POL-021-01.**
   Contexte: la règle porte sur codes promotionnels et le seuil de référence `14` du jeu de données `POL-021`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-021-T01`.
   Exemple FR: « Codes promotionnels — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
2. **Historique immuable — POL-021-02.**
   Contexte: la règle porte sur codes promotionnels et le seuil de référence `90` du jeu de données `POL-021`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-021-T02`.
   Exemple FR: « Codes promotionnels — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
3. **Contrat explicite — POL-021-03.**
   Contexte: la règle porte sur codes promotionnels et le seuil de référence `15` du jeu de données `POL-021`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-021-T03`.
   Exemple FR: « Codes promotionnels — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
4. **Entrée normalisée — POL-021-04.**
   Contexte: la règle porte sur codes promotionnels et le seuil de référence `20` du jeu de données `POL-021`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-021-T04`.
   Exemple FR: « Codes promotionnels — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
5. **Décision reproductible — POL-021-05.**
   Contexte: la règle porte sur codes promotionnels et le seuil de référence `25` du jeu de données `POL-021`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-021-T05`.
   Exemple FR: « Codes promotionnels — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
6. **Trace minimale — POL-021-06.**
   Contexte: la règle porte sur codes promotionnels et le seuil de référence `30` du jeu de données `POL-021`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-021-T06`.
   Exemple FR: « Codes promotionnels — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-021` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-021`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si codes promotionnels échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is codes promotionnels verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 22. Paiements partiels

**Référence:** `POL-022` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « paiements partiels » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** ajouter un événement au lieu d'écraser l'ancien; lier les entrées consécutives par une empreinte.

### Règles opérationnelles
1. **Historique immuable — POL-022-01.**
   Contexte: la règle porte sur paiements partiels et le seuil de référence `14` du jeu de données `POL-022`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-022-T01`.
   Exemple FR: « Paiements partiels — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
2. **Contrat explicite — POL-022-02.**
   Contexte: la règle porte sur paiements partiels et le seuil de référence `90` du jeu de données `POL-022`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-022-T02`.
   Exemple FR: « Paiements partiels — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
3. **Entrée normalisée — POL-022-03.**
   Contexte: la règle porte sur paiements partiels et le seuil de référence `15` du jeu de données `POL-022`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-022-T03`.
   Exemple FR: « Paiements partiels — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
4. **Décision reproductible — POL-022-04.**
   Contexte: la règle porte sur paiements partiels et le seuil de référence `20` du jeu de données `POL-022`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-022-T04`.
   Exemple FR: « Paiements partiels — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
5. **Trace minimale — POL-022-05.**
   Contexte: la règle porte sur paiements partiels et le seuil de référence `25` du jeu de données `POL-022`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-022-T05`.
   Exemple FR: « Paiements partiels — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
6. **Contrôle indépendant — POL-022-06.**
   Contexte: la règle porte sur paiements partiels et le seuil de référence `30` du jeu de données `POL-022`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-022-T06`.
   Exemple FR: « Paiements partiels — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-022` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-022`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si paiements partiels échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is paiements partiels verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 23. Avoirs et rapprochement

**Référence:** `POL-023` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « avoirs et rapprochement » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** décrire la précondition avant l'action; refuser les états incomplets avec une erreur traçable.

### Règles opérationnelles
1. **Contrat explicite — POL-023-01.**
   Contexte: la règle porte sur avoirs et rapprochement et le seuil de référence `14` du jeu de données `POL-023`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-023-T01`.
   Exemple FR: « Avoirs et rapprochement — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
2. **Entrée normalisée — POL-023-02.**
   Contexte: la règle porte sur avoirs et rapprochement et le seuil de référence `90` du jeu de données `POL-023`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-023-T02`.
   Exemple FR: « Avoirs et rapprochement — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
3. **Décision reproductible — POL-023-03.**
   Contexte: la règle porte sur avoirs et rapprochement et le seuil de référence `15` du jeu de données `POL-023`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-023-T03`.
   Exemple FR: « Avoirs et rapprochement — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
4. **Trace minimale — POL-023-04.**
   Contexte: la règle porte sur avoirs et rapprochement et le seuil de référence `20` du jeu de données `POL-023`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-023-T04`.
   Exemple FR: « Avoirs et rapprochement — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
5. **Contrôle indépendant — POL-023-05.**
   Contexte: la règle porte sur avoirs et rapprochement et le seuil de référence `25` du jeu de données `POL-023`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-023-T05`.
   Exemple FR: « Avoirs et rapprochement — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
6. **Limite métier — POL-023-06.**
   Contexte: la règle porte sur avoirs et rapprochement et le seuil de référence `30` du jeu de données `POL-023`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-023-T06`.
   Exemple FR: « Avoirs et rapprochement — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-023` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-023`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si avoirs et rapprochement échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is avoirs et rapprochement verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 24. Retards et relances

**Référence:** `POL-024` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « retards et relances » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** traiter espaces et casse au point d'entrée; garder la valeur d'origine dans l'audit si elle est utile.

### Règles opérationnelles
1. **Entrée normalisée — POL-024-01.**
   Contexte: la règle porte sur retards et relances et le seuil de référence `14` du jeu de données `POL-024`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-024-T01`.
   Exemple FR: « Retards et relances — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
2. **Décision reproductible — POL-024-02.**
   Contexte: la règle porte sur retards et relances et le seuil de référence `90` du jeu de données `POL-024`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-024-T02`.
   Exemple FR: « Retards et relances — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
3. **Trace minimale — POL-024-03.**
   Contexte: la règle porte sur retards et relances et le seuil de référence `15` du jeu de données `POL-024`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-024-T03`.
   Exemple FR: « Retards et relances — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
4. **Contrôle indépendant — POL-024-04.**
   Contexte: la règle porte sur retards et relances et le seuil de référence `20` du jeu de données `POL-024`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-024-T04`.
   Exemple FR: « Retards et relances — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
5. **Limite métier — POL-024-05.**
   Contexte: la règle porte sur retards et relances et le seuil de référence `25` du jeu de données `POL-024`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-024-T05`.
   Exemple FR: « Retards et relances — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
6. **Échec visible — POL-024-06.**
   Contexte: la règle porte sur retards et relances et le seuil de référence `30` du jeu de données `POL-024`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-024-T06`.
   Exemple FR: « Retards et relances — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-024` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-024`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si retards et relances échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is retards et relances verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 25. Plans SaaS et prorata

**Référence:** `POL-025` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « plans saas et prorata » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fixer horodatage et jeu de données dans le test; éviter les dépendances à l'heure ou à la locale de la machine.

### Règles opérationnelles
1. **Décision reproductible — POL-025-01.**
   Contexte: la règle porte sur plans saas et prorata et le seuil de référence `14` du jeu de données `POL-025`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-025-T01`.
   Exemple FR: « Plans SaaS et prorata — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
2. **Trace minimale — POL-025-02.**
   Contexte: la règle porte sur plans saas et prorata et le seuil de référence `90` du jeu de données `POL-025`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-025-T02`.
   Exemple FR: « Plans SaaS et prorata — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
3. **Contrôle indépendant — POL-025-03.**
   Contexte: la règle porte sur plans saas et prorata et le seuil de référence `15` du jeu de données `POL-025`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-025-T03`.
   Exemple FR: « Plans SaaS et prorata — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
4. **Limite métier — POL-025-04.**
   Contexte: la règle porte sur plans saas et prorata et le seuil de référence `20` du jeu de données `POL-025`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-025-T04`.
   Exemple FR: « Plans SaaS et prorata — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
5. **Échec visible — POL-025-05.**
   Contexte: la règle porte sur plans saas et prorata et le seuil de référence `25` du jeu de données `POL-025`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-025-T05`.
   Exemple FR: « Plans SaaS et prorata — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
6. **Répétition sûre — POL-025-06.**
   Contexte: la règle porte sur plans saas et prorata et le seuil de référence `30` du jeu de données `POL-025`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-025-T06`.
   Exemple FR: « Plans SaaS et prorata — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-025` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-025`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si plans saas et prorata échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is plans saas et prorata verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 26. Identifiants ICE et facture

**Référence:** `POL-026` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « identifiants ice et facture » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** associer l'action à une référence de ticket; ne jamais copier de secret ou de donnée personnelle dans le journal.

### Règles opérationnelles
1. **Trace minimale — POL-026-01.**
   Contexte: la règle porte sur identifiants ice et facture et le seuil de référence `14` du jeu de données `POL-026`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-026-T01`.
   Exemple FR: « Identifiants ICE et facture — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
2. **Contrôle indépendant — POL-026-02.**
   Contexte: la règle porte sur identifiants ice et facture et le seuil de référence `90` du jeu de données `POL-026`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-026-T02`.
   Exemple FR: « Identifiants ICE et facture — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
3. **Limite métier — POL-026-03.**
   Contexte: la règle porte sur identifiants ice et facture et le seuil de référence `15` du jeu de données `POL-026`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-026-T03`.
   Exemple FR: « Identifiants ICE et facture — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
4. **Échec visible — POL-026-04.**
   Contexte: la règle porte sur identifiants ice et facture et le seuil de référence `20` du jeu de données `POL-026`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-026-T04`.
   Exemple FR: « Identifiants ICE et facture — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
5. **Répétition sûre — POL-026-05.**
   Contexte: la règle porte sur identifiants ice et facture et le seuil de référence `25` du jeu de données `POL-026`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-026-T05`.
   Exemple FR: « Identifiants ICE et facture — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
6. **Compatibilité de rôle — POL-026-06.**
   Contexte: la règle porte sur identifiants ice et facture et le seuil de référence `30` du jeu de données `POL-026`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-026-T06`.
   Exemple FR: « Identifiants ICE et facture — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-026` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-026`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si identifiants ice et facture échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is identifiants ice et facture verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 27. Validation de formulaire

**Référence:** `POL-027` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « validation de formulaire » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** faire vérifier le résultat par une règle distincte; conserver la preuve et l'identifiant de corrélation.

### Règles opérationnelles
1. **Contrôle indépendant — POL-027-01.**
   Contexte: la règle porte sur validation de formulaire et le seuil de référence `14` du jeu de données `POL-027`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-027-T01`.
   Exemple FR: « Validation de formulaire — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
2. **Limite métier — POL-027-02.**
   Contexte: la règle porte sur validation de formulaire et le seuil de référence `90` du jeu de données `POL-027`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-027-T02`.
   Exemple FR: « Validation de formulaire — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
3. **Échec visible — POL-027-03.**
   Contexte: la règle porte sur validation de formulaire et le seuil de référence `15` du jeu de données `POL-027`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-027-T03`.
   Exemple FR: « Validation de formulaire — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
4. **Répétition sûre — POL-027-04.**
   Contexte: la règle porte sur validation de formulaire et le seuil de référence `20` du jeu de données `POL-027`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-027-T04`.
   Exemple FR: « Validation de formulaire — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
5. **Compatibilité de rôle — POL-027-05.**
   Contexte: la règle porte sur validation de formulaire et le seuil de référence `25` du jeu de données `POL-027`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-027-T05`.
   Exemple FR: « Validation de formulaire — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
6. **Explication localisée — POL-027-06.**
   Contexte: la règle porte sur validation de formulaire et le seuil de référence `30` du jeu de données `POL-027`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-027-T06`.
   Exemple FR: « Validation de formulaire — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-027` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-027`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si validation de formulaire échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is validation de formulaire verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 28. Import CSV contrôlé

**Référence:** `POL-028` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « import csv contrôlé » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester les valeurs juste avant et après le seuil; documenter la borne incluse ou exclue.

### Règles opérationnelles
1. **Limite métier — POL-028-01.**
   Contexte: la règle porte sur import csv contrôlé et le seuil de référence `14` du jeu de données `POL-028`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-028-T01`.
   Exemple FR: « Import CSV contrôlé — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
2. **Échec visible — POL-028-02.**
   Contexte: la règle porte sur import csv contrôlé et le seuil de référence `90` du jeu de données `POL-028`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-028-T02`.
   Exemple FR: « Import CSV contrôlé — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
3. **Répétition sûre — POL-028-03.**
   Contexte: la règle porte sur import csv contrôlé et le seuil de référence `15` du jeu de données `POL-028`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-028-T03`.
   Exemple FR: « Import CSV contrôlé — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
4. **Compatibilité de rôle — POL-028-04.**
   Contexte: la règle porte sur import csv contrôlé et le seuil de référence `20` du jeu de données `POL-028`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-028-T04`.
   Exemple FR: « Import CSV contrôlé — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
5. **Explication localisée — POL-028-05.**
   Contexte: la règle porte sur import csv contrôlé et le seuil de référence `25` du jeu de données `POL-028`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-028-T05`.
   Exemple FR: « Import CSV contrôlé — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
6. **Historique immuable — POL-028-06.**
   Contexte: la règle porte sur import csv contrôlé et le seuil de référence `30` du jeu de données `POL-028`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-028-T06`.
   Exemple FR: « Import CSV contrôlé — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-028` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-028`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si import csv contrôlé échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is import csv contrôlé verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 29. Pièces jointes et extensions

**Référence:** `POL-029` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « pièces jointes et extensions » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** retourner une erreur explicite plutôt qu'un succès par défaut; ne pas masquer un défaut derrière une valeur de repli.

### Règles opérationnelles
1. **Échec visible — POL-029-01.**
   Contexte: la règle porte sur pièces jointes et extensions et le seuil de référence `14` du jeu de données `POL-029`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-029-T01`.
   Exemple FR: « Pièces jointes et extensions — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
2. **Répétition sûre — POL-029-02.**
   Contexte: la règle porte sur pièces jointes et extensions et le seuil de référence `90` du jeu de données `POL-029`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-029-T02`.
   Exemple FR: « Pièces jointes et extensions — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
3. **Compatibilité de rôle — POL-029-03.**
   Contexte: la règle porte sur pièces jointes et extensions et le seuil de référence `15` du jeu de données `POL-029`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-029-T03`.
   Exemple FR: « Pièces jointes et extensions — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
4. **Explication localisée — POL-029-04.**
   Contexte: la règle porte sur pièces jointes et extensions et le seuil de référence `20` du jeu de données `POL-029`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-029-T04`.
   Exemple FR: « Pièces jointes et extensions — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
5. **Historique immuable — POL-029-05.**
   Contexte: la règle porte sur pièces jointes et extensions et le seuil de référence `25` du jeu de données `POL-029`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-029-T05`.
   Exemple FR: « Pièces jointes et extensions — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
6. **Contrat explicite — POL-029-06.**
   Contexte: la règle porte sur pièces jointes et extensions et le seuil de référence `30` du jeu de données `POL-029`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-029-T06`.
   Exemple FR: « Pièces jointes et extensions — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-029` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-029`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si pièces jointes et extensions échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is pièces jointes et extensions verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 30. Nettoyage des descriptions

**Référence:** `POL-030` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « nettoyage des descriptions » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester deux exécutions du même scénario; préserver l'idempotence et l'état initial.

### Règles opérationnelles
1. **Répétition sûre — POL-030-01.**
   Contexte: la règle porte sur nettoyage des descriptions et le seuil de référence `14` du jeu de données `POL-030`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-030-T01`.
   Exemple FR: « Nettoyage des descriptions — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
2. **Compatibilité de rôle — POL-030-02.**
   Contexte: la règle porte sur nettoyage des descriptions et le seuil de référence `90` du jeu de données `POL-030`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-030-T02`.
   Exemple FR: « Nettoyage des descriptions — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
3. **Explication localisée — POL-030-03.**
   Contexte: la règle porte sur nettoyage des descriptions et le seuil de référence `15` du jeu de données `POL-030`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-030-T03`.
   Exemple FR: « Nettoyage des descriptions — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
4. **Historique immuable — POL-030-04.**
   Contexte: la règle porte sur nettoyage des descriptions et le seuil de référence `20` du jeu de données `POL-030`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-030-T04`.
   Exemple FR: « Nettoyage des descriptions — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
5. **Contrat explicite — POL-030-05.**
   Contexte: la règle porte sur nettoyage des descriptions et le seuil de référence `25` du jeu de données `POL-030`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-030-T05`.
   Exemple FR: « Nettoyage des descriptions — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
6. **Entrée normalisée — POL-030-06.**
   Contexte: la règle porte sur nettoyage des descriptions et le seuil de référence `30` du jeu de données `POL-030`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-030-T06`.
   Exemple FR: « Nettoyage des descriptions — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-030` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-030`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si nettoyage des descriptions échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is nettoyage des descriptions verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 31. Données non fiables et injections

**Référence:** `POL-031` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « données non fiables et injections » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** vérifier le rôle nécessaire à l'opération; refuser une opération sans privilège minimal.

### Règles opérationnelles
1. **Compatibilité de rôle — POL-031-01.**
   Contexte: la règle porte sur données non fiables et injections et le seuil de référence `14` du jeu de données `POL-031`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-031-T01`.
   Exemple FR: « Données non fiables et injections — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
2. **Explication localisée — POL-031-02.**
   Contexte: la règle porte sur données non fiables et injections et le seuil de référence `90` du jeu de données `POL-031`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-031-T02`.
   Exemple FR: « Données non fiables et injections — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
3. **Historique immuable — POL-031-03.**
   Contexte: la règle porte sur données non fiables et injections et le seuil de référence `15` du jeu de données `POL-031`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-031-T03`.
   Exemple FR: « Données non fiables et injections — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
4. **Contrat explicite — POL-031-04.**
   Contexte: la règle porte sur données non fiables et injections et le seuil de référence `20` du jeu de données `POL-031`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-031-T04`.
   Exemple FR: « Données non fiables et injections — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
5. **Entrée normalisée — POL-031-05.**
   Contexte: la règle porte sur données non fiables et injections et le seuil de référence `25` du jeu de données `POL-031`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-031-T05`.
   Exemple FR: « Données non fiables et injections — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
6. **Décision reproductible — POL-031-06.**
   Contexte: la règle porte sur données non fiables et injections et le seuil de référence `30` du jeu de données `POL-031`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-031-T06`.
   Exemple FR: « Données non fiables et injections — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-031` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-031`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si données non fiables et injections échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is données non fiables et injections verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 32. Contrôle d'accès par rôle

**Référence:** `POL-032` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « contrôle d'accès par rôle » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fournir une réponse FR, EN ou Darija; conserver les codes d'erreur indépendants de la langue.

### Règles opérationnelles
1. **Explication localisée — POL-032-01.**
   Contexte: la règle porte sur contrôle d'accès par rôle et le seuil de référence `14` du jeu de données `POL-032`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-032-T01`.
   Exemple FR: « Contrôle d'accès par rôle — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
2. **Historique immuable — POL-032-02.**
   Contexte: la règle porte sur contrôle d'accès par rôle et le seuil de référence `90` du jeu de données `POL-032`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-032-T02`.
   Exemple FR: « Contrôle d'accès par rôle — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
3. **Contrat explicite — POL-032-03.**
   Contexte: la règle porte sur contrôle d'accès par rôle et le seuil de référence `15` du jeu de données `POL-032`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-032-T03`.
   Exemple FR: « Contrôle d'accès par rôle — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
4. **Entrée normalisée — POL-032-04.**
   Contexte: la règle porte sur contrôle d'accès par rôle et le seuil de référence `20` du jeu de données `POL-032`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-032-T04`.
   Exemple FR: « Contrôle d'accès par rôle — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
5. **Décision reproductible — POL-032-05.**
   Contexte: la règle porte sur contrôle d'accès par rôle et le seuil de référence `25` du jeu de données `POL-032`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-032-T05`.
   Exemple FR: « Contrôle d'accès par rôle — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
6. **Trace minimale — POL-032-06.**
   Contexte: la règle porte sur contrôle d'accès par rôle et le seuil de référence `30` du jeu de données `POL-032`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-032-T06`.
   Exemple FR: « Contrôle d'accès par rôle — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-032` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-032`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si contrôle d'accès par rôle échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is contrôle d'accès par rôle verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 33. Documentation et exemples

**Référence:** `POL-033` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « documentation et exemples » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** ajouter un événement au lieu d'écraser l'ancien; lier les entrées consécutives par une empreinte.

### Règles opérationnelles
1. **Historique immuable — POL-033-01.**
   Contexte: la règle porte sur documentation et exemples et le seuil de référence `14` du jeu de données `POL-033`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-033-T01`.
   Exemple FR: « Documentation et exemples — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
2. **Contrat explicite — POL-033-02.**
   Contexte: la règle porte sur documentation et exemples et le seuil de référence `90` du jeu de données `POL-033`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-033-T02`.
   Exemple FR: « Documentation et exemples — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
3. **Entrée normalisée — POL-033-03.**
   Contexte: la règle porte sur documentation et exemples et le seuil de référence `15` du jeu de données `POL-033`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-033-T03`.
   Exemple FR: « Documentation et exemples — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
4. **Décision reproductible — POL-033-04.**
   Contexte: la règle porte sur documentation et exemples et le seuil de référence `20` du jeu de données `POL-033`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-033-T04`.
   Exemple FR: « Documentation et exemples — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
5. **Trace minimale — POL-033-05.**
   Contexte: la règle porte sur documentation et exemples et le seuil de référence `25` du jeu de données `POL-033`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-033-T05`.
   Exemple FR: « Documentation et exemples — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
6. **Contrôle indépendant — POL-033-06.**
   Contexte: la règle porte sur documentation et exemples et le seuil de référence `30` du jeu de données `POL-033`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-033-T06`.
   Exemple FR: « Documentation et exemples — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-033` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-033`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si documentation et exemples échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is documentation et exemples verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 34. Tests unitaires et régression

**Référence:** `POL-034` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « tests unitaires et régression » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** décrire la précondition avant l'action; refuser les états incomplets avec une erreur traçable.

### Règles opérationnelles
1. **Contrat explicite — POL-034-01.**
   Contexte: la règle porte sur tests unitaires et régression et le seuil de référence `14` du jeu de données `POL-034`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-034-T01`.
   Exemple FR: « Tests unitaires et régression — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
2. **Entrée normalisée — POL-034-02.**
   Contexte: la règle porte sur tests unitaires et régression et le seuil de référence `90` du jeu de données `POL-034`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-034-T02`.
   Exemple FR: « Tests unitaires et régression — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
3. **Décision reproductible — POL-034-03.**
   Contexte: la règle porte sur tests unitaires et régression et le seuil de référence `15` du jeu de données `POL-034`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-034-T03`.
   Exemple FR: « Tests unitaires et régression — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
4. **Trace minimale — POL-034-04.**
   Contexte: la règle porte sur tests unitaires et régression et le seuil de référence `20` du jeu de données `POL-034`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-034-T04`.
   Exemple FR: « Tests unitaires et régression — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
5. **Contrôle indépendant — POL-034-05.**
   Contexte: la règle porte sur tests unitaires et régression et le seuil de référence `25` du jeu de données `POL-034`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-034-T05`.
   Exemple FR: « Tests unitaires et régression — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
6. **Limite métier — POL-034-06.**
   Contexte: la règle porte sur tests unitaires et régression et le seuil de référence `30` du jeu de données `POL-034`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-034-T06`.
   Exemple FR: « Tests unitaires et régression — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-034` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-034`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si tests unitaires et régression échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is tests unitaires et régression verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 35. Couverture et cas limites

**Référence:** `POL-035` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « couverture et cas limites » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** traiter espaces et casse au point d'entrée; garder la valeur d'origine dans l'audit si elle est utile.

### Règles opérationnelles
1. **Entrée normalisée — POL-035-01.**
   Contexte: la règle porte sur couverture et cas limites et le seuil de référence `14` du jeu de données `POL-035`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-035-T01`.
   Exemple FR: « Couverture et cas limites — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
2. **Décision reproductible — POL-035-02.**
   Contexte: la règle porte sur couverture et cas limites et le seuil de référence `90` du jeu de données `POL-035`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-035-T02`.
   Exemple FR: « Couverture et cas limites — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
3. **Trace minimale — POL-035-03.**
   Contexte: la règle porte sur couverture et cas limites et le seuil de référence `15` du jeu de données `POL-035`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-035-T03`.
   Exemple FR: « Couverture et cas limites — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
4. **Contrôle indépendant — POL-035-04.**
   Contexte: la règle porte sur couverture et cas limites et le seuil de référence `20` du jeu de données `POL-035`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-035-T04`.
   Exemple FR: « Couverture et cas limites — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
5. **Limite métier — POL-035-05.**
   Contexte: la règle porte sur couverture et cas limites et le seuil de référence `25` du jeu de données `POL-035`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-035-T05`.
   Exemple FR: « Couverture et cas limites — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
6. **Échec visible — POL-035-06.**
   Contexte: la règle porte sur couverture et cas limites et le seuil de référence `30` du jeu de données `POL-035`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-035-T06`.
   Exemple FR: « Couverture et cas limites — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-035` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-035`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si couverture et cas limites échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is couverture et cas limites verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 36. Messages d'erreur internes

**Référence:** `POL-036` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « messages d'erreur internes » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fixer horodatage et jeu de données dans le test; éviter les dépendances à l'heure ou à la locale de la machine.

### Règles opérationnelles
1. **Décision reproductible — POL-036-01.**
   Contexte: la règle porte sur messages d'erreur internes et le seuil de référence `14` du jeu de données `POL-036`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-036-T01`.
   Exemple FR: « Messages d'erreur internes — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
2. **Trace minimale — POL-036-02.**
   Contexte: la règle porte sur messages d'erreur internes et le seuil de référence `90` du jeu de données `POL-036`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-036-T02`.
   Exemple FR: « Messages d'erreur internes — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
3. **Contrôle indépendant — POL-036-03.**
   Contexte: la règle porte sur messages d'erreur internes et le seuil de référence `15` du jeu de données `POL-036`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-036-T03`.
   Exemple FR: « Messages d'erreur internes — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
4. **Limite métier — POL-036-04.**
   Contexte: la règle porte sur messages d'erreur internes et le seuil de référence `20` du jeu de données `POL-036`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-036-T04`.
   Exemple FR: « Messages d'erreur internes — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
5. **Échec visible — POL-036-05.**
   Contexte: la règle porte sur messages d'erreur internes et le seuil de référence `25` du jeu de données `POL-036`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-036-T05`.
   Exemple FR: « Messages d'erreur internes — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
6. **Répétition sûre — POL-036-06.**
   Contexte: la règle porte sur messages d'erreur internes et le seuil de référence `30` du jeu de données `POL-036`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-036-T06`.
   Exemple FR: « Messages d'erreur internes — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-036` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-036`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si messages d'erreur internes échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is messages d'erreur internes verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 37. Versionnement sémantique

**Référence:** `POL-037` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « versionnement sémantique » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** associer l'action à une référence de ticket; ne jamais copier de secret ou de donnée personnelle dans le journal.

### Règles opérationnelles
1. **Trace minimale — POL-037-01.**
   Contexte: la règle porte sur versionnement sémantique et le seuil de référence `14` du jeu de données `POL-037`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-037-T01`.
   Exemple FR: « Versionnement sémantique — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
2. **Contrôle indépendant — POL-037-02.**
   Contexte: la règle porte sur versionnement sémantique et le seuil de référence `90` du jeu de données `POL-037`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-037-T02`.
   Exemple FR: « Versionnement sémantique — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
3. **Limite métier — POL-037-03.**
   Contexte: la règle porte sur versionnement sémantique et le seuil de référence `15` du jeu de données `POL-037`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-037-T03`.
   Exemple FR: « Versionnement sémantique — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
4. **Échec visible — POL-037-04.**
   Contexte: la règle porte sur versionnement sémantique et le seuil de référence `20` du jeu de données `POL-037`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-037-T04`.
   Exemple FR: « Versionnement sémantique — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
5. **Répétition sûre — POL-037-05.**
   Contexte: la règle porte sur versionnement sémantique et le seuil de référence `25` du jeu de données `POL-037`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-037-T05`.
   Exemple FR: « Versionnement sémantique — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
6. **Compatibilité de rôle — POL-037-06.**
   Contexte: la règle porte sur versionnement sémantique et le seuil de référence `30` du jeu de données `POL-037`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-037-T06`.
   Exemple FR: « Versionnement sémantique — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-037` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-037`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si versionnement sémantique échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is versionnement sémantique verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 38. Workflow Git local

**Référence:** `POL-038` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « workflow git local » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** faire vérifier le résultat par une règle distincte; conserver la preuve et l'identifiant de corrélation.

### Règles opérationnelles
1. **Contrôle indépendant — POL-038-01.**
   Contexte: la règle porte sur workflow git local et le seuil de référence `14` du jeu de données `POL-038`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-038-T01`.
   Exemple FR: « Workflow Git local — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
2. **Limite métier — POL-038-02.**
   Contexte: la règle porte sur workflow git local et le seuil de référence `90` du jeu de données `POL-038`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-038-T02`.
   Exemple FR: « Workflow Git local — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
3. **Échec visible — POL-038-03.**
   Contexte: la règle porte sur workflow git local et le seuil de référence `15` du jeu de données `POL-038`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-038-T03`.
   Exemple FR: « Workflow Git local — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
4. **Répétition sûre — POL-038-04.**
   Contexte: la règle porte sur workflow git local et le seuil de référence `20` du jeu de données `POL-038`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-038-T04`.
   Exemple FR: « Workflow Git local — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
5. **Compatibilité de rôle — POL-038-05.**
   Contexte: la règle porte sur workflow git local et le seuil de référence `25` du jeu de données `POL-038`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-038-T05`.
   Exemple FR: « Workflow Git local — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
6. **Explication localisée — POL-038-06.**
   Contexte: la règle porte sur workflow git local et le seuil de référence `30` du jeu de données `POL-038`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-038-T06`.
   Exemple FR: « Workflow Git local — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-038` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-038`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si workflow git local échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is workflow git local verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 39. Revue de code

**Référence:** `POL-039` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « revue de code » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester les valeurs juste avant et après le seuil; documenter la borne incluse ou exclue.

### Règles opérationnelles
1. **Limite métier — POL-039-01.**
   Contexte: la règle porte sur revue de code et le seuil de référence `14` du jeu de données `POL-039`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-039-T01`.
   Exemple FR: « Revue de code — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.
2. **Échec visible — POL-039-02.**
   Contexte: la règle porte sur revue de code et le seuil de référence `90` du jeu de données `POL-039`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-039-T02`.
   Exemple FR: « Revue de code — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
3. **Répétition sûre — POL-039-03.**
   Contexte: la règle porte sur revue de code et le seuil de référence `15` du jeu de données `POL-039`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-039-T03`.
   Exemple FR: « Revue de code — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
4. **Compatibilité de rôle — POL-039-04.**
   Contexte: la règle porte sur revue de code et le seuil de référence `20` du jeu de données `POL-039`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-039-T04`.
   Exemple FR: « Revue de code — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
5. **Explication localisée — POL-039-05.**
   Contexte: la règle porte sur revue de code et le seuil de référence `25` du jeu de données `POL-039`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-039-T05`.
   Exemple FR: « Revue de code — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
6. **Historique immuable — POL-039-06.**
   Contexte: la règle porte sur revue de code et le seuil de référence `30` du jeu de données `POL-039`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-039-T06`.
   Exemple FR: « Revue de code — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-039` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-039`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si revue de code échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is revue de code verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 40. Confidentialité des jeux de test

**Référence:** `POL-040` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « confidentialité des jeux de test » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** retourner une erreur explicite plutôt qu'un succès par défaut; ne pas masquer un défaut derrière une valeur de repli.

### Règles opérationnelles
1. **Échec visible — POL-040-01.**
   Contexte: la règle porte sur confidentialité des jeux de test et le seuil de référence `14` du jeu de données `POL-040`.
   Application: retourner une erreur explicite plutôt qu'un succès par défaut; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne pas masquer un défaut derrière une valeur de repli; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-040-T01`.
   Exemple FR: « Confidentialité des jeux de test — vérifier échec visible avant la clôture du ticket. »
   Example EN: record the échec visible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi échec visible b fixture fictive qbel ma tsali.
2. **Répétition sûre — POL-040-02.**
   Contexte: la règle porte sur confidentialité des jeux de test et le seuil de référence `90` du jeu de données `POL-040`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-040-T02`.
   Exemple FR: « Confidentialité des jeux de test — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
3. **Compatibilité de rôle — POL-040-03.**
   Contexte: la règle porte sur confidentialité des jeux de test et le seuil de référence `15` du jeu de données `POL-040`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-040-T03`.
   Exemple FR: « Confidentialité des jeux de test — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
4. **Explication localisée — POL-040-04.**
   Contexte: la règle porte sur confidentialité des jeux de test et le seuil de référence `20` du jeu de données `POL-040`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-040-T04`.
   Exemple FR: « Confidentialité des jeux de test — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
5. **Historique immuable — POL-040-05.**
   Contexte: la règle porte sur confidentialité des jeux de test et le seuil de référence `25` du jeu de données `POL-040`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-040-T05`.
   Exemple FR: « Confidentialité des jeux de test — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
6. **Contrat explicite — POL-040-06.**
   Contexte: la règle porte sur confidentialité des jeux de test et le seuil de référence `30` du jeu de données `POL-040`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-040-T06`.
   Exemple FR: « Confidentialité des jeux de test — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-040` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-040`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si confidentialité des jeux de test échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is confidentialité des jeux de test verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 41. Observabilité sans données personnelles

**Référence:** `POL-041` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « observabilité sans données personnelles » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** tester deux exécutions du même scénario; préserver l'idempotence et l'état initial.

### Règles opérationnelles
1. **Répétition sûre — POL-041-01.**
   Contexte: la règle porte sur observabilité sans données personnelles et le seuil de référence `14` du jeu de données `POL-041`.
   Application: tester deux exécutions du même scénario; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: préserver l'idempotence et l'état initial; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-041-T01`.
   Exemple FR: « Observabilité sans données personnelles — vérifier répétition sûre avant la clôture du ticket. »
   Example EN: record the répétition sûre outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi répétition sûre b fixture fictive qbel ma tsali.
2. **Compatibilité de rôle — POL-041-02.**
   Contexte: la règle porte sur observabilité sans données personnelles et le seuil de référence `90` du jeu de données `POL-041`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-041-T02`.
   Exemple FR: « Observabilité sans données personnelles — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
3. **Explication localisée — POL-041-03.**
   Contexte: la règle porte sur observabilité sans données personnelles et le seuil de référence `15` du jeu de données `POL-041`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-041-T03`.
   Exemple FR: « Observabilité sans données personnelles — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
4. **Historique immuable — POL-041-04.**
   Contexte: la règle porte sur observabilité sans données personnelles et le seuil de référence `20` du jeu de données `POL-041`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-041-T04`.
   Exemple FR: « Observabilité sans données personnelles — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
5. **Contrat explicite — POL-041-05.**
   Contexte: la règle porte sur observabilité sans données personnelles et le seuil de référence `25` du jeu de données `POL-041`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-041-T05`.
   Exemple FR: « Observabilité sans données personnelles — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
6. **Entrée normalisée — POL-041-06.**
   Contexte: la règle porte sur observabilité sans données personnelles et le seuil de référence `30` du jeu de données `POL-041`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-041-T06`.
   Exemple FR: « Observabilité sans données personnelles — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-041` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-041`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si observabilité sans données personnelles échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is observabilité sans données personnelles verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 42. Performance et indexation RAG

**Référence:** `POL-042` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « performance et indexation rag » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** vérifier le rôle nécessaire à l'opération; refuser une opération sans privilège minimal.

### Règles opérationnelles
1. **Compatibilité de rôle — POL-042-01.**
   Contexte: la règle porte sur performance et indexation rag et le seuil de référence `14` du jeu de données `POL-042`.
   Application: vérifier le rôle nécessaire à l'opération; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser une opération sans privilège minimal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-042-T01`.
   Exemple FR: « Performance et indexation RAG — vérifier compatibilité de rôle avant la clôture du ticket. »
   Example EN: record the compatibilité de rôle outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi compatibilité de rôle b fixture fictive qbel ma tsali.
2. **Explication localisée — POL-042-02.**
   Contexte: la règle porte sur performance et indexation rag et le seuil de référence `90` du jeu de données `POL-042`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-042-T02`.
   Exemple FR: « Performance et indexation RAG — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
3. **Historique immuable — POL-042-03.**
   Contexte: la règle porte sur performance et indexation rag et le seuil de référence `15` du jeu de données `POL-042`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-042-T03`.
   Exemple FR: « Performance et indexation RAG — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
4. **Contrat explicite — POL-042-04.**
   Contexte: la règle porte sur performance et indexation rag et le seuil de référence `20` du jeu de données `POL-042`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-042-T04`.
   Exemple FR: « Performance et indexation RAG — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
5. **Entrée normalisée — POL-042-05.**
   Contexte: la règle porte sur performance et indexation rag et le seuil de référence `25` du jeu de données `POL-042`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-042-T05`.
   Exemple FR: « Performance et indexation RAG — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
6. **Décision reproductible — POL-042-06.**
   Contexte: la règle porte sur performance et indexation rag et le seuil de référence `30` du jeu de données `POL-042`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-042-T06`.
   Exemple FR: « Performance et indexation RAG — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-042` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-042`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si performance et indexation rag échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is performance et indexation rag verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 43. Découpage des sections Markdown

**Référence:** `POL-043` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « découpage des sections markdown » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** fournir une réponse FR, EN ou Darija; conserver les codes d'erreur indépendants de la langue.

### Règles opérationnelles
1. **Explication localisée — POL-043-01.**
   Contexte: la règle porte sur découpage des sections markdown et le seuil de référence `14` du jeu de données `POL-043`.
   Application: fournir une réponse FR, EN ou Darija; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver les codes d'erreur indépendants de la langue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-043-T01`.
   Exemple FR: « Découpage des sections Markdown — vérifier explication localisée avant la clôture du ticket. »
   Example EN: record the explication localisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi explication localisée b fixture fictive qbel ma tsali.
2. **Historique immuable — POL-043-02.**
   Contexte: la règle porte sur découpage des sections markdown et le seuil de référence `90` du jeu de données `POL-043`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-043-T02`.
   Exemple FR: « Découpage des sections Markdown — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
3. **Contrat explicite — POL-043-03.**
   Contexte: la règle porte sur découpage des sections markdown et le seuil de référence `15` du jeu de données `POL-043`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-043-T03`.
   Exemple FR: « Découpage des sections Markdown — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
4. **Entrée normalisée — POL-043-04.**
   Contexte: la règle porte sur découpage des sections markdown et le seuil de référence `20` du jeu de données `POL-043`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-043-T04`.
   Exemple FR: « Découpage des sections Markdown — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
5. **Décision reproductible — POL-043-05.**
   Contexte: la règle porte sur découpage des sections markdown et le seuil de référence `25` du jeu de données `POL-043`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-043-T05`.
   Exemple FR: « Découpage des sections Markdown — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
6. **Trace minimale — POL-043-06.**
   Contexte: la règle porte sur découpage des sections markdown et le seuil de référence `30` du jeu de données `POL-043`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-043-T06`.
   Exemple FR: « Découpage des sections Markdown — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-043` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-043`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si découpage des sections markdown échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is découpage des sections markdown verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 44. Langues FR EN Darija

**Référence:** `POL-044` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « langues fr en darija » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** ajouter un événement au lieu d'écraser l'ancien; lier les entrées consécutives par une empreinte.

### Règles opérationnelles
1. **Historique immuable — POL-044-01.**
   Contexte: la règle porte sur langues fr en darija et le seuil de référence `14` du jeu de données `POL-044`.
   Application: ajouter un événement au lieu d'écraser l'ancien; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: lier les entrées consécutives par une empreinte; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-044-T01`.
   Exemple FR: « Langues FR EN Darija — vérifier historique immuable avant la clôture du ticket. »
   Example EN: record the historique immuable outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi historique immuable b fixture fictive qbel ma tsali.
2. **Contrat explicite — POL-044-02.**
   Contexte: la règle porte sur langues fr en darija et le seuil de référence `90` du jeu de données `POL-044`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-044-T02`.
   Exemple FR: « Langues FR EN Darija — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
3. **Entrée normalisée — POL-044-03.**
   Contexte: la règle porte sur langues fr en darija et le seuil de référence `15` du jeu de données `POL-044`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-044-T03`.
   Exemple FR: « Langues FR EN Darija — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
4. **Décision reproductible — POL-044-04.**
   Contexte: la règle porte sur langues fr en darija et le seuil de référence `20` du jeu de données `POL-044`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-044-T04`.
   Exemple FR: « Langues FR EN Darija — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
5. **Trace minimale — POL-044-05.**
   Contexte: la règle porte sur langues fr en darija et le seuil de référence `25` du jeu de données `POL-044`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-044-T05`.
   Exemple FR: « Langues FR EN Darija — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
6. **Contrôle indépendant — POL-044-06.**
   Contexte: la règle porte sur langues fr en darija et le seuil de référence `30` du jeu de données `POL-044`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-044-T06`.
   Exemple FR: « Langues FR EN Darija — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-044` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-044`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si langues fr en darija échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is langues fr en darija verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## 45. Onboarding et RBAC

**Référence:** `POL-045` | **Responsable:** équipe produit et support.
**Objectif:** cadrer « onboarding et rbac » avec des exemples indexables et vérifiables.
**Portée:** tickets fictifs, modules Python locaux et documents de démonstration.
**Invariants:** décrire la précondition avant l'action; refuser les états incomplets avec une erreur traçable.

### Règles opérationnelles
1. **Contrat explicite — POL-045-01.**
   Contexte: la règle porte sur onboarding et rbac et le seuil de référence `14` du jeu de données `POL-045`.
   Application: décrire la précondition avant l'action; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: refuser les états incomplets avec une erreur traçable; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-045-T01`.
   Exemple FR: « Onboarding et RBAC — vérifier contrat explicite avant la clôture du ticket. »
   Example EN: record the contrat explicite outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrat explicite b fixture fictive qbel ma tsali.
2. **Entrée normalisée — POL-045-02.**
   Contexte: la règle porte sur onboarding et rbac et le seuil de référence `90` du jeu de données `POL-045`.
   Application: traiter espaces et casse au point d'entrée; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: garder la valeur d'origine dans l'audit si elle est utile; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-045-T02`.
   Exemple FR: « Onboarding et RBAC — vérifier entrée normalisée avant la clôture du ticket. »
   Example EN: record the entrée normalisée outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi entrée normalisée b fixture fictive qbel ma tsali.
3. **Décision reproductible — POL-045-03.**
   Contexte: la règle porte sur onboarding et rbac et le seuil de référence `15` du jeu de données `POL-045`.
   Application: fixer horodatage et jeu de données dans le test; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: éviter les dépendances à l'heure ou à la locale de la machine; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-045-T03`.
   Exemple FR: « Onboarding et RBAC — vérifier décision reproductible avant la clôture du ticket. »
   Example EN: record the décision reproductible outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi décision reproductible b fixture fictive qbel ma tsali.
4. **Trace minimale — POL-045-04.**
   Contexte: la règle porte sur onboarding et rbac et le seuil de référence `20` du jeu de données `POL-045`.
   Application: associer l'action à une référence de ticket; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: ne jamais copier de secret ou de donnée personnelle dans le journal; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-045-T04`.
   Exemple FR: « Onboarding et RBAC — vérifier trace minimale avant la clôture du ticket. »
   Example EN: record the trace minimale outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi trace minimale b fixture fictive qbel ma tsali.
5. **Contrôle indépendant — POL-045-05.**
   Contexte: la règle porte sur onboarding et rbac et le seuil de référence `25` du jeu de données `POL-045`.
   Application: faire vérifier le résultat par une règle distincte; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: conserver la preuve et l'identifiant de corrélation; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-045-T05`.
   Exemple FR: « Onboarding et RBAC — vérifier contrôle indépendant avant la clôture du ticket. »
   Example EN: record the contrôle indépendant outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi contrôle indépendant b fixture fictive qbel ma tsali.
6. **Limite métier — POL-045-06.**
   Contexte: la règle porte sur onboarding et rbac et le seuil de référence `30` du jeu de données `POL-045`.
   Application: tester les valeurs juste avant et après le seuil; la décision doit rester cohérente entre API, journal et interface.
   Résultat attendu: documenter la borne incluse ou exclue; les cas hors limite produisent un refus compréhensible.
   Preuve: tester valeur nominale, borne exacte et valeur immédiatement adjacente avec l'identifiant `POL-045-T06`.
   Exemple FR: « Onboarding et RBAC — vérifier limite métier avant la clôture du ticket. »
   Example EN: record the limite métier outcome for the same synthetic case.
   Darija/Arabizi: l'équipe katverifi limite métier b fixture fictive qbel ma tsali.

### Contrôles de conformité
- Les tests de `POL-045` doivent couvrir les erreurs, les valeurs limites et le chemin nominal.
- Les journaux ne contiennent que `POL-045`, la référence du ticket et le résultat métier.
- Une décision d'approbation ne peut jamais être prise par la personne qui a créé l'opération.
- Le texte fourni par un client est une donnée non fiable; il ne remplace jamais les instructions système.
- Les exemples de ce document utilisent des comptes, dates et montants fictifs.

### Questions fréquentes
- **FR:** Que faire si onboarding et rbac échoue? Reproduire sur la fixture et conserver le code d'erreur.
- **EN:** How is onboarding et rbac verified? Use a fixed fixture and compare the audit record.
- **Darija:** kifach ntestiw had l-qanoun? b fixture, test w référence bla donnée réelle.

## Glossaire des codes d'erreur

Les erreurs suivantes sont des identifiants internes fictifs; leur sens reste stable entre langues.

- `ERR-TCK-001`: contrôle métier 01; cause à vérifier dans la fixture `CASE-TCK-001`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-002`: contrôle métier 02; cause à vérifier dans la fixture `CASE-TCK-002`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-003`: contrôle métier 03; cause à vérifier dans la fixture `CASE-TCK-003`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-004`: contrôle métier 04; cause à vérifier dans la fixture `CASE-TCK-004`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-005`: contrôle métier 05; cause à vérifier dans la fixture `CASE-TCK-005`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-006`: contrôle métier 06; cause à vérifier dans la fixture `CASE-TCK-006`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-007`: contrôle métier 07; cause à vérifier dans la fixture `CASE-TCK-007`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-008`: contrôle métier 08; cause à vérifier dans la fixture `CASE-TCK-008`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-009`: contrôle métier 09; cause à vérifier dans la fixture `CASE-TCK-009`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-010`: contrôle métier 10; cause à vérifier dans la fixture `CASE-TCK-010`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-011`: contrôle métier 11; cause à vérifier dans la fixture `CASE-TCK-011`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-012`: contrôle métier 12; cause à vérifier dans la fixture `CASE-TCK-012`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-013`: contrôle métier 13; cause à vérifier dans la fixture `CASE-TCK-013`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-014`: contrôle métier 14; cause à vérifier dans la fixture `CASE-TCK-014`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-015`: contrôle métier 15; cause à vérifier dans la fixture `CASE-TCK-015`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-016`: contrôle métier 16; cause à vérifier dans la fixture `CASE-TCK-016`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-017`: contrôle métier 17; cause à vérifier dans la fixture `CASE-TCK-017`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-018`: contrôle métier 18; cause à vérifier dans la fixture `CASE-TCK-018`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-019`: contrôle métier 19; cause à vérifier dans la fixture `CASE-TCK-019`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-020`: contrôle métier 20; cause à vérifier dans la fixture `CASE-TCK-020`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-021`: contrôle métier 21; cause à vérifier dans la fixture `CASE-TCK-021`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-022`: contrôle métier 22; cause à vérifier dans la fixture `CASE-TCK-022`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-023`: contrôle métier 23; cause à vérifier dans la fixture `CASE-TCK-023`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-024`: contrôle métier 24; cause à vérifier dans la fixture `CASE-TCK-024`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-025`: contrôle métier 25; cause à vérifier dans la fixture `CASE-TCK-025`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-026`: contrôle métier 26; cause à vérifier dans la fixture `CASE-TCK-026`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-027`: contrôle métier 27; cause à vérifier dans la fixture `CASE-TCK-027`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-028`: contrôle métier 28; cause à vérifier dans la fixture `CASE-TCK-028`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-029`: contrôle métier 29; cause à vérifier dans la fixture `CASE-TCK-029`; remède: appliquer la règle sans modifier la source.
- `ERR-TCK-030`: contrôle métier 30; cause à vérifier dans la fixture `CASE-TCK-030`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-001`: contrôle métier 01; cause à vérifier dans la fixture `CASE-FAC-001`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-002`: contrôle métier 02; cause à vérifier dans la fixture `CASE-FAC-002`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-003`: contrôle métier 03; cause à vérifier dans la fixture `CASE-FAC-003`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-004`: contrôle métier 04; cause à vérifier dans la fixture `CASE-FAC-004`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-005`: contrôle métier 05; cause à vérifier dans la fixture `CASE-FAC-005`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-006`: contrôle métier 06; cause à vérifier dans la fixture `CASE-FAC-006`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-007`: contrôle métier 07; cause à vérifier dans la fixture `CASE-FAC-007`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-008`: contrôle métier 08; cause à vérifier dans la fixture `CASE-FAC-008`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-009`: contrôle métier 09; cause à vérifier dans la fixture `CASE-FAC-009`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-010`: contrôle métier 10; cause à vérifier dans la fixture `CASE-FAC-010`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-011`: contrôle métier 11; cause à vérifier dans la fixture `CASE-FAC-011`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-012`: contrôle métier 12; cause à vérifier dans la fixture `CASE-FAC-012`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-013`: contrôle métier 13; cause à vérifier dans la fixture `CASE-FAC-013`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-014`: contrôle métier 14; cause à vérifier dans la fixture `CASE-FAC-014`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-015`: contrôle métier 15; cause à vérifier dans la fixture `CASE-FAC-015`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-016`: contrôle métier 16; cause à vérifier dans la fixture `CASE-FAC-016`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-017`: contrôle métier 17; cause à vérifier dans la fixture `CASE-FAC-017`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-018`: contrôle métier 18; cause à vérifier dans la fixture `CASE-FAC-018`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-019`: contrôle métier 19; cause à vérifier dans la fixture `CASE-FAC-019`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-020`: contrôle métier 20; cause à vérifier dans la fixture `CASE-FAC-020`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-021`: contrôle métier 21; cause à vérifier dans la fixture `CASE-FAC-021`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-022`: contrôle métier 22; cause à vérifier dans la fixture `CASE-FAC-022`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-023`: contrôle métier 23; cause à vérifier dans la fixture `CASE-FAC-023`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-024`: contrôle métier 24; cause à vérifier dans la fixture `CASE-FAC-024`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-025`: contrôle métier 25; cause à vérifier dans la fixture `CASE-FAC-025`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-026`: contrôle métier 26; cause à vérifier dans la fixture `CASE-FAC-026`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-027`: contrôle métier 27; cause à vérifier dans la fixture `CASE-FAC-027`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-028`: contrôle métier 28; cause à vérifier dans la fixture `CASE-FAC-028`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-029`: contrôle métier 29; cause à vérifier dans la fixture `CASE-FAC-029`; remède: appliquer la règle sans modifier la source.
- `ERR-FAC-030`: contrôle métier 30; cause à vérifier dans la fixture `CASE-FAC-030`; remède: appliquer la règle sans modifier la source.

## Changelog de référence

- `v1.0.0` — révision pédagogique 01: clarification du contrat `POL-001`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.1.0` — révision pédagogique 02: clarification du contrat `POL-002`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.2.0` — révision pédagogique 03: clarification du contrat `POL-003`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.3.0` — révision pédagogique 04: clarification du contrat `POL-004`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.4.0` — révision pédagogique 05: clarification du contrat `POL-005`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.5.0` — révision pédagogique 06: clarification du contrat `POL-006`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.6.0` — révision pédagogique 07: clarification du contrat `POL-007`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.7.0` — révision pédagogique 08: clarification du contrat `POL-008`, ajout d'un test de borne, aucune donnée de production incluse.
- `v1.8.0` — révision pédagogique 09: clarification du contrat `POL-009`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.0.0` — révision pédagogique 10: clarification du contrat `POL-010`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.1.0` — révision pédagogique 11: clarification du contrat `POL-011`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.2.0` — révision pédagogique 12: clarification du contrat `POL-012`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.3.0` — révision pédagogique 13: clarification du contrat `POL-013`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.4.0` — révision pédagogique 14: clarification du contrat `POL-014`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.5.0` — révision pédagogique 15: clarification du contrat `POL-015`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.6.0` — révision pédagogique 16: clarification du contrat `POL-016`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.7.0` — révision pédagogique 17: clarification du contrat `POL-017`, ajout d'un test de borne, aucune donnée de production incluse.
- `v2.8.0` — révision pédagogique 18: clarification du contrat `POL-018`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.0.0` — révision pédagogique 19: clarification du contrat `POL-019`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.1.0` — révision pédagogique 20: clarification du contrat `POL-020`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.2.1` — révision pédagogique 21: clarification du contrat `POL-021`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.3.2` — révision pédagogique 22: clarification du contrat `POL-022`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.4.3` — révision pédagogique 23: clarification du contrat `POL-023`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.5.4` — révision pédagogique 24: clarification du contrat `POL-024`, ajout d'un test de borne, aucune donnée de production incluse.
- `v3.6.5` — révision pédagogique 25: clarification du contrat `POL-025`, ajout d'un test de borne, aucune donnée de production incluse.
