---
aliases:
  - "Famille 013 · Peut-on obtenir tous les nombres premiers en additionnant deux ensembles ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-013/README.md"
---

# Famille 013 · Peut-on obtenir tous les nombres premiers en additionnant deux ensembles ?

Statut — Aucun appui établi pour une conclusion P/NP du laboratoire.  
Relevé — 2026-11-28  
Mots-clés — conjecture d’Ostmann, Goldbach inverse, nombres premiers, crible, collisions  
Concepts — asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 17)

## Questions et réponses

**Peut-on choisir deux ensembles d’entiers ayant chacun au moins deux éléments pour que leurs sommes donnent exactement tous les nombres premiers à partir d’un certain rang ?** Le manuscrit exclut cette possibilité. Si les sommes couvrent tous les grands premiers, les restes que les deux ensembles doivent éviter rendent inévitable la présence d’une infinité d’entiers composés.

**Quelle obstruction par congruences empêche une somme A+B de coïncider finalement avec les premiers ?** Si deux grands termes ont des restes opposés modulo p, leur somme est un multiple de p supérieur à p. Éviter toute grande somme composée impose des exclusions simultanées modulo chaque premier.

**Quel contrôle arithmétique sur les collisions manque pour les profils des fonctions booléennes ?** Deux entiers distincts collisionnent modulo p seulement si p divise leur différence. Il faudrait borner de façon comparable les collisions d’une même paire de fonctions pour plusieurs observations.

## En mots simples

On veut obtenir tous les grands nombres premiers en additionnant des nombres pris dans deux listes. Pour éviter un multiple d’un premier donné, certains restes occupés dans la première liste interdisent des restes dans la seconde. La couverture de tous les grands premiers impose aussi que les listes soient assez fournies. En comptant quand deux nombres ont le même reste, on obtient finalement deux exigences incompatibles.

## Ce qui a débloqué

- **Familles** — contradiction, combinatoire
- **Sphère de départ** — théorie des nombres
- **Transformation** — Supposer que la somme coïncide finalement avec les premiers et traduire cette hypothèse en contraintes sur les restes de ses deux sommants.
- **Sphère d’accueil** — théorie des nombres
- **Outil** — La statistique de collision des restes contrôle les écarts des deux distributions à l’uniformité. — ancrage : « Le lemme 2.5 exploite les collisions de restes pour borner, en moyenne pondérée sur les premiers, l’écart des distributions à l’uniforme sur les parties d’une partition contenant ces restes. »
- **Hypothèse qui rend l’outil applicable** — Chacun des deux ensembles doit contenir au moins deux éléments. — ancrage : « Choisissons deux ensembles $A$ et $B$ d’entiers positifs ou nuls, chacun avec au moins deux éléments. »
- **Forme d’obstacle levé** — Éviter toutes les grandes sommes composées et couvrir tous les grands premiers imposent deux estimations incompatibles. — ancrage : « La contradiction finale oppose deux bornes sur la même statistique. »
- **Ce que l’outil ne donne pas** — Le contrôle des collisions modulo plusieurs premiers repose sur une propriété de la différence de deux entiers.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet


## Résultat du manuscrit

Choisissons deux ensembles $A$ et $B$ d’entiers positifs ou nuls, chacun avec au moins deux éléments. Formons toutes les sommes $a+b$, avec $a$ dans $A$ et $b$ dans $B$. Le manuscrit affirme que, **quel que soit le seuil choisi**, il reste au-delà de ce seuil un premier absent ou un entier composé présent. Ainsi, si les sommes couvrent tous les premiers suffisamment grands, elles contiennent aussi une infinité d’entiers composés. Le minimum de deux éléments importe, car ajouter le singleton $\{0\}$ à l’ensemble des premiers le reproduit exactement. Le théorème porte sur des ensembles arbitraires et ne fixe aucune longueur d’entrée informatique. [M1, p. 1, théorème 1.1 et p. 2]. [Manuscrit unique de la famille, OpenAI, 24 septembre 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/the-additive-indecomposability-of-the-primes-September-24-2026/paper.pdf)

