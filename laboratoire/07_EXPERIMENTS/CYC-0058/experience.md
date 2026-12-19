# CYC-0058 · Comparaison des décisions sur les mêmes feuilles

Trois fichiers DIMACS ont respectivement 0, 1 et 18 solutions. Pour chacun, les trois décideurs reçoivent le même ordre des clauses, la même longueur $P$ et le même préfixe initial $A_0$. Les vérifications portent sur les 60 tours effectivement exécutés. [Entrée NON](non.cnf) · [Entrée unique de CYC-0057](../CYC-0057/unique.cnf) · [Entrée multiple](multiple.cnf)

| Feuille | Interface | Masques admissibles | Minimum CYC-0057 à 3/4, tours / appels | Minimum au taux commun, tours / appels | Sélection, tours / appels | Première divergence des masques au taux commun |
|---|---|---:|---:|---:|---:|---|
| NON | Dense | 64 | 2 / 128 | 2 / 128 | 2 / 20 | Tour 2 |
| NON | Calibrée | 42 | 2 / 84 | 2 / 84 | 2 / 38 | Aucune |
| Unique | Dense | 16 | 8 / 128 | 4 / 64 | 4 / 24 | Tour 1 |
| Unique | Calibrée | 11 | 8 / 88 | 6 / 66 | 6 / 54 | Tour 2 |
| Multiple | Dense | 64 | 3 / 192 | 1 / 64 | 1 / 10 | Aucune |
| Multiple | Calibrée | 42 | 3 / 126 | 2 / 84 | 2 / 38 | Tour 1 |
| **Total** | | | **26 / 746** | **17 / 490** | **17 / 184** | **4 sur 6** |

Sur ces six parcours, le changement de taux seul fait passer de 746 à 490 appels de comparaison. À taux commun, la sélection emploie 306 appels de moins, soit 62,4 %. Les 184 appels se décomposent en 102 requêtes de couverture, 48 requêtes de parité avec suffixe imposé et 34 scores de candidats complets. Le premier coefficient vaut systématiquement 1. Les 34 scores correspondent aux deux choix du dernier bit de chacun des 17 tours. Le score retenu donne déjà $U$, donc aucun recompte du préfixe ne figure au bilan. [Archive par tour](mesures.json)

Dans la branche dense, $P=20000B^2(\operatorname{bit\_length}m)^2$ provient de la formule publiée, avec pour $B$ le maximum des nombres d'occurrences sur la feuille. Il vaut 720 000 sur les feuilles NON et unique, et 6 480 000 sur la feuille multiple. Le préfixe expérimental vide a distance 1 et satisfait $1\ge m/P$. La sélection fixe ainsi tous les indices sans requête de couverture, et le taux commun est $1/2$. Dans la branche calibrée, on prend $P=m/2$ et pour $A_0$ une ligne de $m$ uns. La distance de son noyau vaut 2, contrôlée aussi par l'énumération de tous les mots non nuls. Cette branche exerce la sélection des indices, avec le taux certifié $11/16$. Le nombre de listes ordonnées de référence serait $(2m)^P$ par tour. Les expériences d’énumération fusionnent toutes les répétitions de masques.

## Arrêts et trajectoires

Les deux références énumèrent, en ordre numérique, tous les masques de poids au plus $P$ et conservent le premier minimiseur. Les trois méthodes s'arrêtent après un tour dès que $U=0$ (NON) ou $U>\lfloor2^n r^j\rfloor$ (OUI), avec leur propre taux $r$. Chaque méthode garde son propre préfixe au tour suivant. L'oracle fournit les comptes entiers au premier tour. Ensuite il fournit les résidus à $\operatorname{bit\_length}(U_{\rm précédent})$ bits, qui sont déjà les entiers cherchés. La vérification de ce décodage vaut également pour les requêtes auxiliaires, dont les affectations satisfont le préfixe. Les nombres d'appels du premier tour, puis des autres tours, sont 239 et 507 pour CYC-0057, 239 et 251 pour le minimum au taux commun, 73 et 111 pour la sélection.

Sur la feuille unique dense, la sélection garde successivement les masques 1, 13, 1, 1 et les scores 4, 1, 1, 1. L'énumération au même taux garde 3, 8, 0, 0 et les scores 2, 1, 1, 1. Le compte externe est 1. Dès le deuxième tour, les deux préfixes ont éliminé tous les faux survivants, mais il faut attendre le quatrième pour que le budget permette de conclure. Sur la feuille multiple calibrée, la sélection choisit d'abord le masque 36, de score 19, tandis que l'énumération choisit le masque 11, de score 18. Sur la feuille multiple dense, les deux méthodes au taux $1/2$ gardent le masque 11 de score 20. Il reste deux faux survivants lorsqu'elles rendent OUI, car le budget est alors 16.

## Portée et reproduction

Le premier dénombrement utilise les colonnes de vérité compactées du cycle précédent. Pour chaque préfixe retenu, un second parcours repart des clauses DIMACS, évalue chaque littéral sur chaque tuple booléen et somme les parités de ses violations pour toutes les lignes. Il vérifie le score retenu, le verdict, $D_{j+1}\le r D_j$ et le budget entier. Les nombres $C$ et $D$ de ce second parcours sont utilisés uniquement dans les assertions et le relevé. Chaque verdict vient de $U$ et du budget. [Programme](mesures.py) · [Sélecteur](selection.py)

Les entrées ont trois ou cinq variables et relèvent normalement du repli exhaustif de la décision entière. Le banc appelle explicitement l'interface par feuille, sans reconstruire le code initial publié, le découpage ou l'interpolation rationnelle. Les chiffres mesurent des appels à l'interface de comptage. Les opérations internes du compteur asymptotique et les temps binaires sur de grandes entrées restent hors mesure.

Deux contrôles supplémentaires exercent le cas d'un seul indice choisi. À chaque tour la branche dense utilise un score complet et la branche calibrée sur deux clauses utilise deux requêtes de couverture et un score complet. Ces deux contrôles sont comptabilisés séparément des six parcours du tableau.

Cette commande lancée depuis la racine du projet rejoue les calculs et vérifie qu'ils reproduisent l'archive octet pour octet.

~~~sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0058/mesures.py
~~~
