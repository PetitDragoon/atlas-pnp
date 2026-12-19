# Recherche de petites décompositions

Les décompositions arborescentes contrôlent les informations qui peuvent traverser une coupure. Bodlaender, Drange, Dregi, Fomin, Lokshtanov et Pilipczuk donnent, pour un graphe et un entier k, un algorithme en temps O(c^k n) qui retourne une décomposition de largeur au plus 5k+4 ou certifie que la largeur est supérieure à k. Prendre k logarithmique rend ce temps polynomial. Cette alternative ne certifie pas la faible largeur de tous les graphes. [Article des auteurs](https://arxiv.org/abs/1304.6321)

Le travail de Gogate et Dechter distingue les ordres gloutons qui donnent une borne supérieure vérifiable et les méthodes de recherche qui certifient l’optimum. Le cycle peut employer un ordre construit à partir du graphe primal et vérifier sa largeur avant de calculer les supports. [Article des auteurs](https://ics.uci.edu/~dechter/courses/ComputingTreeWidth.pdf)

La résolution binaire fournit un autre format même quand la largeur structurelle est grande. Le précédent compteur avait une disposition logarithmique si le calendrier du générateur était fourni. [Deux résultats de CYC-0004](../../08_DECISIONS/SESSION_REPORTS/CYC-0004.md)
