# CYC-0004 · Produit et projection de deux ROBDD

Le 27 novembre 2026, pour 40 variables libres et 6 bits à oublier, les deux résumés occupent ensemble 987 nœuds de décision distincts. Leur conjonction en occupe 6 014. L’abstraction existentielle livre le ROBDD de la fonction du bit de poids caché (HWB) avec 824 377 nœuds accessibles. Le même programme a retrouvé tous les compteurs dans un second processus.

## Conventions et construction

Les indices de x commencent à 1. Pour n ≥ 1, le code non signé de k comporte r = ⌈log₂(n+1)⌉ bits. L’ordre commun teste k du bit fort au bit faible puis x₁, …, xₙ. R est vrai si k égale le poids de x, y compris pour k = 0. S est vrai si 1 ≤ k ≤ n et xₖ = 1. La sortie ∃k (R ∧ S) vaut donc 1 si la position numérotée par le poids appartient aux positions à 1.

Pour construire R, le programme maintient un ROBDD pour chaque poids exact du suffixe déjà traité. En ajoutant xᵢ, les deux branches correspondant au poids j demandent respectivement les poids j et j−1 sur le suffixe suivant. Un poids impossible mène à 0. Le constructeur de S affecte au code k sa variable xₖ et affecte 0 aux codes invalides. Chaque enfant reçoit ensuite un arbre sur les r bits de k, réduit par partage. La construction demande O(n² + 2ʳ) appels au constructeur de nœuds pour R et O(n + 2ʳ) pour S, avec 2ʳ ≤ 2n.

Le gestionnaire partage les triplets (niveau, branche 0, branche 1) et élimine un test dont les branches sont identiques. La conjonction utilise la récursion de Shannon avec mémoïsation des paires de racines commutatives. L’abstraction remplace chaque nœud de k par la disjonction des deux résidus projetés. Elle s’arrête dès qu’elle rencontre un terminal ou un nœud de x. Les disjonctions partagent une même table de paires au sein d’une projection. Chaque taille utilise un gestionnaire neuf. Il n’y a ni arête complémentée ni réordonnancement.

## Résultats

Chaque colonne de taille compte les nœuds de décision accessibles depuis la racine indiquée. L’union des enfants compte un nœud partagé une seule fois. Les deux terminaux sont exclus. Les deux dernières colonnes comptent les paires distinctes traitées par l’opérateur correspondant, cas terminaux compris.

| n | r | R | S | Union des enfants | R ∧ S | ∃k (R ∧ S) | Paires AND | Paires OR |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 8 | 5 | 12 | 7 | 1 | 10 | 6 |
| 4 | 3 | 20 | 10 | 29 | 21 | 8 | 31 | 21 |
| 8 | 4 | 55 | 19 | 73 | 85 | 55 | 121 | 142 |
| 12 | 4 | 104 | 26 | 129 | 223 | 238 | 301 | 637 |
| 16 | 5 | 172 | 36 | 207 | 472 | 854 | 608 | 1 821 |
| 20 | 5 | 253 | 43 | 295 | 858 | 2 819 | 1 068 | 5 795 |
| 24 | 5 | 351 | 51 | 401 | 1 417 | 8 959 | 1 717 | 20 579 |
| 28 | 5 | 464 | 58 | 521 | 2 179 | 27 970 | 2 585 | 56 504 |
| 32 | 6 | 597 | 69 | 665 | 3 181 | 86 634 | 3 709 | 145 317 |
| 36 | 6 | 742 | 76 | 817 | 4 447 | 267 434 | 5 113 | 407 020 |
| 40 | 6 | 904 | 84 | 987 | 6 014 | 824 377 | 6 834 | 1 227 010 |

À n = 40, la conjonction crée 5 571 nœuds et la projection en crée 871 963. Le gestionnaire en a alors alloué 878 521 au total, allocations temporaires comprises. L’abstraction demande 89 visites pour 85 racines distinctes et ses disjonctions demandent 2 344 498 visites de paires. Le fichier de résultats détaille pour chaque étape les appels de construction, les tests redondants éliminés et les triplets réutilisés. [Compteurs structurels](resultats.json)

Sur Darwin arm64, Python 3.14.8, le passage de référence à n = 40 a pris 0,188 ms pour R, 0,018 ms pour S, 3,113 ms pour la conjonction et 1 118,766 ms pour la projection. Ces chronométrages uniques entourent l’opération de construction et excluent le décompte des nœuds accessibles et la validation. Toute la campagne, tests, décomptes et validation inclus, a pris 2,726 s. Le pic de mémoire résidente du processus a atteint 374,8 Mio. Les durées varient avec la machine et sa charge. [Chronométrage par taille et par étape](chronometrage.json)

## Contrôles et portée

Pour chaque n de 1 à 10, un oracle forme l’ensemble des positions à 1 de chaque vecteur. Il compare R, S et le produit sur les 30 644 couples (x,k), y compris les codes hors domaine. Il vérifie la projection sur les 2 046 vecteurs x. Le gestionnaire valide la stricte croissance des niveaux, l’unicité des triplets et l’élimination des tests redondants. Il contrôle que la racine projetée suit tous les bits de k. Pour chaque taille du tableau, une autre série couvre chaque poids et chacune des valeurs réalisables du bit désigné. Elle totalise 444 vecteurs supplémentaires vérifiés sur tous les codes k.

L’expérience mesure cette implémentation, cet ordre et la matérialisation explicite du ROBDD de sortie. Une borne asymptotique sur tous les ordres requiert une preuve distincte. Une décision SAT, un circuit général ou une autre représentation peuvent avoir un autre coût. L’expérience porte sur les deux relations déjà compilées.

## Rejeu

Depuis la racine du projet, la commande suivante relance les contrôles et compare chaque compteur au dépôt.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/obdd/campagne.py --comparer laboratoire/07_EXPERIMENTS/CYC-0004/obdd/resultats.json
```

Pour enregistrer un chronométrage indépendant, choisir un autre dossier de sortie.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0004/obdd/campagne.py --sortie /tmp/pnp-cyc-0004-obdd
```

L’option `--tailles 8 16 24 32` fournit un passage plus court tout en conservant les tests exhaustifs. [Programme Python](campagne.py)
