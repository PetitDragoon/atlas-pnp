# CYC-0065 · Arbres de partition et de recouvrement

Le 28 novembre 2026, le même branchement déterministe a traité six formules dans les deux variantes. Sur le plus grand témoin NON, chaque variante a construit 249 nœuds et rejeté ses 125 feuilles. Sur un autre témoin NON, retirer la garde a fait passer l’arbre de cinq à sept nœuds.

## Rejeu

Depuis la racine du projet, la commande suivante écrit les mesures JSON sur la sortie standard. Le fichier `mesures.json` conserve le relevé original.

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0065/recouvrement.py
```

Le programme normalise chaque formule par suppression des tautologies, doublons et sur-clauses. Il conserve les unités et les variables déclarées. Le seuil vaut $M^{c-|H|}$. Il choisit la plus petite largeur $c$, puis le plus grand cœur $H$. Les égalités restantes sont départagées par la liste triée des indices de variables et de leur signe, le signe positif précédant le négatif. Aucun verdict intermédiaire ne coupe le parcours. Les petits $M$ imposés testent la règle de branchement à seuil fixé. Le calibrage asymptotique de $M$ en fonction de σ est une opération distincte.

## Graphes bipartis

Chaque arête $(u,v)$ d’une copie de $K_{M,M}$ donne la clause positive $u∨v$. Les indices du premier côté précèdent ceux du second côté. Dans la version NON on ajoute, sur trois variables indépendantes, les huit clauses ternaires signées. Chacune exclut une des huit restrictions. Pour $M≥3$, dans ce noyau un littéral figure dans quatre triples, sous le seuil $M²$, et deux littéraux dans deux triples au plus, sous le seuil $M$. Le noyau reste présent dans chaque feuille.

Sur le premier bloc, le cœur choisi est son premier sommet gauche. Le fils des pétales impose toutes les variables du côté droit et termine le bloc. Le fils du cœur supprime une ligne, laissant chacun des sommets gauches restants de degré $M$ et les sommets droits de degré inférieur à $M$. Le départage traite ces sommets gauches dans l’ordre. Le bloc a donc exactement $M+1$ sorties. Les gardes du fils droit portent sur un bloc terminé. L’indépendance des $t$ blocs donne exactement $(M+1)^t$ feuilles et $2(M+1)^t-1$ nœuds dans les deux variantes. Il s’agit d’un dénombrement de ces arbres. Le noyau lui-même fournit un certificat NON court à un algorithme libre de le rechercher avant le découpage.

## Témoin de changement d’arbre

Les clauses sont $(x∨a_i)$ et $(¬x∨b∨d_i)$ pour $1≤i≤M$. Les variables sont indexées dans l’ordre $x,a_1,…,a_M,b,d_1,…,d_M$. La priorité choisit le cœur $x$ des binaires. Dans le fils des pétales, la garde $¬x$ de la partition absorbe tous les triples. Dans le recouvrement, ils sont encore présents et imposent un second découpage sur le cœur $¬x∨b$. Le fils gauche initial doit aussi découper ces triples dans les deux variantes. Les arbres ont respectivement trois et quatre feuilles, avec ou sans le noyau NON. L’étoile seule conserve les trois clauses $x∨a_i$ à $M=3$.

## Mesures

Dans chaque paire, la partition figure à gauche et le recouvrement à droite. Les nombres de modèles distincts sont identiques dans les deux variantes. La colonne « communs » donne le nombre d’affectations appartenant à plusieurs feuilles du recouvrement.

| Entrée | Variables | Clauses | Feuilles | Nœuds | Feuilles rejetées | Modèles distincts | Communs | Somme des comptes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Étoile, $M=3$ | 4 | 3 | 2 / 2 | 3 / 3 | 0 / 0 | 9 | 1 | 9 / 10 |
| Témoin, $M=3$ | 8 | 6 | 3 / 4 | 5 / 7 | 0 / 0 | 88 | 18 | 88 / 108 |
| Témoin et noyau, $M=3$ | 11 | 14 | 3 / 4 | 5 / 7 | 3 / 4 | 0 | 0 | 0 / 0 |
| Un bloc, $M=3$ | 6 | 9 | 4 / 4 | 7 / 7 | 0 / 0 | 15 | 4 | 15 / 22 |
| Deux blocs et noyau, $M=3$ | 15 | 26 | 16 / 16 | 31 / 31 | 16 / 16 | 0 | 0 | 0 / 0 |
| Trois blocs et noyau, $M=4$ | 27 | 56 | 125 / 125 | 249 / 249 | 125 / 125 | 0 | 0 | 0 / 0 |

Pour les cinq premières entrées, un masque binaire représente le cube entier, avec une position par affectation. Chaque clause est évaluée par des OU et chaque formule par des ET. Ce calcul indépendant vérifie l’égalité entre le masque du parent et l’union de ceux des enfants à chaque bifurcation, puis entre la formule brute initiale et l’union des feuilles. Toutes les intersections sœurs de la partition sont vides. Le maximum d’occurrences par variable, mesuré dans les feuilles, vaut respectivement 1, 2, 8, 1, 8 et 8 dans les deux variantes, en dessous du plafond $2(1+M+M²)$.

Sur les 27 variables, chaque arbre a effectivement vérifié la présence des huit clauses dans chacune de ses 125 feuilles, puis rejeté les huit restrictions correspondantes. Cela fait 1 000 vérifications d’appartenance et 1 000 restrictions rejetées par arbre. La recherche d’une clause violée a exécuté 4 500 tests, au maximum 36 par feuille. Le comptage des cœurs a effectué 15 328 incréments de degré dans chaque arbre. Sur les deux blocs avec noyau, les 32 768 affectations sont représentées simultanément. L’évaluation des feuilles a utilisé 800 / 752 opérations logiques sur les masques, au maximum 56 / 52 par feuille, et le comptage des cœurs 1 722 / 1 722 incréments. Pour le petit témoin NON, ces valeurs sont 119 / 162 opérations, au maximum 42 / 44 par feuille, et 284 / 400 incréments.

Ces unités décrivent les opérations du banc. Les coûts de normalisation, des structures Python et de construction des masques ne sont pas chronométrés séparément. Le prix asymptotique en opérations binaires des deux évaluateurs aval du manuscrit relève de leur analyse théorique. Les mesures montrent une économie locale de gardes, un cas où le recouvrement augmente le travail jusqu’au verdict NON, et une famille dont le nombre de feuilles reste identique à seuil égal.
