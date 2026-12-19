# Test cyclique du cas nº 16 : résultats du programme Y (3 décembre 2026)

Question figée : `../QUESTION.md`, SHA-256 `46605b4d…c1db90` (contrôlée avant le travail). Le programme Y a été écrit sans lire le dépôt de X, ni rien sous `CYC-0082/`. Seule exception : le vérificateur LRAT du cycle 71, appelé sans modification.

Solveurs : CaDiCaL 3.1.0 (preuves LRAT texte, `--lrat --no-binary`), kissat 4.0.4 (second avis sans preuve). Machine : Mac à 12 cœurs et 16 Go de mémoire, calcul sur un seul cœur. Le journal complet de la dernière exécution, avec les temps et les empreintes, se trouve dans `journal.txt`. On le reproduit avec `zsh executer.sh`.

## Verdicts

| n | Verdict | Statut | Formule résolue | Variables | Clauses | Génération + résolution | Noyau certifié |
|---|---|---|---|---|---|---|---|
| 3 | **existe** : majorité | témoin vérifié, unique | complète | 2 | 2 | 0,2 s | — |
| 5 | **existe** : majorité | témoin vérifié, unique | complète | 4 | 8 | < 0,1 s | — |
| 7 | **existe** : majorité | témoin vérifié, unique | complète | 10 | 212 | < 0,1 s | — |
| 9 | **n'existe pas** | **certifié** (deux certificats) | complète | 30 | 27 438 | 0,1 s | 8 clauses |
| 11 | **n'existe pas** | **certifié** (deux certificats) | complète | 94 | 4 940 692 | 12,1 s + 1,4 s | 22 clauses |
| 13 | **n'existe pas** | **certifié** | triangles | 316 | 17 131 | < 0,1 s | 25 clauses |
| 15 | **n'existe pas** | **certifié** | triangles | 1 096 | 57 260 | 0,1 s | 29 clauses |
| 17 | **n'existe pas** | **certifié** | triangles | 3 856 | 375 537 | 0,6 s + 0,1 s | 31 clauses |
| 19 | **n'existe pas** | **certifié** | triangles | 13 798 | 1 798 840 | 3,3 s + 0,5 s | 35 clauses |
| 21 | **n'existe pas** | **certifié** | triangles | 49 940 | 6 889 859 | 12,6 s + 1,8 s | 20 clauses |
| 23 | **n'existe pas** | **certifié** | triangles | 182 362 | 42 283 253 | 97,5 s + 34,0 s | 39 clauses |

Toutes les arités demandées ont été atteintes, bien en dessous de 20 minutes chacune : la plus coûteuse, n = 23, a pris 2 min 12 s de génération et de résolution, puis 15 s de contrôle de provenance. Aucun verdict ne reste au statut de mesure. Pour n = 9 et n = 11, la formule complète et la sous-famille des triangles donnent chacune un certificat. Kissat confirme l'insatisfiabilité des formules complètes pour n = 9 et 11, des familles de triangles de n = 13 à 23 et des huit noyaux.

## Le codage et pourquoi l'insatisfiabilité équivaut à l'absence

**Variables.** Pour n impair, les orbites d'un mot x et de son complément ¬x sous la rotation sont distinctes, puisque leurs poids |x| et n − |x| diffèrent. On crée une variable par paire {O, ¬O}. Son représentant est le plus petit mot des deux orbites, lu comme entier avec la coordonnée j au bit j − 1. Le littéral de f(x) est la variable si l'orbite de x contient le représentant, sa négation sinon. Les affectations correspondent ainsi exactement aux fonctions pliées et cycliques. L'idempotence ajoute la clause unitaire `-1`, qui fixe f(0…0) = 0 ; f(1…1) = 1 suit du pliage.

**Clauses (formule complète, `gen_cnf.cpp`).** Pour chaque matrice c ∈ Aⁿ de lignes r₁, …, r₅, on écrit la clause f(r₁) ∨ … ∨ f(r₅). C'est exactement la condition de symétrie. Les simplifications suivantes conservent les modèles :

- retirer le littéral f(0…0), faux par idempotence ;
- supprimer les clauses qui contiennent f(1…1), vraie, ainsi que les tautologies et les doublons ;
- n'énumérer que les matrices dont la première colonne porte le plus petit symbole présent : une rotation de c fait tourner les cinq lignes et laisse la clause inchangée ;
- retirer les clauses subsumées.

La formule est donc satisfiable **si et seulement si** une symétrie pliée, idempotente et cyclique existe. Le modèle donne alors le témoin.

