---
aliases:
  - "Pourquoi la fusion compte juste et pourquoi la largeur reste un obstacle"
origine: "laboratoire"
releve: "2026-11-27"
source: "fiches/26-recurrence-tests-et-largeur.md"
---

# Pourquoi la fusion compte juste et pourquoi la largeur reste un obstacle

Statut — CYC-0002 clos au niveau 3. Preuve mathématique auditée, résultats expérimentaux reproduits et théorèmes locaux vérifiés dans Lean  
Relevé — 2026-11-27  
Mots-clés — CNF-XOR, recollement, largeur d’interface, table dense, correction, coût binaire, code linéaire  
Concepts — comptage, restriction, verification, uniforme, compression
Repasse — 2026-12-02, GPT (repasse complète, lot 5)

## Questions et réponses

**Comment vérifier un compte intermédiaire quand une erreur dans une case peut laisser le total final inchangé ?** Pour chaque sous-arbre et chaque valeur de la frontière, on énumère indépendamment les choix que la case doit compter. Dans l’essai décrit, mettre une case à zéro n’a pas changé le total final, déjà nul. La comparaison case par case a détecté l’erreur.

**Comment contrôler la récurrence de comptage si un compte final nul masque une erreur ?** Il faut comparer chaque case de chaque sous-arbre à l’énumération indépendante. Parmi 135 069 cases contrôlées, remplacer un 1 par zéro a été détecté malgré un compte final inchangé.

**Quelle obligation de la cible Lean subsiste après la preuve de la bijection de fusion ?** Il reste à construire une machine déterministe commune écrivant les comptes et leurs clés canoniques en au plus C·4^w·(N+1)^e transitions sur toute entrée de longueur N avec arbre fourni.

## En mots simples

Chaque case indique combien de choix sont possibles dans un morceau du problème quand on fixe les valeurs qu’il partage avec le reste. Pour réunir deux morceaux, on assemble les choix qui s’accordent sur ces valeurs. Une erreur dans une case peut disparaître du total si ce total est déjà nul. Refaire le compte de chaque case permet de voir où les deux calculs diffèrent.

## Ce qui a débloqué

- **Familles** — local-global, décomposition
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — Indexer les comptes locaux par les valeurs des formes communes et recoller les évaluations qui s’accordent.
- **Sphère d’accueil** — algèbre
- **Outil** — Recoller les évaluations compatibles sur les formes communes. — ancrage : « Le programme recolle deux évaluations si elles s’accordent sur les formes communes. »
- **Hypothèse qui rend l’outil applicable** — Le compteur reçoit les clauses, les équations de parité explicites et l’arbre qui fixe les regroupements. — ancrage : « Le compteur reçoit une 3-CNF, un système explicite d’équations de parité et un arbre de clauses. »
- **Forme d’obstacle levé** — Il fallait savoir ce que compte une case avant de pouvoir vérifier la fusion. — ancrage : « Chaque case compte des évaluations distinctes du sous-arbre pour une valeur donnée à la frontière. »
- **Ce que l’outil ne donne pas** — La preuve sur papier et les lemmes formalisés laissent ouverte la construction certifiée de la machine commune à toutes les entrées.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

La preuve sur papier donne un temps en O(4^w · poly(N)) pour l’arbre fourni sur entrée explicite de longueur N. L’auditeur a rapproché les quantificateurs et la borne de la cible Lean, les objections et les calculs indépendants. [Bilan et décision du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

Le compteur reçoit une 3-CNF, un système explicite d’équations de parité et un arbre de clauses. Chaque case compte des évaluations distinctes du sous-arbre pour une valeur donnée à la frontière. Le programme recolle deux évaluations si elles s’accordent sur les formes communes. À la racine, il rétablit le nombre de prolongements aux bits invisibles. Les 135 069 cases de 73 425 tables correspondent à l’énumération indépendante sur 20 138 couples entrée-arbre. Remplacer une case de valeur 1 par zéro a laissé inchangé un compte final déjà nul. Le contrôle des cases a détecté l’erreur. [Expérience et commande de reproduction](../../../laboratoire/07_EXPERIMENTS/CYC-0002/bilan.md)

La cible Lean exige une machine déterministe commune à toutes les entrées. Elle doit écrire les comptes et leurs clés canoniques en au plus C·4^w·(N+1)^e transitions, pour des constantes C et e fixées. Sept lemmes ont été compilés, dont la bijection de fusion, la décomposition de la fibre d’une case et le critère d’égalité de deux représentants. Le passage de ces lemmes à une machine dont Lean vérifierait le résultat et le temps sur toutes les entrées reste ouvert. La comparaison entre le prototype et la définition gelée couvre 125 cas, toutes leurs largeurs et 3 938 bits de sortie. Pour la rejouer, exécuter `python3 -B laboratoire/06_LEAN/CYC-0002/comparer_sorties.py`. [Cible et encodage](../../../laboratoire/06_LEAN/CYC-0002/LECTURE_CIBLE.md) · [Preuves locales](../../../laboratoire/06_LEAN/CYC-0002/formalisation.md) · [Comparaison des sorties](../../../laboratoire/06_LEAN/CYC-0002/comparer_sorties.py)

Le temps dépend de la largeur w de l’arbre fourni. Sur m variables, les clauses positives xᵢ OU xⱼ pour toutes les paires ont exactement m+1 solutions. Pour tout arbre de ces clauses, une coupure a une largeur proportionnelle à m. Écrire toutes ses cases est déjà superpolynomial en la taille de l’entrée. Les égalités sur toutes les paires fournissent aussi une famille à deux solutions de largeur linéaire. Remplacer les comptes par des booléens conserve cet obstacle pour les tables denses. Le reconnaître localise un choix de représentation à revoir si l’on vise la décision de SAT. [Preuve pour tout m et contrôles finis](../../../laboratoire/01_PROBLEM/cycle-0002/limite-largeur.md)

## Liaisons

- éprouve : [[1 - Fiches de fond/22-fusion-clauses-parites|Compter les solutions en réunissant deux sous-arbres de clauses]] (vérifie les fibres de la fusion et mesure les limites des tables proposées dans)
- compare : [[1 - Fiches de fond/23-largeur-clique-privee|Combien de clés faut-il écrire, même avec le meilleur arbre de clauses ?]] (compare des familles de tables denses avec le cas, où même les clés positives sont nombreuses, de)

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Fiche d'origine, qui fait foi : [`fiches/26-recurrence-tests-et-largeur.md`](../../../fiches/26-recurrence-tests-et-largeur.md)
