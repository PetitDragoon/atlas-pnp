---
aliases:
  - "Cas nº 16 · Aucune symétrie cyclique aux arités impaires de 9 à 23"
origine: "laboratoire"
releve: "2026-12-03"
source: "fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md"
---

# Cas nº 16 · Aucune symétrie cyclique aux arités impaires de 9 à 23

Statut — Fait fini démontré pour les arités 9 à 21 (deux programmes indépendants, preuves LRAT contrôlées) ; arité 23 démontrée par un seul programme avec certificat contrôlé. Test du 3 décembre 2026, après le cycle 82 (blocage C2, C-485).  
Relevé — 2026-12-03  
Mots-clés — problème à promesse, polymorphisme, symétrie cyclique, pliage, cas nº 16, SAT, certificat LRAT, condition 2-à-1 aléatoire, Banakh–Michno, majorité  
Concepts — decision, verification, transfert

## Questions et réponses

**Une fonction qui respecte les règles d'un problème à promesse peut-elle rester inchangée quand on fait tourner ses entrées en cercle, pour des tailles aussi grandes qu'on veut ?** Pour le cas nº 16, non sur toute la plage testée. Aux tailles impaires de 9 à 23, aucune fonction pliée et idempotente qui respecte les règles n'est invariante par rotation. Chaque absence est prouvée par un certificat vérifié. Aux tailles 3, 5 et 7, la seule est la majorité.

**Pourquoi cette question comptait-elle ?** Des symétries cycliques à des arités impaires arbitrairement grandes feraient tomber toute la méthode de Banakh et Michno (proposition 6 du cycle 82). Leur absence sur la plage testée écarte le contre-exemple le plus naturel, sans démontrer la borne d'influence C2.

**Ce résultat vaut-il pour toutes les tailles ?** Pas encore. Il vaut pour les tailles impaires qui ont un diviseur entre 9 et 23, par transmission aux multiples. Les preuves trouvées sont minuscules et presque périodiques, ce qui suggère un argument pour toute taille impaire au moins égale à 9. Cet argument reste à démontrer.

## En mots simples

On cherche des règles de vote qui respectent les contraintes d'un problème précis et qui ne changent pas quand on fait tourner les électeurs autour d'une table. Pour trois, cinq ou sept électeurs, seule la majorité convient. À partir de neuf, aucune règle ne convient jusqu'à vingt-trois électeurs, et chaque impossibilité est prouvée par un certificat qu'un programme indépendant vérifie. Deux équipes de calcul, qui ne se sont pas lues, arrivent au même résultat. Les preuves sont très courtes, ce qui laisse espérer un raisonnement valable pour toutes les tailles.

## Ce qui a débloqué

- **Familles** — logique, combinatoire
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Ramener l'existence d'une symétrie invariante par rotation à la satisfiabilité d'une formule dont les variables sont les orbites, puis certifier chaque insatisfiabilité par une preuve vérifiée.
- **Sphère d'accueil** — logique et preuve
- **Outil** — Une formule propositionnelle dont chaque clause vient d'une matrice explicite, résolue avec production d'une preuve contrôlée par deux vérificateurs. — ancrage : « Chaque absence est prouvée par un certificat vérifié. »
- **Hypothèse qui rend l’outil applicable** — Le pliage et la rotation réduisent les inconnues aux orbites, et chaque matrice donne une clause courte. — ancrage : « une variable par paire d'orbites, qui impose le pliage et la cyclicité par construction ; une clause par matrice à colonnes dans A. »
- **Forme d’obstacle levé** — Il fallait savoir si le contre-exemple naturel à la méthode existe aux tailles testées, alors qu'on n'avait qu'un verdict non certifié à deux tailles. — ancrage : « Le cycle 82 n'avait mesuré l'absence qu'aux arités 9 et 11, sans certificat. »
- **Ce que l’outil ne donne pas** — Une exclusion pour toutes les tailles impaires, ni la borne d'influence C2.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

Le cycle 82 n'avait mesuré l'absence qu'aux arités 9 et 11, sans certificat. Le test du 3 décembre 2026 a été conduit par deux programmes indépendants : X, d'après l'encodage du cycle 82, et Y, écrit depuis l'énoncé seul. Leur codage commun repose sur une variable par paire d'orbites, qui impose le pliage et la cyclicité par construction ; une clause par matrice à colonnes dans A.

| Arité | Verdict | Statut |
|---|---|---|
| 3, 5, 7 | la majorité, seule solution | deux programmes |
| 9 à 21 (impaires) | aucune | certifié par les deux programmes (LRAT, deux vérificateurs chacun) |
| 23 | aucune | certifié par le programme Y seul |

Les noyaux des preuves ont de 7 à 39 clauses d'au plus trois littéraux. Avec les colonnes 00111, 01011 et 01100 posées sur une partition (X, Y, Z) des coordonnées, les lignes valent 0, ¬1_X, ¬1_Y, ¬1_Z, ¬1_Z. Par le pliage, f ne vaut donc pas 1 à la fois sur 1_X, 1_Y et 1_Z (vérifié par la direction). Par la proposition 6 du cycle 82, l'absence s'étend à toute arité impaire qui a un diviseur entre 9 et 23. Restent ouvertes 25, 29, 31, 35, 37, 41…

## Ce que le carnet savait déjà

Fiche du cycle 82 ([[2 - Constatations du laboratoire/2026-12-02-influence-bornee-suffit-pour-le-cas-16|influence bornée]]) et sa proposition 6 (démonstration du cycle 82) ; dossier de sources C2 ([C2-influence-sources](../../../laboratoire/02_LITERATURE/C2-influence-sources.md)), qui proposait ce test d'après KKL ; relevé du lemme 3.6 sous loi biaisée ([relevé](../../../laboratoire/02_LITERATURE/C2-lemme-3-6-sous-loi-biaisee.md)). Aucune fiche ne contenait de calcul certifié des symétries cycliques.

## Pièces

[Question figée](../../../laboratoire/07_EXPERIMENTS/C2-cyclique/QUESTION.md) · [Confrontation](../../../laboratoire/07_EXPERIMENTS/C2-cyclique/CONFRONTATION.md) · [Programme X](../../../laboratoire/07_EXPERIMENTS/C2-cyclique/x/resultats.md) · [Programme Y](../../../laboratoire/07_EXPERIMENTS/C2-cyclique/y/resultats.md) · [Démonstration du cycle 82, proposition 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0082.md)

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-02-influence-bornee-suffit-pour-le-cas-16|Cas nº 16 · Une influence totale bornée des symétries suffirait à la dureté, mais pas sous 97/32]] (précise, par des certificats vérifiés aux arités impaires de 9 à 23, le contre-exemple cyclique envisagé contre la méthode étudiée dans)

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md`](../../../fiches/2026-12-03-aucune-symetrie-cyclique-du-cas-16-de-9-a-23.md)
