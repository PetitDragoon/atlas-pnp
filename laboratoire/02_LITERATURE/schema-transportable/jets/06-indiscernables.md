# Schéma transportable · Paires indiscernables : que reste-t-il quand l’entrée porte des noms ?

## Questions et réponses

**Existe-t-il un cadre restreint où une borne de type « paire indiscernable » survit à la présence de noms ou d’un ordre ?** Oui, plusieurs. Le plus proche du carnet : les formules de Tseitin, qui sont exactement les systèmes de parités chargés du cycle 80, mais écrites avec leurs signes. La résolution, le calcul polynomial hors de la caractéristique 2 et les preuves de profondeur bornée exigent pourtant une largeur, un degré ou une taille qui croît. Le seuil de largeur est gouverné par le même jeu des gendarmes et du voleur que la largeur arborescente du cycle 80.

**Où toutes les preuves connues cassent-elles ?** Au même endroit : dès que le procédé peut faire une élimination de Gauss dans la caractéristique de la charge. Il choisit alors un pivot grâce aux noms. On appelle ce point de rupture « le pivot dans la caractéristique de la charge ».

**Que proposer ?** Passer de « deux structures confondues » à « une instance sans solution non réfutée », mesurer ce qui tient sur le codage signé du carnet, puis tester la caractéristique et le relèvement.

Statut — Note de travail du 2 décembre 2026, hors dépôt, non indexée. Rédaction d’un seul contexte Claude Opus 5.5, sans relecture. Fiche de blocage traitée : `fiches/2026-11-29-blocage-indiscernables-seulement-sans-noms.md`.

## Le schéma, appliqué

Ici, le cas facile à reprouver n’est pas la logique sans ordre, dont la preuve (Cai, Fürer, Immerman) repose sur l’absence de noms. Ce sont les cadres où les noms sont donnés et où une borne tient quand même.

## A · Routes abandonnées

1. **Prouver qu’aucune logique ne capture P**, ce qui entraînerait P ≠ NP puisque NP a une logique (Fagin 1974 ; Chandra et Harel, Gurevich [de mémoire]). Les candidats tombent un par un : la logique du point fixe avec comptage (Cai, Fürer, Immerman 1992 [lu par le carnet]), la logique avec rang (Lichter 2021 [de mémoire]), le calcul sans choix avec comptage (famille 243, résultat annoncé en septembre 2026, [lu par le carnet]). Chaque réfutation vise un candidat, pas l’énoncé général. **Tentative ouverte, pas une impossibilité.** En revanche, sur les structures ordonnées, le point fixe capture P (Immerman et Vardi) : il est démontré que cette route ne peut pas passer par les entrées ordonnées.
2. **Ajouter un ordre puis l’oublier.** Une propriété invariante par l’ordre et exprimable dans le point fixe ordonné décrit exactement P. Mais l’invariance par l’ordre d’une formule est indécidable (Gurevich [de mémoire]) : ce n’est pas une logique à syntaxe effective. **Obstacle démontré pour la syntaxe, pas pour la séparation.**
3. **Transporter une borne symétrique telle quelle.** La résolubilité des systèmes linéaires modulo 2 est dans P mais hors de la logique à comptage (Atserias, Bulatov, Dawar 2009 [lu par le carnet]). Toute borne contre les procédés symétriques qui tiendrait aussi pour les procédés quelconques séparerait donc P de lui-même. Kaibel, Pashkovich et Theis (2010 [de mémoire]) montrent de même que la symétrie change la taille des formulations linéaires étendues. **Impossibilité démontrée du transport direct.**
4. **Programme de Fagin par les jeux.** La connexité échappe au NP monadique, même avec un ordre intégré (B3) ou des relations intégrées de degré (log n)^o(1) (Fagin, Stockmeyer, Vardi [résumé seulement]). Avec des relations intégrées quelconques, c’était encore ouvert en 2008 (liste FOM [résumé seulement]). **Tentative arrêtée** à cette frontière.

## B · Cas modèles déjà résolus

