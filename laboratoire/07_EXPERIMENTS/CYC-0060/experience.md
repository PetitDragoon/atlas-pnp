# Compter depuis un fichier anonyme

Le témoin publié du cycle 35 décrit vingt règles sur 44 lampes. Nous avons écrit sa conjonction complète de 108 clauses, puis appliqué une permutation des 44 noms, une permutation des clauses et une permutation des littéraux de chacune. Le DIMACS ne contient que son en-tête et des clauses. Sa distribution est déterminée par la graine 2935 du banc. Le programme prend ce seul fichier comme argument. [Témoin mélangé](temoin-44.cnf) · [Source du témoin](../../../fiches/2026-11-28-quatre-regles-et-deux-lampes-communes.md)

Depuis la racine du projet :

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0060/compter.py laboratoire/07_EXPERIMENTS/CYC-0060/temoin-44.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0060/compter.py --une-exception laboratoire/07_EXPERIMENTS/CYC-0060/perte_par_suppression-7.cnf
python3 -B laboratoire/07_EXPERIMENTS/CYC-0060/essai.py
```

Le premier appel retrouve 44 supports uniformes opposés, un cycle couvrant et le centre positif **10, 15** dans cette numérotation. Il retrouve les vingt clauses restantes. Les trois termes sont **1 568 397 606 − 350 704 367 + 4 = 1 217 693 243**. Le certificat JSON donne l’ordre, les vingt clauses et le détail des transferts. Une relecture séparée du fichier reconstruit toutes les clauses à partir de l’ordre et du résidu, puis vérifie leur égalité avec l’entrée normalisée. Le fichier a pour SHA-256 `d8aa912f6472d2d0b70ce3803f84ad505397b19d5331ce0f026af4872b1517de`. [Mesures et certificat](mesures.json) · [Compteur](compter.py)

## Comparaison exhaustive sur cinq lampes

Le cercle fixé a dix clauses, parmi les 80 clauses ternaires propres possibles. On a complété le cercle par tous les ensembles de zéro, une ou deux clauses prises parmi les 70 autres. Les **2 486 fichiers** ainsi obtenus ont tous été brouillés et relus. Un oracle considère les **12 ordres circulaires non orientés** possibles et teste l’existence d’un cercle dont le reste a une paire signée commune. Un second évalue la conjonction sur les **32 affectations** de chaque fichier. Le programme et les deux oracles concordent sur **531 décompositions acceptées et leurs comptes**, ainsi que **1 955 refus de décomposition**. Les refus ne produisent aucun compte. [Banc reproductible](essai.py)

## Modification d’une règle

Sur le cercle naturel de sept lampes, garder la règle `(1,2,−3)` et faire varier une deuxième règle. Chaque ligne a été comparée aux 128 affectations de la conjonction complète sous trois brouillages. Les noms du tableau sont ceux de la construction avant permutation.

| Deuxième règle | Certificat strict | Compte par énumération | Avec une exception autorisée |
|---|---|---:|---:|
| `(1,2,−4)` | Paire `(1,2)` | 24 | 24 |
| `(1,−3,−4)` | Nouvelle paire `(1,−3)` | 24 | 24 |
| `(1,5,−4)` | Intersection réduite à `1` | 21 | 21 |
| `(1,−4)` | Clause binaire dans le résidu | 20 | 20 |

Les deux dernières lignes sont refusées en mode strict. La seconde commande ci-dessus rejoue la suppression littérale. La différence de deux comptages conditionnés inclut la clause dissidente. [Suppression](perte_par_suppression-7.cnf) · [Remplacement](perte_par_remplacement-7.cnf)

Le banc teste également une clause absorbée dans les fenêtres (24 modèles), deux exigences opposées sur un troisième littéral (20), une tautologie et des doublons. Deux clauses uniformes opposées sur le support extérieur `{1,3,5}` produisent huit supports candidats sur sept sommets : ce fichier a 22 modèles et les deux modes refusent sa décomposition. Trois règles dont les paires ne couvrent pas le reste à une exception près donnent également un refus en mode étendu, pour une formule à 18 modèles. [Résultats](mesures.json)

## Taille croissante

| Lampes | Clauses supplémentaires distinctes | Supports opposés trouvés | Transferts exécutés | Bits de la réponse |
|---:|---:|---:|---:|---:|
| 12 | 4 | 12 | 3 | 9 |
| 44 | 20 | 44 | 3 | 31 |
| 164 | 80 | 164 | 3 | 114 |
| 644 | 320 | 644 | 3 | 447 |

Le nombre de branches de recherche sur les supports est nul par construction. La preuve de complexité couvre toute taille, y compris d’autres signes pour le centre et des règles sur les supports des fenêtres. [Théorème et coût binaire](../../05_PROOFS/DRAFTS/CYC-0060.md)
