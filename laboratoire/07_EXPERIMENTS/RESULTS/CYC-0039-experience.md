# Expérience CYC-0039, 28 novembre 2026

Depuis la racine du dépôt, exécuter `python3 -B laboratoire/07_EXPERIMENTS/rarete_compensation_classes.py`. Python utilise la bibliothèque standard et compile temporairement `laboratoire/07_EXPERIMENTS/couts_quatre_variables.cpp` avec le compilateur C++17 du système. Le relevé intégral est `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0039-classes.txt`. Le rejeu complet, compilation comprise, a pris 2,33 secondes murales (2,20 s utilisateur, 0,10 s système). Les coûts de circuit qui suivent comptent les portes.

## Exhaustivité des tables

Dans un DAG minimal à sortie multivariée, les portes constantes, projections, négations isolées et duplications peuvent être éliminées en recodant les consommateurs. On normalise chaque fil pour qu’il vaille zéro à l’origine, quitte à modifier ses tables consommatrices. Les cinq tables binaires essentielles ainsi orientées sont ET, OU, XOR et les deux différences. La première paire est fixée à (0,1) par permutation et sa table à ET ou XOR par polarisation. L’énumérateur parcourt en ordre topologique toutes les autres paires de fils distincts, partage autorisé. Il rejette un préfixe quand les portes sans consommateur ne peuvent plus être réunies en un seul sommet de sortie avec les portes restantes. Le minimum est transporté sur les orbites par permutation, complémentation des entrées et de la sortie. Le fil primaire positif coûte zéro et sa négation une porte. Le programme traite séparément ces huit tables.

Les minima de coûts 0 à 6 concernent respectivement 6, 64, 456, 2 474, 10 624, 24 184 et 25 008 fonctions. La sentinelle 255 conserve 2 720 tables hors de cette énumération. Pour chacune, le programme vérifie une construction par une porte sur deux fonctions dont les coûts certifiés somment à six. Il exige l’égalité entre l’ensemble des tables ainsi obtenues et celui des sentinelles. Les 65 536 minima sont alors connus et le maximum vaut sept.

## Contrôle à quatre entrées

À n=M=4, p=2, V=13 624 et les 10 624 sources de la couche appartiennent à R. Les 102 classes fortes positives regroupent 5 608 sources, les 12 fortes nulles en regroupent 288, il n’y a aucune forte négative. Les 142 classes faibles portent 4 728 sources. Les masses correspondantes sur V sont 701/1703, 36/1703, 0 et 591/1703. Le nombre d’incidences pondérées avant signe est 17 600, dont 14 048 positives et 3 552 négatives. La perte intérieure vaut 7 104, la perte interclasses zéro. Après division par 8V=108 992, la capacité antérieure des fortes est 275/1703 et le solde exact 164/1703.

## Panel à 49 entrées

Pour chacune des 254 différences extérieures non constantes, le code énumère les 256 positions et leurs huit voisins au rayon local six. Les 60 fortes positives ont 8 704 sources, un solde brut 3 488 et une capacité 5 408. Les 12 négatives ont 1 488 sources, un solde −96 et une capacité 864. Les 182 faibles ont 14 816 sources et une capacité pondérée nulle. Les profils (ρC,N,K,multiplicité) sont (−8,124,72,12), (16,148,64,24), (40,128,40,24), (120,144,312,4), (208,188,208,8). Le minimum de |ρC|/(8N) est 1/124, au-dessus de η. Le relevé donne les identifiants décimaux de toutes les classes fortes.

Pour toute multiplicité µ établie par l’injection de la démonstration, la masse de sources contrôlées est 25 008µ/V49, dont 10 192µ/V49 fortes. Après la division par 8V49, la capacité, la perte intérieure, la variation entre classes, la perte interclasses et le solde sont respectivement 784, 336, 448, 24 et 424, en unités de µ/V49. La largeur gagnée est 1 568µ/V49 si l’on conserve la même erreur sur le reste. Cette erreur est majorée par la capacité des autres classes fortes et par 1−25 008µ/V49. V49 reste inconnu.

Les comptes par couches sont vérifiés directement sur les tables à deux, trois et quatre entrées, puis évalués en arithmétique entière par la récurrence des partitions ordonnées. En autorisant de une à dix-neuf variables dans la première couche du greffon, µ=m′=46 C(45,2) 2^43 Σ_{s=1}^{19} C(43,s)A_{43−s}. La borne V49≥2^50 A49 situe la fraction de sources fortes sous 0,000039943, la fraction complète sous 0,000098007, la perte interclasses sous 0,000000094057 et le gain de demi-largeur sous 0,0000030726. La famille de chaînes simples est comprise dans ce décompte.

## Fonds à exactement deux entrées essentielles sur le triple

Les 256 octets admettent une succession de restrictions qui diminue de un le nombre d’entrées essentielles à chaque étape. Ce nombre est 0, 1, 2 ou 3 pour respectivement 2, 6, 30 ou 218 octets. Les 30 octets à deux entrées essentielles sont tous pairs. Parmi eux, 24 ont six voisins à trois entrées et deux portes, et les six autres en ont zéro. Les incidences certifiées totalisent 144 sur 240. Les 96 incidences restantes sont laissées ouvertes. Ainsi 3f/5≤Z_famille≤f pour f=30L/V, et la contribution est de signe positif. L’amélioration garantie de largeur est 6f/5 sur l’intervalle antérieur par capacités. La masse restante dépend des autres classes.

Les paramètres entiers du peuplement simple sont (a,M−4)=(22,45) et (23,100). Les minorants amplifiés par les chaînes sur 25 et 26 entrées donnent f>2^(−742) et f>2^(−1826). Les bornes de Shannon à partir du maximum sept sur quatre variables imposent au moins sept et huit entrées essentielles de g. En conséquence f ≤ (19/9212)|S_M|/V et f ≤ (2/1105)|S_M|/V. Le relevé donne également les conditions explicites pour la suite asymptotique à c,β fixés. Aucun signe négatif à 52 ni à toute longueur suffisamment grande ne résulte de cette expérience.

Ces résultats portent sur les familles définies et leurs changements d’intervalle. Le coût et le signe du résidu complet aux deux grands repères demeurent ouverts.
