# CYC-0083 · Cas nº 16 : existe-t-il une symétrie cyclique, pliée et idempotente, à une arité impaire au moins 9 ?

## Question

Pour tout entier impair n ≥ 9, démontrer qu'aucune fonction f : {0,1}ⁿ → {0,1} n'est à la fois une symétrie du couple (A, OU₅) ci-dessous, pliée, idempotente et invariante par rotation des coordonnées, ou bien exhiber une arité impaire n ≥ 9 où une telle fonction existe.

Ce qui fait l'enjeu : s'il existait de telles fonctions à des arités impaires arbitrairement grandes, l'ensemble des symétries du couple ne vérifierait la condition 2-à-1 aléatoire de Banakh et Michno (arXiv 2604.22742, 2026) pour aucun choix de paramètres, et leur méthode de dureté ne pourrait pas s'appliquer à ce couple (cycle 82, proposition 6, démontrée). Une absence démontrée à toute arité impaire ferme cette voie de contre-exemple. Elle ne démontre pas la condition 2-à-1.

## Modèle et conventions

- **Le couple.** A = {00111, 01011, 01100, 01101, 10001, 10010} ⊆ {0,1}⁵ ; B = OU₅ = {0,1}⁵ ∖ {00000}.
- **Symétrie d'arité n.** Une fonction f : {0,1}ⁿ → {0,1} telle que, pour toute matrice 5 × n dont chaque colonne est dans A, le mot de longueur 5 obtenu en appliquant f à chaque ligne est dans B. Autrement dit, il n'existe aucun choix de colonnes c₁, …, cₙ ∈ A tel que f s'annule sur les cinq lignes.
- **Pliée** : f(¬x) = ¬f(x) pour tout x. **Idempotente** : f(0…0) = 0 et f(1…1) = 1.
- **Cyclique** : f(x₁, x₂, …, xₙ) = f(x₂, …, xₙ, x₁) pour tout x.

## Ce qui est acquis

- En arité paire, aucune fonction pliée n'est cyclique : le mot 0101…01 et son complément sont dans la même orbite de rotation (cycle 82, démontré).
- Une symétrie cyclique d'arité km donne, en identifiant les coordonnées modulo m, une symétrie cyclique d'arité m ; le pliage et l'idempotence se conservent. L'absence à l'arité m entraîne donc l'absence à tout multiple impair de m (cycle 82, démontré).
- Aux arités 3, 5 et 7, la majorité est la seule fonction cyclique, pliée et idempotente qui soit une symétrie (deux programmes indépendants, 3 décembre 2026).
- Aux arités impaires de 9 à 21, aucune n'existe : deux programmes indépendants, preuves d'insatisfiabilité certifiées et contrôlées. À l'arité 23, aucune n'existe d'après un seul programme, avec certificat contrôlé.
- **Le reste.** Par les deux points précédents, la question n'est ouverte que pour les arités impaires sans diviseur entre 9 et 23 : 25, 29, 31, 35, 37, 41, 43, 47, 49, 53, …, une infinité.

## Résultats attendus

- **R1 · Antériorité.** Un théorème publié qui donne la réponse, ou une partie (par exemple pour les n premiers, ou pour tout n assez grand), avec sa source exacte, ses hypothèses et leur traduction dans le modèle ci-dessus. Sinon, les références examinées et pourquoi elles ne s'appliquent pas.
- **R2 · Énoncé pour toutes les arités.** Soit une démonstration de l'absence pour tout n impair ≥ 9, soit une symétrie cyclique explicite à une arité impaire ≥ 9, contrôlée indépendamment. À défaut, l'énoncé le plus fort démontré (par exemple une infinité d'arités, ou toutes les arités au-delà d'un seuil), avec sa portée exacte.
- **R3 · Couverture calculée.** L'arité 23 reproduite par un second programme, et les arités du reste traitées par calcul jusqu'à la plus grande atteignable, chacune avec un certificat d'insatisfiabilité contrôlé ou un témoin vérifié. Distinguer le calcul fait du budget fixé.
- **R4 · Portée.** Ce que le résultat ferme et ce qu'il laisse ouvert pour la méthode de Banakh et Michno appliquée au cas nº 16 : condition 2-à-1 aléatoire, borne d'influence, dureté conditionnelle. Dire ce que disent les sources, sans inférence non marquée.
- **R5 · Expérience.** Un programme exécutable (bibliothèque standard, solveurs installés `cadical` et `kissat`) qui, pour une arité donnée, contrôle chaque pas de l'argument de R2 qui dépend de n, ou produit et vérifie le certificat de R3, avec un recalcul des contraintes indépendant du solveur.

## Exemples limites à traiter

- n = 7 : la majorité existe. Montrer où l'argument de R2 cesse de s'appliquer en dessous de 9.
- n = 25 = 5², la plus petite arité du reste, et n = 29, le plus petit nombre premier du reste.
- Une fonction pliée et cyclique qui n'est pas idempotente : l'idempotence est-elle nécessaire à l'argument ?

## Hors périmètre

Toute conclusion sur P contre NP. Le résultat visé concerne un problème à promesse précis et une condition d'une méthode de dureté ; il ne classe pas le cas nº 16.

## Réussite

Niveau 3 visé : un énoncé démontré pour toutes les arités impaires au moins égales à 9, ou un contre-exemple contrôlé, critiqué et audité, avec une expérience exécutable. Si seule une partie du reste est couverte, le cycle donne l'énoncé démontré et l'état du reste au même critère.
