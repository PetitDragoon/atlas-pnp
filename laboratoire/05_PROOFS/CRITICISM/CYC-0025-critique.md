# CYC-0025 · Critique indépendante

Avis du 28 novembre 2026 sur [l’énoncé](../../01_PROBLEM/cycle-0025/spec.md) et [le manuscrit soumis](../DRAFTS/CYC-0025.md). L’examen a commencé par ces deux textes. Les recalculs ci-dessous partent ensuite du [DIMACS historique](../../07_EXPERIMENTS/CYC-0021/tore-ternaire.cnf), avec une propagation, une réduction des clauses et un calcul du noyau écrits indépendamment de la campagne.

**Avis.** Le manuscrit établit son résultat local pour la seconde règle. J’ai retrouvé la classe des 25 auxiliaires, les deux rejets signés et le témoin d’incomplétude. Deux précisions d’exposition sur les unités et sur les classes de l’adversaire sont soumises à l’auteur.

## 1. Les remplacements peuvent-ils se justifier mutuellement à tort ?

Chaque succès du tour utilise seulement les acquisitions du tour précédent. L’induction prouve que chaque clause gardée est une conséquence du fichier entier. Pour le sens réciproque, chaque clause initiale contient une minimale qui subsiste. Les deux arguments restent vrais si toutes les substitutions sont effectuées à la fois. En revanche, transférer une vue construite avec le décor extérieur au bloc pris seul introduirait une lacune. La preuve des tables locales utilise à cet endroit la relecture des occurrences brutes avec le témoin. Le recours à ce témoin lève l’objection.

## 2. Une seule unité explique-t-elle le succès ?

Sur la base, les paires seules donnent deux tours productifs de 648 et 111 acquisitions, puis un rang de 71. Avec les unités, j’obtiens 648 puis 113 acquisitions, soit 759 paires et les unités 4 et 7. Le rang devient 68. Les formes coordonnées non nulles constituent les classes 11 à 35, 68 et 69, 70 et 71.

Pour isoler le rôle de chaque unité dans **la vue**, j’ai fixé les 759 paires du point fixe et refait la minimisation de chaque clause après retrait d’une unité. Garder seulement 4 laisse 50 lignes impaires sur les 25 auxiliaires, avec un rang de 70. Garder seulement 7 laisse aussi 50 lignes impaires, avec un rang de 71. Garder les deux supprime toutes ces lignes impaires. La section 4 illustre son explication avec les paires contenant 7. L’auteur peut y préciser le rôle de 4. Cette expérience d’ablation intervient après la saturation.

## 3. Les deux extrémités suffisent-elles pour les sous-familles ?

L’égalité des seuls rangs aux extrémités ne suffirait pas. Le recalcul donne les mêmes deux unités, l’inclusion des ensembles de paires, et une seule paire supplémentaire au sommet, formée de −8 et 7. Toute clause qui la contient porte aussi l’unité acquise 7. Elle ne peut donc produire une nouvelle minimale à un point intermédiaire. Les minimales des 75 ajouts sont, selon l’occurrence, l’unité 7 ou la paire formée de −8 et 1. Toutes deux sont déjà dans la vue de base. L’ensemble des lignes est identique. Les 75 clauses ont des supports distincts, ce qui justifie le cardinal des sous-familles.

Sur les occurrences brutes, les 25 valeurs vraies couvrent exactement 250 occurrences à la base, 252 sur le cas historique et 325 au sommet. Pour les quatre affectations 00, 01, 10, 11 de la classe ordonnée (68,69), j’obtiens respectivement les occurrences brutes 1, 1, 2, 3 comme premières restrictions non satisfaites. Pour (70,71), les indices sont 297, 297, 298, 299. Aucune clause du catalogue ne touche ces deux classes. La quantité de retraits et l’unicité de la classe certifiée se transportent donc bien à chaque sous-famille.

## 4. Les gadgets frais changent-ils le comportement ancien ?

L’énumération des seize valuations du masque M4 donne dix modèles. Celle du gadget adverse en donne huit. Pour chacun, les tailles des projections sur les paires de noms dans l’ordre lexicographique, en commençant par ses deux sorties, sont 3, 4, 4, 4, 4, 4. Le seul couple absent sur les sorties est 00. M4 permet de propager leur disjonction. Dans le gadget adverse, mettre les deux sorties à faux laisse quatre binaires dépourvues d’unités. L’occurrence transversale force l’auxiliaire 11 à vrai. Le côté ancien sous cette hypothèse possède un modèle et aucune de ses déductions ne touche les deux bits internes. Cette coupure persiste à chaque tour, les autres candidates fraîches ayant des contre-modèles. Dans la famille M4, une sonde ancienne laisse au moins deux littéraux frais dans chaque clause non satisfaite du gadget, même si 11 est forcé faux. Elle ne gagne aucune propagation ancienne par cette voie.

Sur l’adversaire entier, j’obtiens zéro acquisition fraîche et la présence effective de la ligne de l’ajout dans la vue. Elle rencontre le domaine historique une seule fois. Le rang est 71 sur 75 noms. Une précision serait souhaitable en fin de section 6. Il existe **cinq** classes de formes coordonnées non nulles, (68,69), (70,71), (72,73), (74) et (75). Les trois dernières échouent au filtre de l’indicatrice et les deux premières parviennent au contrôle signé. Le diagnostic du manuscrit sur le domaine historique demeure valable.

## 5. Invariance, vérifications et coûts

La bijection signée transporte chaque hypothèse de propagation et chaque minimale. La matrice transporte les colonnes par permutation de noms. Le test signé porte ensuite sur les signes originaux transportés. La propriété invariante est l’existence d’une affectation couvrant chaque occurrence touchée. Exiger que le solveur rende exactement le témoin permuté demanderait un argument supplémentaire, dont le manuscrit n’a pas besoin.

La borne de sondage compte au plus trois paires par clause ternaire et deux unités par nom actif. Il y a au plus autant de tours productifs que de sondes distinctes. La preuve de polynomialité porte sur une représentation qui compacte les noms actifs, y compris en présence de numéros DIMACS espacés. Les 648 et 113 ci-dessus comptent des succès de sondes. Ils ne mesurent ni le nombre total de sondes tentées ni le temps d’exécution. Les décisions SAT sur les seize mots constituent une vérification expérimentale distincte. Leur coût ne fait pas partie de la borne de découverte.

Le témoin adverse empêche de généraliser la récupération à toutes les augmentations impliquées autorisant des noms frais, même si la relation des ports et l’autarcie historique subsistent. Les constructions et l’encadrement du manuscrit respectent cette limite.
