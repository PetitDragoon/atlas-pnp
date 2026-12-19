---
aliases:
  - "Famille 224 · Quand la couleur d’une cellule change une traversée"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-224/README.md"
---

# Famille 224 · Quand la couleur d’une cellule change une traversée

Statut — Appui méthodologique local à CYC-0036, avec une limite vérifiée sur CYC-0040

Relevé — 2026-11-28

Mots-clés — percolation de Voronoï, formule de Cardy, cellule pivot, conditionnement, état de frontière

Concepts — modele, asymptotique, coupure, compression, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Combien de cellules peuvent faire basculer une traversée quand on affine un pavage coloré au hasard ?** On compte les cellules dont le changement de couleur, à lui seul, crée ou détruit une traversée du carré. À la densité critique, leur nombre moyen croît comme la puissance trois quarts de l’inverse du pas, à une constante positive près. Son inverse fixe l’échelle à laquelle faire varier la densité.

**À l’intensité ε⁻², combien de cellules peuvent décider la traversée d’un carré unité ?** Sous la formule de Cardy pour les quadrilatères de Jordan, le nombre moyen de cellules pivots est équivalent à une constante positive fois ε⁻³⁄⁴.

**Quelle information l’extérieur du bloc consulte-t-il au cycle 36 ?** Les deux fermetures comparent les réponses de l’extérieur selon que les attaches sont égales ou différentes. Il faut démontrer sur les clauses que ce bit résume exactement le bloc.

## En mots simples

Une cellule peut toucher la route qui traverse le carré sans être indispensable au passage. Pour savoir si sa couleur décide de la traversée, on garde toutes les autres couleurs et on compare les deux issues. Dans un anneau, deux façons de raccorder les chemins au centre donnent des issues différentes précisément quand quatre interfaces traversent l’anneau. Le nombre moyen de cellules décisives indique de combien il faut changer la proportion de cellules noires pour observer le voisinage du seuil.

## Ce qui a débloqué

- **Familles** — probabilités, combinatoire
- **Sphère de départ** — probabilités
- **Transformation** — On passe de la probabilité d’une traversée à la fréquence des sites dont la couleur décide de son issue.
- **Sphère d’accueil** — probabilités
- **Outil** — Comparer deux fermetures d’un anneau pour détecter les quatre interfaces qui le traversent. — ancrage : « Si quatre interfaces traversent, changer la fermeture change le résultat. »
- **Hypothèse qui rend l’outil applicable** — La probabilité critique d’une traversée converge pour chaque quadrilatère fixé, sans exigence de vitesse. — ancrage : « Sous la même hypothèse de Cardy pour tout quadrilatère de Jordan borné, sans vitesse de convergence imposée, il existe une constante $0<c_V<\infty$ telle que $\varepsilon^{3/4}\mathbb E N_\varepsilon\to c_V$. »
- **Forme d’obstacle levé** — Il fallait déterminer l’échelle de variation de la densité en comptant les changements de couleur décisifs. — ancrage : « Chaque modèle, Voronoï ou réseau triangulaire, emploie sa propre échelle $r=1/\mathbb E N$, où $N$ compte les sites dont le changement de couleur bascule la traversée gauche-droite du carré unité à densité $1/2$. »
- **Ce que l’outil ne donne pas** — Le test des deux fermetures suppose que l’on sait déjà ce que l’extérieur peut observer. Son transfert aux clauses requiert une preuve de ce résumé.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que la famille établit

Des points tirés au hasard dans le plan engendrent un pavage. Chaque cellule rassemble les positions dont son point est le plus proche. On colore les cellules et on demande si les noires relient deux arcs opposés d’un domaine en restant dans sa fermeture. Les trois manuscrits étudient successivement la probabilité de cette traversée, le seuil où elle apparaît et le nombre de cellules susceptibles de la faire basculer. Le paramètre de taille est le pas $\varepsilon$ du pavage de Poisson. Le nombre moyen de points dans un carré d’aire un vaut $\varepsilon^{-2}$.

**M3 établit la probabilité critique.** Pour tout domaine de Jordan borné fixé et tout choix de quatre points distincts $a,b,c,d$ de son bord dans le sens antihoraire, on tire indépendamment la couleur de chaque cellule, avec probabilité noire $1/2$. Une application conforme vers le demi-plan supérieur envoie ces points sur $0,x,1,\infty$. Quand $\varepsilon$ tend vers zéro, la probabilité que les arcs fermés $ab$ et $cd$ soient reliés tend vers l’intégrale de $[u(1-u)]^{-2/3}$ entre $0$ et $x$, divisée par son intégrale entre $0$ et $1$. Cette probabilité moyenne porte à la fois sur les points et leurs couleurs. La symétrie $u\mapsto1-u$ donne immédiatement la valeur $1/2$ pour $x=1/2$. [M3, p. 3, théorème 1.1 et équation (1.1)]. [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cardys-formula-for-critical-Poisson-Voronoi-percolation-September-23-2026/paper.pdf)

