# Exploration B · CYC-0077 · Invariants de la fibre étiquetée

## Objectif

Chercher une séparation valable pour tous les cycles cachés dirigés de longueur au plus douze. Deux tests portent respectivement sur les sommes de poids de liaison dans un groupe abélien quelconque et sur toutes les fonctions, éventuellement non linéaires, de l’état local de deux sites fixés.

## Résultats connus

Le réseau possède 432 sites et 864 liaisons. P oriente les types 0 et 1 de A vers B. CYC-0053 montre qu’aucun cycle dirigé de P n’a moins de douze liaisons. CYC-0075 certifie que chaque orientation compatible admet au moins un mouvement sous ce plafond.

## Approche

Retirer la liaison observée et exprimer les circulations entières dans les coordonnées des cordes d’un arbre couvrant. Calculer sur les entiers les sous-groupes engendrés par les cycles courts et vérifier quelles directions on retrouve au voisinage de P. Pour les observables locales, effectuer une marche légale et comparer, pour chacune des 93 096 paires de sites distincts, les motifs rencontrés à tous les motifs permis par les quotas.

## Dérivation

1. Coder une orientation par ses bits A vers B. La différence de deux états de la fibre est une circulation entière du graphe caché, orienté de référence de A vers B. L’application qui conserve les coordonnées hors de l’arbre est un isomorphisme du réseau de ces circulations sur ℤ⁴³². En effet, les valeurs sur les cordes fixent inductivement les valeurs entières sur les arêtes de l’arbre en éliminant ses feuilles. L’équation de la dernière racine se déduit de la somme des autres. Il y a 863 − 431 = 432 cordes.
2. Un retournement ajoute, au signe global près, le vecteur valant alternativement +1 et −1 sur le cycle ordonné. Pour chaque nouveau vecteur de cordes, soustraire les multiples entiers des pivots déjà acquis, dans leur ordre d’insertion. Un vecteur réduit non nul fournit ici une coordonnée ±1. L’utiliser comme pivot et multiplier la ligne par son signe. La nouvelle base engendre exactement les vecteurs traités. Dans les colonnes de pivots, ses lignes portent une sous-matrice triangulaire entière de diagonale 1. Elles engendrent donc un sous-réseau facteur direct. Chaque pivot et chaque absence de colonne résiduelle sans pivot unité sont contrôlés par le script.
3. Sous les plafonds respectifs 6, 8, 10, 12, les rangs cumulatifs obtenus sur les supports cachés valent 429, 429, 429, 432. Un cycle circulaire orienté a un enroulement entier obtenu par somme des déplacements relevés dans les trois coordonnées, divisée par six. Tous les supports de longueur au plus dix donnent zéro. Les supports de longueur douze comprennent les trois vecteurs unités, au signe près. Ainsi le morphisme d’enroulement sur les circulations est surjectif sur ℤ³. Son noyau, de rang 429, contient le facteur direct de même rang engendré par les hexagones. Leur quotient, à la fois fini et inclus dans un groupe libre, est nul. Le quotient par les hexagones, les cycles de longueur au plus huit ou ceux de longueur au plus dix est donc exactement ℤ³. Celui pour douze est nul. Pour interpréter un support comme un mouvement quelque part dans la fibre, orienter d’abord le cycle, puis orienter chaque composante du graphe complet privé de ce cycle selon un circuit eulérien. Toutes les valences résiduelles sont paires. Inverser au besoin le sens de la composante résiduelle contenant la liaison 0.
4. La directivité peut être contrôlée bien plus près de P au plafond douze. Recenser les 781 supports dirigés dans P. Pour chacun, le retourner puis tester les cycles qui le rencontrent par une arête. Les supports disjoints gardent leur statut. L’union des supports légaux depuis P ou l’un de ses voisins comporte 9 955 éléments. Le calcul entier précédent y atteint, par longueur croissante, les rangs 394, 429, 429 et **432**. Les 781 seuls ont rang 282. Les différences des états à distance au plus deux de P engendrent donc tout le réseau entier des différences possibles. Toute fonction de la forme somme de poids de liaison à valeurs dans un groupe abélien, qui est constante sur ces états proches, est constante sur toute la fibre. Cela comprend les congruences avec torsion et les poids propres à chaque liaison.
5. Pour une observable locale arbitraire, coder les quatre bits incidents de chaque site par un masque de poids deux. Dans une marche de 71 952 retournements légaux depuis P, retenir 1 500 états espacés de 48 pas. Pour chacun des 432 sites et chaque motif, conserver le masque binaire des temps où il est observé. L’intersection de deux masques non vide atteste un état de la composante de P présentant simultanément les deux motifs. Sur toutes les paires non ordonnées de sites distincts, **3 320 415** affectations compatibles avec le bit 0 et la cohérence sur la liaison commune sont ainsi atteintes. Pour chacune des **54** affectations restantes, les flèches imposées forcent au moins trois bits égaux autour d’un même site. Le script retrouve ce site et exclut l’affectation dans toute la fibre. Par exemple, les masques 5 au site 12 et 3 au site 2 forceraient avec la liaison 0 trois bits égaux à 1 au site 1. La projection de la composante de P sur n’importe quelle paire d’étoiles égale donc la projection de toute la fibre. Toute fonction de deux étoiles fixées qui serait invariante est constante. Le tirage pseudo-aléatoire produit une liste de témoins vérifiés. La conclusion de couverture vient du contrôle exhaustif des affectations, sans hypothèse d’échantillonnage.
6. Aucun de ces deux résultats ne sépare deux composantes. Une séparation éventuelle peut dépendre de la disposition conjointe de davantage de sites. La projection sur deux étoiles ne permet pas de recoller les témoins pour trois étoiles ou pour un état complet.

