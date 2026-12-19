# Triplets positifs et contrôles signés du cycle 8

Le calcul atteint les **18 racines**, toutes vraies, et fournit deux mots de valeurs opposées pour **149 055 états**. À 16 variables, l’enfant gauche du premier bucket représente 34 052 clés vraies parmi 65 536 par **52 clauses ternaires et 16 noms de bord**. Le contrôle direct a parcouru les 65 536 clés de cet enfant dans chacune des trois présentations. [Script](positifs.py) · [Données par plan](mesures_positifs.json)

## Arbres de tous les triplets positifs

Chaque taille utilise les mêmes trois présentations qu’en cycle 6. L’original contient une occurrence par triplet. Pour les graines 17 et 73, une bijection renomme les variables et deux permutations mélangent l’ordre des littéraux et celui des occurrences. Le sélecteur du cycle 6 reçoit cette liste puis le moteur du cycle 8 reçoit les clauses et le plan choisi. Les valeurs du tableau sont identiques pour les trois présentations d’une taille. Le pic compte les clauses présentes dans un état rendu. Les trois dernières colonnes portent uniquement sur le fils gauche du premier bucket. [Sélecteur](../CYC-0006/regle.py) · [Règle de fusion](../../01_PROBLEM/cycle-0008/regle.md)

| Variables | Occurrences | Nœuds | Non constants certifiés | Pic de clauses | Clauses à gauche | Clés vraies à gauche | Cellules du format dense à gauche |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 10 | 19 | 16 | 3 | 3 | 25 | 32 |
| 8 | 56 | 111 | 105 | 11 | 10 | 163 | 256 |
| 16 | 560 | 1 119 | 1 105 | 53 | 52 | 34 052 | 65 536 |
| 24 | 2 024 | 4 047 | 4 025 | 127 | 126 | 8 454 278 | 16 777 216 |
| 32 | 4 960 | 9 919 | 9 889 | 233 | 232 | 2 151 677 964 | 4 294 967 296 |
| 48 | 17 296 | 34 591 | 34 545 | 541 | 540 | 140 746 078 298 125 | 281 474 976 710 656 |

Chaque bord du fils gauche contient les *n* noms. Pour retrouver ce fils, le contrôleur cherche le sous-arbre dont les feuilles correspondent exactement aux occurrences du premier pivot. Les 52 clauses au nœud 949 pour *n* = 16 occupent 156 occurrences de littéraux. Les 540 clauses au nœud 33 153 pour *n* = 48 en occupent 1 620. Toutes les projections sur ces 18 arbres ont traité **zéro paire de résolution**. Les pivots ne portent qu’un signe. Le JSON donne aussi le nombre de pivots et les clauses lues pour les traiter.

Pour les neuf archives communes, aux tailles 8, 16 et 24, les empreintes des entrées, des arbres et des ordres coïncident avec celles du cycle 6. Le moteur dense avait matérialisé 256 cellules au maximum et inspecté 3 688 affectations à *n* = 8. À *n* = 16, ces mesures atteignaient 65 536 cellules et 1 145 480 inspections. À *n* = 24, le pic dense de 16 777 216 cellules avait été déduit du plan. Les nombres de cellules aux tailles 5, 32 et 48 sont ici déduits des largeurs vérifiées. [Campagne dense](../CYC-0006/campagnes.md) · [Enfant gauche du premier bucket](../CYC-0006/support_universel.md)

## Contrôles indépendants

Sur les **149 418 nœuds**, le contrôleur reconstruit les occurrences du sous-arbre et compte le nombre d’occurrences de chaque variable pour retrouver le bord. Il relit les clauses initiales, retient celles qui se trouvent entièrement sur ce bord et vérifie l’égalité avec la CNF produite. Sur une formule positive, donner la valeur 1 à toutes les coordonnées privées satisfait simultanément les clauses écartées. Ce même prolongement maximal permet de vérifier, sur les clauses initiales, chacun des deux mots remis pour les 149 055 états certifiés.

Aux tailles 5 et 8, un deuxième oracle énumère toutes les affectations des variables du sous-arbre, retient celles qui satisfont les occurrences, projette leurs modèles sur le bord puis compare **chaque clé** à la CNF. Il couvre les 390 nœuds et leurs 10 950 clés cumulées pour les trois présentations.

