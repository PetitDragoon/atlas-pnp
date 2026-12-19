# CYC-0006 · Mesures de la règle figée le 27 novembre 2026

Sur les quatre familles, la règle a produit **90 arbres**. Le moteur a exécuté **66 arbres jusqu’à la racine**, tous avec verdict SAT. Pour les 24 autres, la géométrie a donné le nombre exact d’affectations que le moteur visiterait. Un calcul indépendant a établi SAT sur chacun des 90 cas. L’archive conserve séparément les 90 listes de nœuds et leurs ordres de variables. [Mesures détaillées](mesures.json) · [Plans complets](plans.zip) · [Règle gelée](../../01_PROBLEM/cycle-0006/regle.md)

## Protocole

Chaque taille emploie l’entrée originale et deux transformations pseudo-aléatoires, graines 17 et 73. Chaque transformation bijecte les identifiants, permute les littéraux à l’intérieur des clauses et permute les occurrences. Le sélecteur reçoit seulement les occurrences explicites. Le fichier des mesures conserve les empreintes des entrées, des arbres et des ordres. La campagne fabrique les instances et les témoins. Le moteur reconstruit les frontières depuis le postordre et contrôle que chaque occurrence apparaît exactement une fois. [Générateurs et campagne](campagne.py) · [Moteur exact](executer.py)

- **Interface.** Pour chaque nœud, le moteur calcule les variables situées des deux côtés de sa coupe. On note *b* la largeur maximale de ces bords, *u* la taille maximale de l’union des bords des deux enfants et *w* la largeur de l’ordre d’élimination dans le graphe primal.
- **Tables.** Une cellule d’un octet représente chaque affectation du bord. Une feuille inspecte toutes les affectations de sa portée. Chaque fusion inspecte toutes les affectations de l’union des bords enfants. Les colonnes « inspections » additionnent feuilles et fusions. Le JSON isole la contribution des fusions. Le compteur d’exécution et le nombre déduit des interfaces coïncident dans les 42 exécutions denses complètes.
- **Krom.** Un enregistrement est une clause du support dédupliqué. Le travail compté additionne les clauses lues à l’entrée de chaque nœud, celles balayées par pivot et les paires candidates pour la résolution. Le JSON sépare ces trois termes, les feuilles et les fusions, ainsi que le pic de clauses intermédiaires dédupliquées. Le chronométrage inclut aussi le tri Python et la manipulation des supports. La projection réemploie le calcul de CYC-0004. [Projection Krom](../CYC-0004/deux_cnf/supports.py)
- **Plafond de matérialisation.** Les seuils fixés avant l’exécution sont de 16 000 000 affectations visitées sur l’arbre et 1 048 576 cellules dans une table. Quand l’un des deux est dépassé, le plan est archivé, avec les deux motifs s’ils s’appliquent. Aucun temps d’exécution hypothétique n’est extrapolé. La décision du sélecteur sur sa promesse figure dans un champ distinct.
- **Oracles.** Sur les tailles jusqu’à 8, chaque nœud dont l’intérieur comporte au plus huit variables est soumis à une énumération exhaustive des affectations locales. L’oracle retrouve le bord par comptage d’occurrences et compare toutes ses clés au support calculé. Pour le compteur de CYC-0004, un solveur DPLL relit les clauses, sans indication jusqu’à 8 et avec le seul mot d’entrée fixé à `(1,0,…,0)` au-delà. Pour les trois autres familles, une affectation complète est vérifiée sur les occurrences réelles. [Compteur exact et DPLL](../CYC-0004/encodage_hwb.py)

## Clique binaire positive

Les trois habillages donnent les mêmes valeurs sur les huit tailles 4, 6, 8, 12, 16, 24, 32 et 40. Le peigne canonique conserve peu de clauses malgré un bord linéaire.

| Variables | Occurrences | b | u | Clauses max d’un support | Pic intermédiaire | Inspections totales |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 6 | 3 | 4 | 2 | 3 | 21 |
| 8 | 28 | 7 | 8 | 6 | 7 | 139 |
| 16 | 120 | 15 | 16 | 14 | 15 | 919 |
| 32 | 496 | 31 | 32 | 30 | 31 | 6 447 |
| 40 | 780 | 39 | 40 | 38 | 39 | 12 219 |

À 40 variables, les fusions effectuent 11 439 des 12 219 inspections. Toutes les clauses sont positives. La résolution considère zéro paire complémentaire sur cette famille.

## Compteur–multiplexeur de CYC-0004

Les 18 plans utilisent la première passe au degré minimum. Un intervalle donne les extrêmes des trois habillages à taille fixée. Les projections locales peuvent atteindre plusieurs centaines de milliers de cellules dès 16 entrées. Le renommage influence les choix à égalité.

| Entrées | Occurrences | w | b | u | Cellules max | Inspections totales | Statut du moteur |
|---:|---:|---:|---:|---:|---:|---:|---|
| 4 | 113 | 9–10 | 9–10 | 10–11 | 512–1 024 | 7 078–8 754 | exécuté |
| 6 | 151 | 10–11 | 10 | 11–12 | 1 024 | 15 522–20 308 | exécuté |
| 8 | 279 | 13–17 | 12–16 | 14–18 | 4 096–65 536 | 86 626–566 562 | exécuté |
| 16 | 665 | 20–21 | 17–18 | 21–22 | 131 072–262 144 | 6 855 784–12 921 092 | exécuté |
| 32 | 1 547 | 29–34 | 22–29 | 30–35 | 2²²–2²⁹ | 1 552 348 416–49 244 388 258 | déduit du plan |
| 40 | 1 867 | 29–31 | 22–28 | 30–32 | 2²²–2²⁸ | 1 669 901 168–8 706 058 948 | déduit du plan |