**Sous-familles (n ≥ 13).** La formule complète compte de l'ordre de 6ⁿ/n clauses, soit environ 10⁸ dès n = 13. On résout donc une sous-formule faite de clauses de la formule complète, chacune recalculée à partir d'une matrice explicite. L'insatisfiabilité d'une sous-formule entraîne celle de la formule complète, donc l'absence. Ce sens suffit pour un verdict d'absence ; un modèle de la sous-formule, lui, ne prouverait rien. La sous-famille retenue, **T (« triangles »)**, regroupe les matrices dont trois lignes sont dans une même orbite de rotation. Ses clauses ont au plus trois littéraux. `gen_triangles.cpp` l'énumère directement : un triplet de lignes, un mot w minimal dans son orbite, deux décalages (s, t), puis toutes les complétions des deux autres lignes compatibles avec A.

**Ce qu'un certificat contient** (dossier `certificats/`, pour chaque n de 9 à 23) :

- `noyau_nN.cnf` : les clauses initiales réellement utilisées par la preuve de la famille, avec la clause d'idempotence en tête ;
- `noyau_nN.mat` : pour chaque clause, une matrice de Aⁿ qui l'engendre, avec les colonnes numérotées de 1 à 6 dans l'ordre de la question ;
- `noyau_nN.lrat` : la preuve LRAT de CaDiCaL pour la sous-CNF.

Trois contrôles indépendants, tous passés :

1. `verifier_clauses.py` recalcule en Python, sans le code C++, la numérotation des orbites puis, pour chaque matrice, ses lignes et sa clause. Il exige l'égalité exacte avec la CNF.
2. `verifier_lrat_y.cpp` est un vérificateur LRAT écrit pour ce test.
3. `CYC-0071/verifier_lrat.py`, le vérificateur du cycle 71, est appelé par `verifier_lrat_c71.py` sans modification.

Pour n = 9 et n = 11, la formule **complète** est aussi certifiée : `complete_n9.cnf` et `complete_n9.lrat`, puis `complete_n11.lrat`. La CNF complète de n = 11 pèse 93 Mo et n'est pas déposée. Son empreinte est `41fbca53fd38c613b246636731cdb9556d5f3d01029fdd205af8be44db976f60`, et `gen_cnf 11` la régénère à l'identique. Les deux vérificateurs l'acceptent : 4 940 692 clauses, 72 ajouts. Les empreintes des familles complètes de n = 9 à 23 figurent dans `journal.txt`. Celle de n = 23 pèse 933 Mo et n'est pas déposée ; son noyau suffit.

**Contrôles croisés des générateurs.**

- Pour n = 9, 11 et 13, l'énumération élaguée des clauses courtes (`gen_courtes.cpp`, au plus 3 littéraux) produit **exactement** la même CNF que l'énumération brute des 6ⁿ matrices suivie d'un filtrage (`gen_famille.cpp … tout`).
- Pour n = 9 à 17, l'énumération directe des triangles (`gen_triangles.cpp`) produit **exactement** la même CNF que le parcours élagué restreint aux triangles (`gen_courtes.cpp … 123,…,345`).
- Les vérificateurs rejettent une clause altérée et une preuve dont on a retiré une indication.

## Le certificat de n = 9 en entier

Huit clauses suffisent. Chaque ligne donne la clause, la matrice (colonnes cⱼ ∈ {1…6}) et ses cinq lignes r₁ … r₅ :

| Clause | Matrice | Lignes r₁ … r₅ |
|---|---|---|
| `-1` | idempotence | f(0…0) = 0 |
| `-5` | `222333111` | 000000000 111111000 000111111 111000111 111000111 |
| `-17` | `322133211` | 000000000 111011100 100111011 011100111 011100111 |
| `9 13 23` | `665533321` | 111100000 000011110 000011101 110000011 001100011 |
| `-9 5 17` | `243331666` | 000000111 111110000 011111000 100001111 110001000 |
| `-11 9 17` | `655523341` | 111100000 000011110 000001111 100010001 011110011 |
| `-13 5 11` | `526665341` | 101111000 010000110 000000111 011110001 110001011 |
| `-23 9 13` | `665543321` | 111100000 000011110 000011101 110000011 001110011 |

La majorité, seule symétrie cyclique aux arités 3, 5 et 7, tombe à n = 9 sur une matrice simple. On prend la colonne 1 une fois, la 2 une fois, la 3 trois fois, la 5 deux fois et la 6 deux fois, soit les colonnes `123335566`. Les cinq lignes ont alors chacune un poids de 4, inférieur à 5 : la majorité vaut 0 sur les cinq.

## Témoins (n = 3, 5, 7)

Le solveur rend la **majorité** MAJ_n. `unicite.py` énumère toutes les fonctions pliées, idempotentes et cycliques : 2 pour n = 3, 8 pour n = 5, 512 pour n = 7. Il recalcule les orbites sans la CNF et teste chaque fonction avec la recherche par lignes de `verifier_temoin.py`. Conclusion : **la majorité est l'unique symétrie cyclique pliée et idempotente** à ces trois arités. `toutes_solutions.py` donne le même décompte à partir de la CNF.