**M1 détermine la loi conjointe des seuils.** Sur chaque site, une même marque uniforme décide de la couleur à toutes les densités. La cellule devient noire lorsque la densité atteint sa marque. Chaque modèle, Voronoï ou réseau triangulaire, emploie sa propre échelle $r=1/\mathbb E N$, où $N$ compte les sites dont le changement de couleur bascule la traversée gauche-droite du carré unité à densité $1/2$. Le seuil est exprimé en unités de $r$ autour de $1/2$, avec densité ramenée à $[0,1]$. Sous l’hypothèse scalaire démontrée dans M3, le vecteur des seuils des quadrilatères polygonaux rationnels a une loi limite sur le réseau triangulaire. Pour Voronoï, la loi **conditionnelle au pavage**, où seules les marques sont moyennées, converge vers la même loi en probabilité sur les pavages, pour la distance bornée-lipschitzienne. Cela comprend les seuils de toute liste finie de ces quadrilatères observés ensemble. [M1, p. 2, équations (1)–(2), et p. 3, théorème 1.2]. [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/critical-crossings-quenched-near-critical-universality-voronoi-percolation.pdf)

**M2 chiffre l’échelle de M1 pour Voronoï.** Pour la traversée gauche-droite du carré unité, $N_\varepsilon$ inclut les noyaux extérieurs dont la cellule rencontre le carré et dont la couleur est décisive. Sous la même hypothèse de Cardy pour tout quadrilatère de Jordan borné, sans vitesse de convergence imposée, il existe une constante $0<c_V<\infty$ telle que $\varepsilon^{3/4}\mathbb E N_\varepsilon\to c_V$. L’espérance porte sur géométrie et couleurs. La fenêtre de densité de M1 a donc pour échelle $r_\varepsilon\sim\varepsilon^{3/4}/c_V$. La constante dépend des conventions de mesure et de la traversée choisie. M2 utilise des résultats intermédiaires de M1 pour établir cette asymptotique. [M2, p. 2, hypothèse 1.1 et théorème 1.2, p. 4, §2]. [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Pivotal-Amplitude-for-Voronoi-Percolation-from-Cardys-Formula-October-5-2026/voronoi-pivotal-amplitude.pdf)

## Ce qui se transfère à l’anneau à deux attaches

**Fait des manuscrits.** Considérons un anneau plan dont chacun des deux bords porte quatre arcs de couleurs alternées. On ferme le disque intérieur de deux façons, en réunissant les arcs noirs ou les arcs blancs. Pour une coloration fixée de l’anneau, $H_b$ et $H_w$ indiquent si les arcs noirs extérieurs sont reliés après chacune des fermetures. Alors $H_b-H_w=\mathbf1_T$, où $T$ signifie que les quatre extrémités d’interface du bord extérieur atteignent le bord intérieur. Si quatre interfaces traversent, changer la fermeture change le résultat. Si seulement zéro ou deux traversent, l’appariement visible de l’extérieur est déjà déterminé. Ce test vaut pour chaque coloration. M1 précise que, sur l’événement de raccordement réussi, le bit indiquant la connexion intérieure des deux arcs noirs suffit pour chaque traversée de la réplique active dont le quadrilatère contient tout le disque d’essai. Une traversée disjointe du disque est inchangée. [M2, p. 7–8, lemme 3.1 et figure 1] [M1, p. 50, lemme 6.5].