| N° | Cadre restreint | Ce qui tient malgré les noms ou l’ordre | Source |
|---|---|---|---|
| B1 | Preuves de la non-satisfiabilité de Tseitin, codage signé | Largeur de résolution égale, à une constante près, à la largeur arborescente pour les graphes de degré borné ; caractérisée par un jeu des gendarmes et du voleur | Galesi, Talebanfard, Torán, ECCC TR18-170 [résumé seulement] ; ECCC TR19-178 [résumé seulement] ; Ben-Sasson et Wigderson 2001 [de mémoire] |
| B1′ | Même objet, systèmes plus forts | Degré linéaire en calcul polynomial de caractéristique ≠ 2 (Buss, Grigoriev, Impagliazzo, Pitassi 2001) ; degré linéaire en sommes de carrés (Grigoriev 2001) ; profondeur bornée sur les grilles (Håstad 2017) ; résolution linéaire exponentielle en caractéristique p ≠ q, linéaire en q (Pang 2026) | [de mémoire] pour les trois premiers ; Pang, arXiv 2610.00837 v2, section 7 [lu par le carnet, fiche pequalnp] |
| B2 | Logique du premier ordre sur graphes ordonnés | La hiérarchie des nombres de variables est stricte ; k-clique demande k/4 variables, même avec arithmétique | Rossman, STOC 2008 [résumé seulement] |
| B3 | NP monadique avec ordre intégré | La connexité reste non définissable | Schwentick 1994 [résumé seulement] |
| B4 | Formulations étendues et programmes linéaires | Borne symétrique d’abord (Yannakakis 1991 ; Lee, Raghavendra, Steurer, Tan, CCC 2014), puis générale (Fiorini et al. 2015 ; Rothvoss 2017 ; Kothari, Meka, Raghavendra, STOC 2017 : un programme de taille sous-exponentielle ne fait pas mieux que n^Ω(1) niveaux de Sherali–Adams pour les CSP) | carte du 1er décembre [résumé] ; LRST et KMR [résumé seulement] |
| B5 | Circuits arithmétiques symétriques | Permanent exponentiel, déterminant polynomial | Dawar et Wilsenach, arXiv 2002.06451 [résumé seulement] |

Lien entre B1 et le cycle 80. Les niveaux de Sherali–Adams pour l’isomorphisme s’entrelacent avec ceux de Weisfeiler–Leman (Atserias et Maneva 2011 [résumé seulement]). Une compression du jeu des gendarmes et du voleur sert à la fois la résolution et Weisfeiler–Leman (de Rezende, Fleming, Janett, Nordström, Pang, arXiv 2411.14267 [résumé seulement]). `[Inférence]` Le seuil « largeur arborescente » du cycle 80 et la largeur de résolution de Tseitin sont deux lectures d’un même jeu : l’une compare deux structures, l’autre réfute une instance.

## C · Preuve transportable et point de rupture

Pour chaque cas, on demande si la preuve repose sur un ingrédient propre au cadre, ou si chaque ingrédient a un analogue général.

**B5, circuits symétriques.** Ingrédient : un théorème de support, qui exige l’invariance sous le groupe. Sans analogue général : preuve propre au cadre, comme la cohomologie de Deligne. B3 utilise de même la faiblesse du second ordre monadique.

**B2, Rossman.** Ingrédients : graphe aléatoire, restriction, simplification couche par couche. La restriction a un sens pour tout circuit, mais la perte se cumule à chaque couche. `[Inférence]` Rupture à la profondeur non bornée, que le point fixe atteint en itérant. Razborov et Rudich classent ces bornes parmi les preuves naturelles [de mémoire].

**B4, programmes linéaires.** Ingrédients : factorisation, rectangles de communication, relèvement d’un niveau en taille (KMR). Analogue général : le jeu de Karchmer et Wigderson pour les formules. Rupture : il faudrait un relèvement non monotone, la conjecture KRW ; le carnet note que ces relèvements sont « monotones ou semi-monotones, pas généraux » (quatre pistes [lu]).

**B1, Tseitin signé, le meilleur candidat.** Ingrédients et analogues :

| Ingrédient | Analogue général | Où il casse |
|---|---|---|
| Un adversaire qui défend une affectation partielle cohérente (le voleur) | Un adversaire contre tout procédé local | Survit aux noms : les signes ne donnent pas de pivot |
| La mesure : largeur, degré ou profondeur | Taille de circuit ou de preuve | La largeur se relève en taille monotone (Garg, Göös, Kamath, Sokolov, [lu par le carnet]), pas en taille générale |
| La caractéristique : la preuve exige un corps autre que celui de la charge | Toute la gamme des corps et des modules | Casse dès que le procédé élimine modulo 2 : polynôme sur F₂, résolution linéaire en caractéristique 2 (Pang), Frege AC⁰[2] |

Ce dernier point a un jumeau en circuits : MOD_q échappe à AC⁰[p] pour p ≠ q premiers (Razborov, Smolensky [de mémoire]), et les bornes s’arrêtent à ACC⁰ (Williams, fiche 06).

**Point de rupture nommé : le pivot dans la caractéristique de la charge.** Toutes les preuves connues qui survivent aux noms cassent quand le procédé peut éliminer dans le corps de la charge. `[Inférence]` Ce n’est donc pas le nom qui voit la torsion, mais le pivot que le nom permet de choisir. Pang en donne un témoin : à noms égaux, le même objet est facile ou exponentiel selon la caractéristique.

## D · Propositions

Ordre : par coût croissant, selon les outils déjà disponibles dans le carnet. Aucune n’est classée par proximité avec P contre NP.

