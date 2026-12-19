# Expérience CYC-0048 du 28 novembre 2026

Le programme `laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py` se rejoue depuis la racine avec `python3 -B laboratoire/07_EXPERIMENTS/ecarts_degres_residu.py`. Il réutilise l’énumérateur C++17 de CYC-0039, les exclusions de CYC-0034, la décomposition XOR et les arbres de CYC-0041 ainsi que la récurrence de CYC-0043 sur les têtes admises. Les deux exécutions de la version finale ont pris 3,13 et 3,08 secondes murales, compilation comprise. La comparaison octet par octet avec `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0048-ecarts.txt` a réussi. Empreinte SHA-256 du programme `f76d1b8e4d69dadc6a7a4c090e7d53a21f3d8b4da8922d5894dc4a5b03f88590`. Empreinte du relevé `ce6a5f50477766ed8c7277e92afb10e150bfca7a8ad0bdfa63d482e9e86afac8`.

## Coûts exacts et histogrammes

Les 65 536 tables à quatre entrées sont recalculées. Pour un octet de différence h, on mesure la taille de chaque noyau b ⊕ wh et les huit basculements vers la couche exacte suivante. Les positions extérieures au masque reçoivent le degré zéro, quelle que soit leur taille. Chaque prix libre est calculé par tri et retrouvé avec les huit seuils par parité. Le prix T parcourt les 128 translations impaires. La capacité K est retrouvée par tri de toute la classe et par cumul des niveaux. L’identité K−W = 2Σ min(pₜ,qₜ,128−pₜ,128−qₜ) est contrôlée pour chaque masque mesuré.

| Quadratiques de h | Nombre de h | Sources N | Solde C | Capacité K | Prix libre W | Translation T |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 12 | 72 | 0 | 0 | 0 | 0 |
| 2 | 12 | 124 | −8 | 72 | 8 | 40 |
| 2 | 24 | 148 | 16 | 64 | 16 | 32 |
| 3 | 4 | 112 | 0 | 0 | 0 | 0 |
| 3 | 4 | 144 | 120 | 312 | 120 | 168 |
| 3 | 8 | 188 | 208 | 208 | 208 | 208 |

Le relevé fournit tous les h et les deux histogrammes des neuf degrés pour chaque profil. Pour h=23, la capacité 208 est atteinte par le solde réel. Pour h=27 et h=111, le tri économise respectivement 16 et 32 unités par rapport à la meilleure translation. Le transport (43+s(b⊕wh)) à 49 variables, l’appartenance à R et le décodage des copies utilisent la démonstration structurelle. Le coût minimal des noyaux est établi par énumération. Pour chaque h, la partie de l’ANF de degré ≥4 du bloc de 17 variables est calculée symboliquement. Parmi ses 680 triples internes, 15 ont une dérivée constante lorsque h a deux quadratiques, un seul lorsque h en a trois. L’addition d’un octet quelconque sur I préserve ce compte puisque le degré de l’octet est au plus trois.

## Gains sur la population complète

Les 48 classes fortes comptent 7 120 sources par copie et les 16 classes de capacité nulle en comptent 1 312. Après multiplication par λ=L/V, les prix par capacité, translation et tri valent respectivement 664λ, 448λ, 328λ. Le solde signé vaut 304λ. La baisse du prix libre total garantie par comparaison à la capacité historique est donc 336λ sur l’intégralité du reste. En replaçant le solde du panel au centre, le centre gagne 304λ et le rayon historique diminue de 664λ. La borne gauche augmente de 968λ et la borne droite diminue de 360λ à budgets identiques ailleurs. Le traitement des faibles ou des exclus demeure celui de l’intervalle respectif.

Le nombre d’arbres admis à 30 variables est 707173340451261419106233350541177186165516. Le relevé publie L, la minoration d’intérieur L₀ et la majoration de volume U en entiers. La division exacte, arrondie vers l’extérieur, donne 1,76534·10⁻¹²¹ ≤ λ ≤ 1,47074·10⁻³⁰. La population totale représente au plus 1,24012·10⁻²⁶ de V, le gain 336λ au plus 4,94166·10⁻²⁸. Le quotient L₀/U dépasse 1,20031·10⁻⁹¹ et 2⁻³⁰³. Les coefficients de population du secteur à d=1 sont 1/392 à 49 et 1/442 à 52.

La vérification sur deux populations permutativement stables utilise toutes les tables obtenues comme XOR de deux monômes dont les ensembles manquants sont disjoints de taille d. Elle calcule la dérivée triple par restrictions pour chaque table et chaque triple, et compare à l’intersection avec les deux ensembles manquants. À n=7,d=1, 3 des 21 tables sont dans le secteur au triple fixé, atteignant le coefficient 1/7. À n=8,d=2, 75 des 210 tables donnent 5/14, sous la borne 3/7. Ces deux contrôles portent sur la symétrie de population et l’ANF, sans hypothèse de taille minimale de ces tables.

## Contrôle intégral à quatre entrées

Pour n=M=4,p=2 et I=(0,1,2), V=13 624 et R contient les 10 624 sources de la couche. Le dénominateur commun des quatre dernières colonnes est 8V=108 992.

| Masque à filtre fort initial | N | C | K | W | T |
|---|---:|---:|---:|---:|---:|
| R | 5 896 | 10 496 | 17 600 | 10 928 | 12 944 |
| Réparties ou une fictive | 312 | 1 440 | 1 440 | 1 440 | 1 440 |
| Triple dans un bloc commun | 5 584 | 9 056 | 16 160 | 9 776 | 12 176 |

La contribution positive P_D vaut 45/3406. Le solde commun vaut 283/3406 et son prix libre 47/524. Le filtre initial reste celui de R pour les deux sous-masques. Les 4 728 sources faibles sont toutes dans le masque commun et ont des sommes pondérées C, K, W, T nulles. Les mêmes numérateurs couvrent donc le passage entier. Le prix libre calculé sans découpage vaut 10 928/(8V), alors que la somme des deux prix recalculés après découpage vaut 11 216/(8V). Seuls les numérateurs signés s’additionnent par partition.

## Témoins adverses

Sur 256 corrections de la fonction quadratique de la confrontation à trois pivots et six variables extérieures, les tables réelles restent connexes, sans contrôle et de poids égal à la parité signée de la correction. Si l’on impose les couches du damier, ses arêtes donnent C=±1024 et W=T=K=1024. Aucune énumération de coûts minimaux ne justifie ces couleurs. La saturation réelle C=K=208 du noyau h=23 n’implique aucune saturation de la borne de population 8N.

Les dérivées de Pₛ, produit de OU disjoints, sont mesurées sur les tables complètes de s=4,6,8,10. Si le triple atteint u paires, sa minorité exacte vaut 2⁻⁽²ᵘ⁻³⁾(3/4)^(s/2−u). À s=46, les 1 012 triples touchant deux paires donnent 10460353203/2⁴³ et les 14 168 triples touchant trois paires donnent 3486784401/2⁴³. Ils représentent ensemble 15 180/18 424 = 3 795/4 606 des triples à 49. L’extension à 46 utilise le produit exact des facteurs de dérivée. La masse de telles fonctions dans V, leurs degrés adjacents et le prix du complément du secteur au calendrier restent ouverts.
