# Audit indépendant de CYC-0026 — 28 novembre 2026

**Verdict favorable au niveau 3.** Dans le graphe de glace Ih du laboratoire, K = 8 et n₀ = 4 répondent à l’énoncé gelé. La même région et les mêmes flèches passent au quotient pour chaque période paire n ≥ 4. En période quatre, le masque produit est de plus minimal pour l’inclusion.

Source — OK. La preuve est autonome à partir de la liste des voisins de A dans l’énoncé. Le résultat de période deux sert à identifier la quatrième coupe initiale. La construction et son obstruction sont indépendantes du dénombrement historique des 112 masques.

Logique — OK. Les trois chemins u–B₀(q)–A₁(q)–v ont en commun leurs deux extrémités. Les trois positions q sont distinctes. Aux étages 0 et 1, seuls u et v respectivement peuvent former les arêtes horizontales internes. Entre ces étages, les trois arêtes verticales internes conservent q. Les autres voisines verticales des pôles sont aux étages −1 et 2. Cela donne 9 arêtes internes sur 8 sommets et 4 × 8 − 2 × 9 = 14 arêtes de bord. Les 8 sorties prescrites laissent 6 arêtes libres. Le flux sortant net vaut au moins 2, alors que la somme des divergences sur R impose zéro. Les 16 extrémités des lectures sont distinctes et la règle locale reste au point fixe dès la prescription.

Hypothèses — OK. Les coordonnées sont prises modulo n dans les trois directions, les sommets portent le type A ou B et la parité de k commande le décalage. Le voisinage fermé de la région dans le réseau entier tient dans [0,2] × [0,2] × [−1,2] avec les deux types. Ses amplitudes 2, 2 et 3 sont inférieures à n dès 4. La projection y est injective, et les voisins se projettent sur tous les voisins du quotient puisque n est pair. Cette justification conserve toutes les incidences et les distinctions au seuil, et démontre l’uniformité au-delà des périodes énumérées.

Contre-exemple — OK. Les objections sur le signe de la liaison décalée en couche paire et sur les identifications au seuil ont été éprouvées en reconstruisant le graphe à partir de B. En période 4, les trois voisins horizontaux de B s’obtiennent avec le décalage opposé à celui de A et son voisin vertical se situe à l’étage supérieur. Le masque, les couples orientés et les huit retraits ont alors été contrôlés indépendamment, comme détaillé ci-dessous.

Formalisation — OK. La formalisation mathématique établit l’injectivité locale et les incréments de la quatrième coordonnée. Le niveau 3 repose sur cette preuve en langage mathématique et sa revue. Aucune validation de cette proposition générale par le noyau Lean n’est revendiquée.

Correspondance — OK. Les quantificateurs vérifiés sont « il existe K et n₀, pour tout n pair ≥ n₀, il existe une prescription ». L’affectation permettant de compenser le flux peut être choisie pour chaque tranche examinée isolément. Le blocage concerne toute orientation globale obéissant à la règle des deux entrées et deux sorties. La borne de huit, l’irréductibilité de ce témoin en période quatre et la valeur minimale parmi tous les témoins sont trois questions différentes. La dernière reste ouverte à n = 4 dans ce cycle. Ce résultat porte sur le sous-problème de glace spécifié.

## Vérification des deux variantes de quatrième coupe

Pour h = (x + y + k + s) modulo 2, les décalages horizontaux et les verticales conservent h. Les n³ intracellulaires changent h. Pour j = x + y + ((k + s) modulo 2) modulo n, les incréments depuis A sont −d, 0, 0 et 0 sur l’intracellulaire, les décalées en x et y, puis la verticale. La réduction modulo deux de j est h, y compris à la couture du tore. Toute fibre de j comporte 2n² sites, chacun ayant une seule arête de bord. Le même comptage vaut pour chaque fibre de x, y et k.

Les transitions forcées sont deux fois 1 vers 2 pour x, aucune pour y, 0 vers n−1 et 1 vers 2 pour k, quatre fois 2 vers 1 pour j, et quatre fois du côté pair au côté impair pour h. Les sorties et entrées déjà imposées restent chacune sous le demi-bord. Comme la taille des bords est paire, cela équivaut à l’existence d’un remplissage équilibré sur chaque bord. Le brut comptabilise le côté impair de h et rapporte donc quatre entrées. La démonstration donne quatre sorties sur le côté pair. Ces conventions concordent.

## Rejeu et contrôles indépendants

La commande `python3 -B experiences/glace_motif_transportable.py` a produit exactement les 8 082 octets du fichier brut `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0026-glace.json`, de SHA-256 `0a9885e42b494ca577c7fb331045e23babf815238200ebe23b8321caa182ac74`. Le programme de campagne contrôle les neuf arêtes internes, les extrémités des lectures, la fermeture inchangée, les bilans par niveau et la réponse du flot. Pour chaque retrait à n = 4, son vérificateur contrôle la longueur du témoin, les bits imposés, les valeurs binaires et les deux entrées par site.

En parallèle du rejeu, un recalcul indépendant du générateur et du solveur du projet a énuméré les incidences en partant des sites B pour n = 4, 6, 8, 10, 12, 16 et 18. Il a vérifié la taille de la région, les neuf paires internes, le bord (8 sortantes, 0 entrante, 6 libres), les seize extrémités, les tailles et les directions de chaque bilan de x, y, k, j et h. Les résultats concordent avec chaque ligne du brut aux cinq périodes qui y figurent. Pour la période quatre, les liaisons libres du bord sont 9, 34, 38, 69, 82, 86. La table donne les liaisons prescrites, le bit qui sélectionne leur tête dans le couple (A,B), et le sens de leurs flèches.

| Liaison | Bit | Départ | Arrivée |
|---|---|---|---|
| 4 | 0 | 3 | 2 |
| 16 | 0 | 9 | 8 |
| 23 | 1 | 10 | 107 |
| 25 | 0 | 11 | 12 |
| 68 | 1 | 34 | 35 |
| 80 | 1 | 40 | 41 |
| 85 | 1 | 42 | 45 |
| 151 | 0 | 43 | 74 |

Un second calcul à n = 4 a traité le prolongement comme un couplage biparti. À gauche figurent les 256 liaisons, à droite les deux places d’entrée de chacun des 128 sites. Chaque liaison rejoint les places de ses têtes autorisées, et une recherche de chemins alternants construit un couplage de taille maximale. Le masque complet ne donne aucun couplage parfait. Chaque retrait, pris successivement dans l’ordre de la table, fournit un couplage parfait. Les 256 orientations ont été relues dans chacun des huit cas, en contrôlant les 7 lectures restantes et les 2 entrées de chaque site. La liaison libérée prend respectivement le bit 1, 1, 0, 1, 0, 0, 0, 1. Ainsi, tout sous-ensemble strict de ce masque admet un prolongement à n = 4.