**D1 · Les grilles signées du cycle 80 en largeur de réfutation.** Famille : transformation, combinatoire. Sphère de départ : logique et preuve (indiscernabilité de Weisfeiler–Leman). Sphère d’accueil : combinatoire et graphes (jeu des gendarmes et du voleur). Outil : caractérisation de Galesi, Talebanfard et Torán. Question : sur le codage signé du carnet, que le niveau 1 sépare (C-478), la largeur de résolution du jumeau chargé vaut-elle encore la largeur arborescente, avec les mêmes valeurs mesurées (anneau 2, grille L, tores 5 et 6) ? Coût : faible, les programmes du cycle 80 et un solveur de largeur suffisent. Barrières : relativisation, preuves naturelles et algébrisation **non analysé** (aucune source lue ne se prononce).

**D2 · La caractéristique comme variable.** Famille : algébrisation, transformation. Départ : logique et preuve (logique avec rang, famille 243). Accueil : algèbre (élimination sur F_p). Outil : résolution linéaire de Pang, section 7. Question : les grilles signées modulo 2 du carnet et la version modulo 3 de la famille 243 sont-elles chacune faciles dans leur caractéristique et exponentielles dans l’autre ? Sur de petites grilles, à partir de quelle taille la séparation apparaît-elle ? Coût : moyen, il faut lire la prépublication de Pang. Barrières : **non analysé** pour les trois (aucune source lue).

**D3 · Relever la largeur vers un modèle qui lit l’entrée dans l’ordre.** Famille : réduction, transformation. Départ : complexité et algorithmes (largeur, niveau de Sherali–Adams). Accueil : optimisation (taille de programme linéaire) ou complexité et algorithmes (circuits monotones). Outils : relèvement de Garg, Göös, Kamath et Sokolov, puis Kothari, Meka et Raghavendra. Question : la borne de D1 relevée par un gadget donne-t-elle une borne monotone ou de programme linéaire pour la forme composée ? Quel est le premier pas non monotone qui manque, comparé à KRW ? Coût : élevé, gadgets de grande taille et preuves de relèvement lourdes. Barrières : **non analysé** pour les trois. Le carnet note seulement que ces relèvements restent monotones (état de l’art [lu]).

`[Inférence]` Limite commune : Tseitin est dans P, donc ces bornes séparent aussi des problèmes faciles (comme Tardos pour le monotone, d’après la carte). Le progrès visé porte sur le blocage : l’obstacle est-il le nom ou le pivot ?

## Ce que le carnet savait déjà

- `memoire.py mots "symétrique ordre Weisfeiler"` : la seule fiche de blocage.
- `memoire.py sens "Comment transporter une borne inférieure contre les procédés symétriques vers des procédés quelconques ?"` : question trop générale ; grilles de parités et fiches de fond. `mots_sens.py` sur la même question : blocage, magnification, formes de P contre NP.
- `mots_sens.py` sur « logique avec rang, calcul sans choix, circuits symétriques » : les trois fiches de la forme logique, familles 243 et 282.
- `mots_sens.py` sur « relever par un gadget une borne de degré vers un modèle général » : magnification, partie multilinéaire, preuves d’absence, degré du certificat.
- `mots_sens.py "Quelle paire reste confondue même quand l’entrée est donnée dans un ordre ?"` : forme logique, familles 326 et 243.
- `memoire.py mots "Tseitin"` : grilles et fiche pequalnp (Pang). `mots "relèvement"` : état de l’art des quatre pistes.

Lues en entier : fiche Riemann, fiche de blocage, grilles, cercles, bilan CYC-0080, famille 243, preuves d’absence, formes, quatre pistes, carte du 1er décembre, familles de méthodes. En partie : degré du certificat, fiches 10 et 36, passage Pang.

Le carnet savait : le seuil du cycle 80, « nommer les valeurs », Immerman–Vardi, CFI, ABD, la famille 243, le relèvement GGKS et sa limite monotone, Pang. Il ne reliait pas Tseitin signé à la paire indiscernable et ne citait ni Rossman, ni Schwentick, ni Galesi–Talebanfard–Torán, ni KMR, ni Dawar–Wilsenach.

## Sources

[Résumé seulement] : Galesi–Talebanfard–Torán, [TR18-170](https://eccc.weizmann.ac.il/report/2018/170) et TR19-178 ; [Rossman 2008](https://www.math.utoronto.ca/rossman/k-clique-stoc.pdf) ; [KMR](https://arxiv.org/abs/1610.02704) ; [LRST](https://www.dsteurer.org/paper/symsdp/) ; [Dawar–Wilsenach](https://arxiv.org/abs/2002.06451) ; [Atserias–Maneva](https://www.cs.upc.edu/~atserias/papers/fractionaliso/fractionaliso.pdf) ; [de Rezende et al.](https://arxiv.org/abs/2411.14267) ; Schwentick 1994 ; Fagin–Stockmeyer–Vardi. [De mémoire] : Ben-Sasson–Wigderson, BGIP, Grigoriev, Håstad 2017, Razborov–Smolensky, Lichter, Gurevich, Kaibel–Pashkovich–Theis, Razborov–Rudich.