**Fait du laboratoire.** CYC-0036 a identifié un bloc à trois ports. Pour une garde $g$ et deux attaches $a,b$, sa relation de prolongement est $R(g,a,b)=g\lor(a=b)$. Les deux clauses qui la représentent remplacent le bloc dans tout contexte qui ignore ses variables privées. [Rapport CYC-0036, « Les ports qui gouvernent le bloc »](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

**Inférence et calcul.** La question commune est de déterminer quand deux états de bord sont distinguables, l’extérieur étant fixé. Pour le test local du cycle 36, posons $e=\mathbf1_{a=b}$ et évaluons $R_g(e)$ dans les deux états. L’énumération donne la table suivante.

| Garde $g$ | Attaches différentes, $R_g(0)$ | Attaches égales, $R_g(1)$ | Différence | Couples $(a,b)$ admis |
|---|---:|---:|---:|---|
| 0 | 0 | 1 | 1 | 00, 11 |
| 1 | 1 | 1 | 0 | 00, 01, 10, 11 |

Comme pour les deux fermetures de M2, la différence vaut l’indicatrice du cas où le changement est observable, ici $1-g$. Cette traduction explique les six triplets admis et fournit un contrôle sur une interface déjà projetée. Le contexte peut encore lire $a$ et $b$ séparément. Le bit $e$ résume leur effet sur ce bloc seulement. La découverte des trois ports dans les clauses et la preuve de la relation restent celles du laboratoire.

**Contre-épreuve.** CYC-0040 fournit un chemin où deux liaisons peuvent intervenir ensemble. Sur le DIMACS de 19 clauses à neuf variables, j’ai énuméré les $2^9=512$ affectations, puis projeté sur les quatre ports. Sans liaison, avec la première seule, avec la seconde seule et avec les deux, les nombres de mots admis sont respectivement 12, 12, 12 et 6. Le mot 0101 est admis dans les trois premiers cas. Les deux liaisons ensemble imposent $y_1=y_2$, donc $x_1=0$, ce qui l’exclut. Le contrôle du nombre de mots après une liaison isolée ne suffit donc pas à autoriser son oubli. Il faut établir quels états restent accessibles au contexte. [Rapport CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md) · [DIMACS utilisé](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf)

**Verdict.** Les deux fermetures de M2 et le bit transmis de M1 appuient l’explication de la projection de CYC-0036. La séparation plane par quatre interfaces justifie le résumé dans le modèle de percolation. L’exactitude du résumé pour un bloc de clauses requiert sa propre preuve. Aucun gain de coût ni changement de niveau du cycle ne découle de ce transfert.

**Contrôles et portée.** Lecture ciblée des textes paginés et vérification visuelle, à 200 dpi, des passages de M3 p. 3, M1 p. 3 et 50, M2 p. 2 et 7. Les vérifications ont porté sur le domaine fermé, les deux moyennes, le sens de la différence entre fermetures, les exposants et les conditions de raccordement. Les deux calculs finis ci-dessus ont été exécutés. L’index Lean fourni à la révision `3344da59991ed94f9ba711217b29c1d760badfa6` ne répertorie aucun des trois titres. Aucune compilation Lean n’a été reproduite. La relecture adverse relève du même lecteur et les preuves d’universalité n’ont pas fait l’objet d’un audit indépendant dans cette fiche.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des trois manuscrits ([M1, p. 59–61](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/critical-crossings-quenched-near-critical-universality-voronoi-percolation.pdf#page=59), [M2, p. 42–43](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Pivotal-Amplitude-for-Voronoi-Percolation-from-Cardys-Formula-October-5-2026/voronoi-pivotal-amplitude.pdf#page=42), [M3, p. 74–75](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cardys-formula-for-critical-Poisson-Voronoi-percolation-September-23-2026/paper.pdf#page=74)) et les passages qui emploient chaque travail. Les 34 travaux figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/percolation-voronoi-travaux-anterieurs.md). Le tableau ci-dessous reprend les appuis décisifs. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Vincent Tassion, [*Crossing probabilities for Voronoi percolation*](<https://doi.org/10.1214/15-AOP1052>) | 2016 | M1 [25], p. 1. Contrôle les traversées de rectangles dans le pavage aléatoire.<br>M2 [15], p. 4. Contrôle les traversées de rectangles utilisées dans les estimations de bras.<br>M3 [19], p. 14. Borne les traversées de rectangles à toutes les échelles. | à verser |
| Hugo Vanneuville, [*Quantitative quenched Voronoi percolation and applications*](<https://doi.org/10.5802/aif.3710>) | 2025 | M1 [29], p. 5. Fournit les estimations de concentration et de bras à pavage fixé.<br>M3 [22], p. 14. Borne les géométries exceptionnelles et compare les probabilités de bras conditionnelles et moyennes. | à verser |
| OpenAI, [*Cardy’s formula for critical Poisson–Voronoi percolation*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Cardys-formula-for-critical-Poisson-Voronoi-percolation-September-23-2026/paper.pdf>) | 2026 | M1 [17], p. 3. Fournit l’hypothèse scalaire sur la probabilité moyenne de traversée. | [[3 - Veille OpenAI Math/openai-math-224\|Famille 224, M3]] |
| OpenAI, [*From critical crossings to quenched near-critical universality in Voronoi percolation*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/From-critical-crossings-to-quenched-near-critical-universality-in-Voronoi-percolation-October-5-2026/critical-crossings-quenched-near-critical-universality-voronoi-percolation.pdf>) | 2026 | M2 [10], p. 37. Fournit la localisation avec marge et la comparaison des traversées avec le réseau triangulaire. | [[3 - Veille OpenAI Math/openai-math-224\|Famille 224, M1]] |
| A. V. Kolesnikov et E. Milman, [*Brascamp–Lieb-type inequalities on weighted Riemannian manifolds with boundary*](<https://doi.org/10.1007/s12220-016-9736-5>) | 2017 | M2 [7], p. 18. Justifie la borne de variance dans le domaine convexe muni de sa densité. | à verser |
| S. Smirnov et W. Werner, [*Critical exponents for two-dimensional percolation*](<https://doi.org/10.4310/MRL.2001.v8.n6.a4>) | 2001 | M1 [24], p. 5. Fournit les exposants des bras sur le réseau triangulaire.<br>M2 [14], p. 7. Donne l’exposant des quatre bras dans le modèle de référence. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-224/README.md`](../../../fiches/openai-math-224/README.md)
