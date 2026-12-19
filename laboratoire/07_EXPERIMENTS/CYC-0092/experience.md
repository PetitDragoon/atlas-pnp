# CYC-0092 · Contrôles de la projection et des entiers

Commande à la racine du carnet : `python3 -B laboratoire/07_EXPERIMENTS/CYC-0092/comparer.py`. Aucune dépendance externe.

1. Tous les graphes étiquetés sur 2 à 5 sommets passent par le remplissage. Pour chaque graphe, on ajoute entre 0 et 3 sommets en essayant chaque répartition entre sommets joints au graphe et sommets isolés. Un calcul sur les listes d'adjacence de chaque graphe reconstruit sa clique maximale. Pour chaque seuil de départ entre 2 et le nombre de sommets, les **43 060 verdicts** coïncident avec ceux des graphes transformés. Les seuils 0 et 1, où la décision est constante, sont hors des cas utilisés.
2. Dans L-clb-477, prendre d=3, g=2, e=260, q=2^260 et q′=2^521−1. Le programme contrôle la primalité de 521 par division et applique le test de Lucas–Lehmer à q′. Il retrouve ℓ=348, k=188 862 386, T=1 038 et toutes les hypothèses numériques de L-clb-470. Le logarithme entier du membre de gauche de la borne brute (avant la soustraction de 2T+3) vaut 62 876.
3. La demi-clique commune est sur w=2qq′ sommets et demande w/2 sommets. On conserve les 1 038 NON. Le logarithme entier de w vaut 781. Les constantes asymptotiques de Kardeş n'ont servi à aucun verdict sur cet exemple fini.
4. Pour w=2^L, L=2^24, q=L^8, ℓ=L et k=4L³, le postulat de Bertrand garantit un premier entre w/(4q) et w/(2q). Tous les premiers de cet intervalle donnent la même base entière 28 et le même budget 33 554 042. L'écart à 2L est 390. Ici le calcul utilise l'intervalle de primalité sans construire le graphe ni écrire son nombre d'arêtes.

Ce contrôle vérifie la transformation et l'arithmétique. Le nombre minimal de portes sur ce graphe provient du lemme externe. L'extension à toutes les grandes tailles repose sur la preuve du cycle.

Les contenus des deux sources Lean ont été relus à la version publique `7a4fb02900ae5e5231d457ccf053708516c4a6b6`. Leurs empreintes SHA-256 sont `f433e7afc2452ff0b2075fbaa5e7bd8405b17c580b306eef156b0968445c630b` pour 470 et `9d1ac4f5c163c704c3325aa0b5632e83d92069dcb9e1064ab7e1af579a59d0f7` pour 477. La recompilation des sources externes ne faisait pas partie de cette expérience.
