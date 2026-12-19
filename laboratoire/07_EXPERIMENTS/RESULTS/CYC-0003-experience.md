# Expérience de CYC-0003 · 27 novembre 2026

Depuis la racine du projet, la commande suivante régénère les résultats sur la sortie standard en Python 3.10 ou ultérieur.

```sh
python3 -B laboratoire/07_EXPERIMENTS/clique_privee.py
```

| n | Clauses | Largeur minimale calculée | Affectations satisfaisantes par énumération | Côtés de coupure testés | Clés positives vérifiées |
|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 2 | 45 | 6 | 24 |
| 4 | 6 | 3 | 545 | 62 | 592 |
| 5 | 10 | 4 | 12 625 | 1 022 | 23 664 |
| 6 | 15 | 4 | 564 929 | — | — |

**Tous les arbres aux tailles testées.** En représentant chaque clause par le masque de ses trois variables, on calcule directement le nombre b(S) de variables présentes dans S et son complément global. Pour un singleton, d(S) = b(S). Pour toute partie d’au moins deux clauses, d(S) est le maximum de b(S) et du minimum, sur les bipartitions de S en deux fils non vides, du plus grand de leurs deux d. La racine a b = 0. Toute bipartition de feuilles peut être réalisée en reliant deux sous-arbres, et chaque arbre fournit cette bipartition à sa racine. L’induction justifie donc le minimum calculé sur tous les arbres. Le programme calcule d(S) pour chaque S sans utiliser la valeur théorique de la clique.

**Support et multiplicité.** À n ≤ 5, chaque partie propre non vide des clauses est examinée, son complément comptant aussi comme côté. Sur le support local, le programme énumère chaque affectation binaire et évalue les disjonctions. Il compare le nombre de clés atteintes à 2^b(S). Sur le triangle, les clés dans l’ordre 00, 10, 01, 11 donnent les vecteurs (1,2,2,2) et (5,6,6,8) pour une feuille et son complément. Leur produit scalaire donne 45. Le contrôle négatif retire le littéral privé de la feuille, ce qui fait disparaître la clé 00 pour la même frontière de deux sommets.

**Comptage global.** Une seconde comparaison évalue l’expression par coefficients binomiaux et l’énumération exhaustive des 2^(n+m) affectations jusqu’à n = 6 inclus. Les huit valeurs (quatre de chaque méthode) figurent dans la sortie. Ces contrôles finis éprouvent la dérivation, dont la portée sur tout n dépend de la preuve mathématique. [Programme](../clique_privee.py) · [Sortie de référence](CYC-0003-clique.json)