Le nombre de clés vraies du fils gauche est aussi calculé depuis ses triplets. Mettre le pivot à 1 accepte toutes les clés restantes. Le mettre à 0 impose que les variables restantes valant 0 forment un ensemble indépendant dans le graphe des paires des triplets. Les premières lignes complètes de paires du bucket donnent chacune un sommet adjacent à tous les suivants. Le choix d’un de ces sommets comme première variable à 0 impose que les autres valent 1. Les arêtes résiduelles forment une seule étoile, éventuellement vide, ce que le contrôleur vérifie sur les paires effectives. Dans cette étoile, on compte séparément les possibilités avec centre à 0 et à 1. Jusqu’à 16 variables incluses, le résultat est également comparé à l’énumération de toutes les clés de cet enfant.

## Cas signés et limites de la détection

- **Résolvante utile et non-constance indéterminée.** La projection de `(1 ∨ 2) ∧ (¬1 ∨ 3)` sur 2 et 3 produit `(2 ∨ 3)`. Ajouter `(¬2 ∨ ¬3)` laisse exactement les mots 01 et 10. Le support XOR est non unate. Les trois essais du certificateur échouent et il rend le statut `indetermine`. Les quatre clés du nœud et les autres états du plan explicite concordent avec l’oracle.
- **Refus syntaxique malgré une unité équivalente.** Dans un nœud de bord 2, 3, 4, 5, le sous-arbre porte `(1 ∨ 2 ∨ 3) ∧ (¬1 ∨ 4 ∨ 5) ∧ (2)`. Les occurrences extérieures sont des tautologies qui maintiennent ces quatre noms au bord. La paire sur 1 produit une résolvante de largeur quatre et le moteur s’arrête au nœud 4 de l’arbre imposé. L’énumération indépendante retrouve les huit clés sur seize qui satisfont l’unité 2. L’exemple distingue ce refus de l’impossibilité de représenter le support.
- **Normalisation et statuts.** Deux autres arbres engendrent une résolvante de quatre occurrences avant normalisation. L’une est tautologique, l’autre se réduit à un vrai triplet. Un test où le troisième candidat seul réussit vérifie le mot fourni. D’autres couvrent répétitions de littéraux et de clauses, unité, unités contradictoires, clause vide et feuille tautologique. L’entrée sans occurrence donne un plan et une liste d’états vides.
- **Série exhaustive signée.** Sur trois variables, le sélecteur et le moteur s’exécutent sur les 256 sous-formules du cube des huit triplets signés distincts. L’oracle vérifie les 1 793 nœuds et leurs 12 559 clés. La série traite 1 089 paires de résolution. Seule la formule contenant les huit clauses est insatisfaisable.

## Coûts observés et rejeu

Les secondes ci-dessous additionnent les trois présentations sous Python 3.14.8. Le choix mesure l’appel public au sélecteur. Le calcul mesure l’appel au moteur, y compris sa géométrie et ses certificats. La vérification relit les occurrences, contrôle les supports et consulte les empreintes archivées. Les générations et l’écriture du JSON sont hors de ces intervalles. Ces temps locaux permettent de distinguer le coût du calcul de celui de l’oracle.

| Variables | Choix (s) | Calcul (s) | Vérification (s) |
|---:|---:|---:|---:|
| 5 | 0,0002 | 0,0003 | 0,0026 |
| 8 | 0,0005 | 0,0017 | 0,0842 |
| 16 | 0,0041 | 0,0182 | 1,4817 |
| 24 | 0,0146 | 0,0693 | 0,1718 |
| 32 | 0,0353 | 0,1849 | 0,5794 |
| 48 | 0,1328 | 0,7157 | 3,4967 |
| **Total** | **0,1875** | **0,9901** | **5,8164** |

Le périmètre de la campagne positive s’arrête à 48 variables. L’énumération de toutes les clés à tous les nœuds s’arrête à huit variables. À 16 variables, l’énumération supplémentaire porte sur le seul enfant désigné. Les cas signés sont limités aux plans et séries indiqués ci-dessus. Le rejeu depuis la racine du dépôt compare les sorties aux données archivées en excluant les temps.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0008/positifs.py --verifier
```