## Hypothèses

Période six, graphe étiqueté exact, orientation à deux entrées et deux sorties à chaque site, bit de la liaison 0 fixé de A vers B, cycles simples dirigés dans l’état courant évitant cette liaison. Le résultat sur les observables locales concerne une paire de sites fixée, choisie arbitrairement. Il ne traite pas la somme de fonctions quadratiques propres à toutes les paires.

## Points de rupture

Une combinaison linéaire entière de retournements n’est pas nécessairement un trajet légal depuis un état donné. L’élimination ne conserve pas la directivité aux étapes intermédiaires. Les témoins locaux appartiennent à une seule composante, mais les motifs de paires différentes peuvent demander des témoins distincts. Des composantes disjointes ayant les mêmes projections sur chaque paire restent possibles.

## Références

Énoncé et carte de CYC-0077. Générateur étiqueté dans `experiences/reseau_glace.py`, énumérateur de supports déjà vérifié dans `laboratoire/07_EXPERIMENTS/CYC-0075/mobilite.py`. La nouvelle expérience `b_invariants.py` vérifie les incidences et la simplicité de chaque support reçu, la directivité de chaque pas et les quotas locaux des états retenus. Commande depuis la racine du projet : `python3 -B laboratoire/07_EXPERIMENTS/CYC-0077/b_invariants.py`. Les indices des 71 952 mouvements, codés chacun sur deux octets en ordre réseau, ont pour SHA-256 `c702e1096fdf765f17b4ac4ed28c30c3575e709406ab369adb19ce0ae4ca2894`.

## Prochaine expérience

Chercher une condition qui permette d’imposer un motif supplémentaire sans changer ceux déjà établis. Une normalisation constructive devrait pouvoir maintenir le motif sur une région croissante et prouver l’existence du prochain trajet sous cette contrainte. L’égalité des projections sur toutes les paires ne fournit pas cette étape.

## Confiance argumentée

Les résultats de rang et de couverture locale reposent sur des vérifications finies en arithmétique exacte et sur les déductions ci-dessus. Les 54 motifs manquants ont chacun une obstruction de quota contrôlée. L’existence d’une composante distincte de celle de P demeure ouverte. Exploration par un contexte Codex indépendant, informé par l’énoncé, la carte et les conventions du modèle.