`verifier_temoin.py` vérifie les propriétés sans la CNF ni le solveur. Il parcourt les lignes (r₁ parmi les zéros de f, puis les zéros compatibles, et ainsi de suite), alors que le générateur parcourt les colonnes. Les tables sont dans `temoins/temoin_nN.txt`, une table de vérité avec x₁ en bit de poids fort ; les sorties complètes sont dans `temoins/influences_nN.txt`.

Influences (`influences.py`, fractions exactes). Convention : Inf_i^(p) = P_{x∼μ_p}[f(x) ≠ f(x ⊕ e_i)]. L'influence de Fourier p-biaisée vaut 4p(1−p)·Inf_i^(p), soit (80/81)·Inf_i pour p = 4/9. La fonction étant cyclique, toutes les coordonnées ont la même influence : influence maximale = totale / n.

| n | Uniforme : max | Uniforme : totale | μ_{4/9} : max | μ_{4/9} : totale |
|---|---|---|---|---|
| 3 | 1/2 | 3/2 | 40/81 ≈ 0,4938 | 40/27 ≈ 1,4815 |
| 5 | 3/8 | 15/8 | 800/2187 ≈ 0,3658 | 4000/2187 ≈ 1,8290 |
| 7 | 5/16 | 35/16 | 160000/531441 ≈ 0,3011 | 1120000/531441 ≈ 2,1075 |

Ce sont les valeurs attendues pour la majorité : C(n−1, k)/2ⁿ⁻¹ et C(n−1, k)·(20/81)ᵏ avec k = (n−1)/2.

## Ce que montrent les essais intermédiaires (mesures, non certifiées)

- Les familles à alphabet restreint (matrices à colonnes dans un sous-ensemble de 3 ou 4 colonnes de A) restent satisfiables pour n = 9, 11 et 13 : il faut cinq symboles, comme dans la matrice qui élimine la majorité.
- Les clauses d'au plus 2 littéraux ne suffisent pas pour n = 9 et 11 ; celles d'au plus 3 littéraux suffisent pour n = 9 à 17, et celles d'au plus 4 pour n = 9, 11 et 13.
- Sans les triangles, la combinaison « triangles (2,3,5) et (3,4,5) + matrices de {a₁, a₂, a₃}ⁿ » est satisfiable pour n = 11 et n = 17 ; les dix triplets sont utiles.
- `raffinement.cpp` (abandonné) part d'une formule presque vide et ajoute les clauses des matrices trouvées par recherche locale contre le modèle courant. Il produit de longues clauses de 5 littéraux et des instances difficiles : pour n = 11, 2 041 clauses et 37 s, contre 1,4 s pour la formule complète. Les clauses courtes portent la difficulté ; d'où le choix de la famille T.
- Le premier état de `gen_cnf.cpp` inversait le signe du littéral constant et déclarait à tort des témoins pour n = 5, 7 et 9. Le vérificateur indépendant a refusé ces trois témoins ; l'erreur a été corrigée avant tous les résultats ci-dessus.

## Portée

- Avec la proposition 6 du cycle 82, l'absence aux arités 9, 11, 13, …, 23 s'étend à tous leurs multiples impairs (27, 33, 39, 45, …).
- Les arités impaires non couvertes ont tous leurs diviseurs dans {1, 3, 5, 7} ou au-delà de 23 : 25, 29, 31, 35, 37, 41, 43, 47, 49, …
- Comme le dit la question, une absence à des arités finies ne démontre pas C2.
- Le fait observé est net : de 9 à 23, aucune symétrie cyclique ; chaque absence tient dans un certificat de 8 à 39 clauses de 3 littéraux au plus, tirées de matrices à trois lignes dans une même orbite.

## Fichiers

| Fichier | Rôle |
|---|---|
| `gen_cnf.cpp` | formule complète et table des littéraux (`.map`) |
| `gen_triangles.cpp` | sous-famille T, énumération directe, avec les matrices |
| `gen_courtes.cpp` | toutes les clauses d'au plus L littéraux, par parcours élagué ; option triangles, pour les contrôles croisés |
| `gen_famille.cpp` | familles à alphabet restreint et énumération brute filtrée, pour les contrôles et les essais |
| `raffinement.cpp` | essai abandonné, voir plus haut |
| `decoder.py`, `toutes_solutions.py` | modèle vers table de vérité ; tous les modèles pour n ≤ 7 |
| `verifier_temoin.py`, `unicite.py` | vérification indépendante des témoins ; unicité |
| `influences.py` | influences exactes |
| `verifier_clauses.py` | provenance des clauses d'un certificat |
| `verifier_lrat_y.cpp`, `verifier_lrat_c71.py` | deux vérificateurs LRAT |
| `noyau.py`, `matrices_noyau.cpp`, `extraire_certificat.py` | lecture et réduction des preuves au noyau |
| `executer.sh`, `journal.txt` | chaîne complète et son journal (temps, empreintes) |
| `certificats/`, `temoins/` | certificats d'absence ; témoins et influences |