Le lemme 2.2 écarte le cas où l’un des ensembles est fini. Dans le cas de deux ensembles infinis, fixons un premier $p$. Si deux éléments assez grands $a$ et $b$ vérifient $a\equiv -b\pmod p$, leur somme est un multiple de $p$ strictement supérieur à $p$. Exclure les grandes sommes composées impose donc des classes de restes disjointes à $A$ et à $-B$, pour chaque $p$. Le lemme 2.5 exploite les collisions de restes pour borner, en moyenne pondérée sur les premiers, l’écart des distributions à l’uniforme sur les parties d’une partition contenant ces restes. La couverture des grands premiers intervient aussi dans la preuve. La contradiction finale oppose deux bornes sur la même statistique. [M1, p. 3, aperçu de la preuve, p. 4, lemme 2.2, p. 5, théorème 2.3 et § 2.3, p. 6, lemme 2.5, p. 79, fin du § 9].

## Comparaison avec le cycle 17

**Fait du laboratoire.** Les agents comptent une fois chaque fonction booléenne calculable avec au plus un nombre fixé de portes. Ils tirent deux fonctions uniformément avec remise et demandent si elles ont la même empreinte, donnée par certains coefficients de degré trois. À quatre entrées et au budget de quatre portes, les deux empreintes possibles comptent 8 360 et 5 264 fonctions. Le recalcul du score de collision donne $2(8360^2+5264^2)/13624^2-1=149769/2900209<1/16$. Ce cas est extérieur au calendrier de tailles et de budgets exigé par le cycle. [Énoncé du cycle 17](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Effectifs mesurés](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Inférence de transfert.** L’objet commun est la probabilité que deux tirages indépendants portent la même étiquette. Dans le manuscrit, si deux entiers distincts ont le même reste modulo $p$, alors $p$ divise leur différence. C’est ce qui borne la contribution cumulée d’une même paire sur plusieurs premiers [M1, p. 6, avant (2.6)]. Pour importer cette estimation, il faudrait établir une borne analogue sur les paires de fonctions ayant les mêmes coefficients cubiques, sous la loi et aux budgets du cycle. L’identité de collision recalculée ci-dessus ne donne pas cette borne. La fréquence des collisions aux longueurs requises reste ouverte. [Bilan du cycle 17](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

## Portée des contrôles

Lecture ciblée du texte paginé aux p. 1–7 et 78–79, puis vérification visuelle des p. 1, 4, 5, 6 et 79 du PDF à 200 ppp. La contre-lecture a porté sur les deux inclusions de (2.3), l’hypothèse de cardinalité et le sens des bornes finales. Les effectifs du cycle ont servi à refaire le calcul en fractions exactes. L’index Lean fourni ne répertorie pas ce manuscrit à la révision citée. La lecture et le recalcul ont été menés par un seul lecteur, sans compilation Lean, reproduction intégrale de la preuve ni audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/the-additive-indecomposability-of-the-primes-September-24-2026/paper.pdf) et les passages qui citent ces travaux. La variante de la remarque 5.4 est indiquée comme facultative.

La [liste complète des 18 travaux](../../../laboratoire/02_LITERATURE/openai-math-013-travaux-anterieurs.md) donne les renvois pour chaque manuscrit. Les travaux suivants interviennent dans les étapes principales.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Christian Elsholtz, *Additive decomposability of multiplicatively defined sets* | 2006 | M1 [10], p. 5 — Les deux sommants d’une décomposition hypothétique satisfont des bornes de taille autour de la racine carrée. | à verser |
| P. X. Gallagher, *A larger sieve* | 1971 | M1 [13], p. 6 — Compter les paires ayant le même reste permet de mesurer l’écart à l’uniformité sur les classes occupées. | à verser |
| Ben Green et Adam J. Harper, *Inverse questions for the large sieve* | 2014 | M1 [16], p. 6 — La stabilité du grand crible inverse et les tests par caractères quadratiques servent à contrôler les collisions et les noyaux. | à verser |
| D. R. Heath-Brown, *A mean value estimate for real character sums* | 1995 | M1 [18], p. 17 — Le grand crible quadratique borne le nombre de noyaux sans facteur carré compatibles avec les tests. | à verser |
| H. L. Montgomery, *Zeros of L-functions* | 1969 | M1 [26], p. 41 — L’estimation de densité des zéros intervient dans le choix d’un ensemble de premiers sans conducteur exceptionnel. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-013/README.md`](../../../fiches/openai-math-013/README.md)
