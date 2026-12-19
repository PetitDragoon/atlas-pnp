# CYC-0093 · Seconde recherche, avec les mots de l’explorateur C

Auteur : direction, 8 décembre 2026, après ouverture simultanée des trois rapports. Les requêtes dans le carnet sont de la direction ; la recherche dans la littérature a été confiée à un agent distinct (Claude Opus, contexte neuf), dont le dossier est [ici](CYC-0093-recherche-c-sources.md).

## Questions et réponses

**Quelle est l’idée de C ?** Découper au hasard les N horaires en morceaux de petit diamètre, de sorte que la boule de rayon R − 1 autour d’un horaire reste entière dans son morceau avec une probabilité N^{−O(R/(sQ))}, puis ordonner les morceaux au hasard. Un lemme élargi de l’ensemble sans cycle, où un simple rang remplace le potentiel, transforme ce découpage en borne : c_X(R) ≥ ¼·F_s·(2N)^{−8(R−1)/(sQ)}, sans aucun théorème cité. C ajoute une borne locale par ordre uniforme des horaires, et conjecture une forme quadratique en R/(sQ).

**Le bibliothécaire l’avait-il retrouvée ?** Non. Son dossier ne contient que les ensembles nuls aléatoires (Arora 2008, Chang 2024), pas les partitions aléatoires. L’explorateur B, qui n’avait pas la littérature, a trouvé la même borne par une autre partition.

**La littérature la contient-elle ?** L’outil, oui. La partition de C est celle de Miller 2013 (décalages exponentiels) ; celle de B est le lemme 3.1 de Mendel 2007, preuve comprise. Leur emploi pour minorer un minrang, un code d’index ou un ensemble sans cycle n’a pas été retrouvé. La conjecture de C est fausse sous forme de partition, et vraie sous la forme unilatérale de Chang 2024.

## Requêtes et rendus

Dans le carnet, par les mots (`memoire.py mots`) :

- « partition aléatoire décalages exponentiels » : aucune fiche ne contient tous les mots ; les plus proches (familles 212, 281, 188, 175, résolution ETH) sont sans rapport.
- « décomposition à remplissage faible diamètre » : familles 230, 257, 156, 336 et la fiche CLIQUE ; sans rapport.
- « Caro Wei ordre aléatoire ensemble sans cycle » : familles de physique statistique (217, 233, 281, 375, 216) ; sans rapport.

Dans le carnet, par le sens (`mots_sens.py`, -k 10) :

- « Découper au hasard un ensemble fini de points en morceaux de petit diamètre en gardant entière la boule autour d’un point » : familles 336, 248, 098, 055, 368, 156, 183. Aucune ne traite de partitions aléatoires d’un espace métrique fini.
- « Minorer la taille d’un ensemble sans cycle par un ordre aléatoire des sommets » : familles 223, 189, 219, 211, 170, 310, 106. Rapprochements de vocabulaire ; le principe de Caro–Wei orienté n’est que dans le dossier H du 8 décembre (Asgarli 2025).

Dans la littérature (agent distinct, pages HTML seulement ; détail dans son dossier) :

- **Partition à décalages exponentiels** : Miller 2013, algorithme 2, lemmes 4.2 (plus grand décalage) et 4.4 (écart entre les deux meilleurs centres, par absence de mémoire) `[lu]`. Le lemme sur une boule entière n’y est pas ; la forme « à remplissage » est dans Filtser 2019 `[lu]`.
- **Partition par permutation et rayon uniforme** : Mendel 2007, lemme 3.1 `[lu, ar5iv]` : P[B(x, t) ⊂ P(x)] ≥ (|B(x, Δ/8)|/|B(x, Δ)|)^{16t/Δ} pour t ≤ Δ/8, avec la même construction et le même rapport de boules que B.
- **Forme quadratique** : non retrouvée pour des partitions ; sur le cube de Hamming, l’exposant d’une partition est au moins linéaire en ρ/Δ (déduction de l’agent à partir de Harper et de Kleitman, non relue). La forme quadratique existe pour les ensembles nuls aléatoires : Chang 2024, théorème 3, déjà au dossier du bibliothécaire.
- **Lemme élargi et borne locale** : le principe (ordre aléatoire, Caro–Wei orienté) est dans Gruber 2011 et Asgarli 2025 ; la forme « ordre sur les horaires et condition sur une boule » n’a pas été retrouvée.
- **Antériorité de l’emploi** : six requêtes génériques, aucun usage d’une partition aléatoire pour minorer un minrang, une longueur de code d’index ou un ensemble sans cycle.

Verdict — retrouvée par la bibliographie

Portée du verdict : il vaut pour l’outil, la partition aléatoire à remplissage et son lemme de protection (Mendel 2007, Miller 2013), retrouvé par la seconde recherche et non par le bibliothécaire. Il ne vaut pas pour son emploi : ni le lemme élargi de l’ensemble sans cycle, ni la borne sur c_X(R), ni le plancher qui en découle ne sont dans le carnet ou dans les sources lues. B et C les ont obtenus séparément.

Test — l’idée vaut si la borne ¼·N^{−8(R−1)/⌈sQ⌉}·E_s est démontrée en entier sans source, si elle suffit à donner un plancher en n·(log log n)²/log n avec des constantes explicites, et si elle bat les bornes à constantes non chiffrées sur une plage de R/Q. Elle serait réfutée par un ensemble X et une matrice admissible de rang inférieur à la borne sur un petit cas, ou par une erreur dans le lemme de protection.

## Références citées par C, de mémoire

Miller 2013 (attribution confirmée par la seconde recherche), Calinescu 2005 et Fakcharoenphol 2004 (partitions à remplissage ; PDF non ouverts), Charikar 1998 (découpe en boules de ℓ₂), Caro 1979 et Wei 1981, Haemers 1979, Bar-Yossef 2006. Les lignes manquantes sont dans `memoire/bibliographie-a-integrer/2026-12-08-cyc93-recherche-c.csv`.