Les seuils de matérialisation arrêtent les six calculs des deux dernières lignes. Le DPLL en confirme le verdict. Les observations de la première passe couvrent ces 18 entrées. La garantie asymptotique pour la famille dépend de l’argument sur la largeur arborescente et du secours par séparateurs.

## Deux épreuves ternaires

La première famille contient une clause positive pour **chaque** triplet distinct de variables. La seconde contient les quatre clauses de l’équivalence `yᵢⱼ = xᵢ XOR xⱼ` pour chaque paire. La colonne « table vraie » compte les cellules d’un support acceptant toutes les clés du bord. Sur les lignes « déduit », les puissances de deux de la colonne « cellules max » résultent de la géométrie exacte des plans. Pour les XOR, la colonne « table vraie » a alors un certificat supplémentaire. Toutes les affectations d’un bord uniquement en variables x se prolongent en posant les y aux parités correspondantes. Le JSON fournit un indice de nœud pour chaque certificat.

| Famille | Variables x | b | u | Cellules max | Table vraie | Inspections totales | Statut |
|---|---:|---:|---:|---:|---:|---:|---|
| Triplets | 4 | 4 | 4 | 16 | 8 | 72 | exécuté |
| Triplets | 8 | 8 | 8 | 256 | 128 | 3 688 | exécuté |
| Triplets | 16 | 16 | 16 | 65 536 | 32 768 | 1 145 480 | exécuté |
| Triplets | 24 | 24 | 24 | 2²⁴ | — | 291 286 088 | déduit |
| Triplets | 40 | 40 | 40 | 2⁴⁰ | — | 23 681 822 540 520 | déduit |
| Triplets | 56 | 56 | 56 | 2⁵⁶ | — | 1 568 887 837 562 188 952 | déduit |
| XOR | 3 | 3 | 3 | 8 | 4 | 180–184 | exécuté |
| XOR | 4 | 3 | 4 | 8 | 8 | 380 | exécuté |
| XOR | 5 | 4 | 5 | 16 | 16 | 668 | exécuté |
| XOR | 8 | 7 | 8 | 128 | 128 | 2 692 | exécuté |
| XOR | 12 | 11 | 12 | 2 048 | 2 048 | 24 300 | exécuté |
| XOR | 24 | 23 | 24 | 2²³ | 2²³ | 100 579 180 | déduit |
| XOR | 40 | 39 | 40 | 2³⁹ | 2³⁹ | 7 687 998 757 036 | déduit |
| XOR | 56 | 55 | 56 | 2⁵⁵ | 2⁵⁵ | 504 403 151 555 199 476 | déduit |

À partir de quatre x, les trois ordres XOR éliminent tous les privés avant le premier x sur les tailles testées. Avec trois x, des égalités de degré permettent l’élimination d’un x alors qu’un privé subsiste. À 56, les deux familles renvoient un cœur de 56 variables x, de degré interne 55. Le seuil du sélecteur est 54 pour les triplets et 48 pour les XOR. Dans les deux cas, le sélecteur livre quand même l’arbre, respectivement 55 439 et 12 319 nœuds. Aux tailles 24 et 40, le seul arrêt vient du plafond de matérialisation du protocole.

## Vérifications indépendantes et temps observés

La première épreuve exhaustive couvre les 585 listes d’au plus trois occurrences sur un alphabet de huit clauses incluant vide, unités, répétitions et tautologies. La seconde couvre les 256 sous-formules du cube des huit triplets signés sur trois variables. Leur réunion en tant que deux séries comporte 841 passages, dont 585 SAT et 256 insatisfaisables. Pour ces séries, 4 553 nœuds et 17 600 clés ont été comparés à l’énumération directe. Les quatre familles ont ajouté 4 761 nœuds et 69 691 clés. Les 87 291 réponses locales contrôlées coïncident avec l’oracle.

| Famille | Plans | Arbres exécutés | Choix (s) | Géométrie (s) | Calcul des supports exécutés (s) |
|---|---:|---:|---:|---:|---:|
| Clique binaire | 24 | 24 | 0,0024 | 0,0049 | 0,0241 |
| Compteur | 18 | 12 | 0,0764 | 0,0194 | 2,6792 |
| Triplets | 24 | 15 | 0,4009 | 0,1388 | 0,3956 |
| XOR | 24 | 15 | 0,1463 | 0,0484 | 0,0169 |

Ces durées mesurées sous Python 3.14.8 sont des sommes sur les trois habillages, hors générations, oracles et archivage. Les champs JSON donnent chaque durée individuelle et celles des oracles. Le temps du calcul des supports inclut la collecte des pics de taille. Le nombre de visites, les cellules et les empreintes des plans ont été recalculés lors d’une nouvelle exécution.

Depuis la racine du projet, le contrôle suivant refait les campagnes et les oracles. Il vérifie les résultats hors chronométrages et les empreintes des 90 arbres et ordres conservés dans l’archive.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0006/campagne.py --verifier
```
