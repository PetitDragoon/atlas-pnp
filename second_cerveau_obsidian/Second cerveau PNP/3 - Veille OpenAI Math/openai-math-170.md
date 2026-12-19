---
aliases:
  - "Famille 170 · Quand un graphe doit contenir une clique ou un grand ensemble indépendant"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-170/README.md"
---

# Famille 170 · Quand un graphe doit contenir une clique ou un grand ensemble indépendant

Statut — Lecture ciblée de deux prépublications. Appui conditionnel au test de coïncidence de CYC-0018.  
Relevé — 2026-11-28  
Mots-clés — nombres de Ramsey, graphes, information mutuelle, lampes équilibrées  
Concepts — borne, asymptotique, comptage, transfert, decision
Repasse — 2026-12-02, GPT (repasse complète, lot 31)

## Questions et réponses

**Combien de sommets peut-on garder sans que le graphe contienne un petit groupe entièrement relié ni un grand groupe sans aucune arête ?** Les manuscrits construisent des graphes dont la règle d’adjacence interdit la clique de taille fixée. Une longue suite indépendante y aurait une description plus courte que ne le permet son entropie si tous les tirages en contenaient une. Comparée à la borne supérieure classique, la minoration obtenue fixe l’exposant du logarithme pour toute taille de clique fixée au moins égale à cinq.

**À quels paramètres la borne inférieure de Ramsey laisse-t-elle encore un jeu ?** Pour chaque $s\ge5$ fixé et chaque $\varepsilon>0$, elle atteint $t^{s-1}/(\log t)^{s-2+\varepsilon}$ dès que $t$ est assez grand. La minoration à facteur constant avec exposant exactement $s-2$ reste ouverte.

**Quel seuil d’information mutuelle certifie que les deux lampes peuvent s’allumer ensemble ?** Si $I<\log 2$, l’événement d’égalité des deux lampes équilibrées a une probabilité positive. L’équilibre donne autant de modèles 11 que de modèles 00. À $I=\log 2$, une corrélation parfaite et une anticorrélation parfaite donnent des réponses opposées.

## En mots simples

On veut relier beaucoup de sommets sans réunir un petit groupe dont toutes les paires sont reliées. Il faut aussi empêcher qu’un grand groupe échappe à toutes les arêtes. Une règle géométrique interdit le premier groupe pour chaque tirage. Si le second apparaissait toujours, on pourrait décrire certains des sommets tirés avec moins d’information que leur sélection n’en exige. Il existe donc un tirage qui évite les deux groupes.

## Ce que démontrent les manuscrits

Dans une assemblée de combien de personnes est-on assuré de trouver soit $s$ personnes qui se connaissent toutes, soit $t$ personnes dont aucune paire ne se connaît ? Si la connaissance est réciproque, la plus petite taille qui donne cette garantie est le nombre de Ramsey $r(s,t)$. Les deux articles gardent $s$ fixé et font croître l’entier $t$. Toutes les tailles ci-dessous comptent des sommets et tous les logarithmes sont naturels.

**M1 traite cinq personnes qui se connaissent.** Il existe une constante absolue $C>0$ telle que, pour tout $\varepsilon>0$ et tout entier $t$ assez grand en fonction de $\varepsilon$,

$$
\frac{t^4}{(\log t)^{3+\varepsilon}}\le r(5,t)\le C\frac{t^4}{(\log t)^3}.
$$

Le gain porte sur la borne inférieure. La puissance logarithmique précédemment obtenue par la construction projective était 6. La borne supérieure, classique, est redémontrée. [M1, p. 2, théorème 1.1 et p. 3–4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf)

**M2 traite chaque entier fixé $s\ge6$.** Il existe $C_s>0$ tel que, pour tout $\varepsilon>0$ et tout entier $t$ assez grand en fonction de $s,\varepsilon$,

$$
\frac{t^{s-1}}{(\log t)^{s-2+\varepsilon}}\le r(s,t)\le C_s\frac{t^{s-1}}{(\log t)^{s-2}}.
$$

Les deux textes déterminent ainsi l’exposant du logarithme pour tout $s\ge5$ fixé. Une minoration à facteur constant avec l’exposant exactement $s-2$ reste ouverte dans ces énoncés. [M2, p. 2, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf)

**Comment la preuve évite les deux configurations.** Dans M2, pour $d=s-1\ge5$, $0<\eta<1/10$ fixés et tout nombre premier $q$ assez grand, il existe un graphe à $\lfloor q^d\log q\rfloor$ sommets sans clique de taille $d+1$ et dont tout ensemble indépendant a strictement moins de $\lfloor q(\log q)^{1+\eta}\rfloor$ sommets. Chaque sommet porte un point et un hyperplan qui le contient. La règle d’adjacence orientée par l’ordre des sommets exclut la clique par indépendance linéaire. Si chaque tirage contenait une longue suite indépendante, une sous-suite extraite aurait à la fois une entropie minimale imposée par son apparition dans le tirage et une description géométrique trop courte. M2 étend l’argument de M1 en projetant les paires de supports de faible incidence en dimensions inférieures et en traitant séparément les grands rangs. Les tables aléatoires mesurent une longueur de description. Le temps nécessaire pour trouver le message reste libre. [M1, p. 3 et 8–9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf) · [M2, p. 3, théorème 1.2, et p. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf)

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Comparer la longueur d’une description géométrique d’une sous-suite indépendante à l’entropie qu’impose sa sélection.
- **Sphère d’accueil** — information
- **Outil** — Comparer l’entropie d’une sous-suite extraite du tirage à la longueur de sa description géométrique. — ancrage : « Si chaque tirage contenait une longue suite indépendante, une sous-suite extraite aurait à la fois une entropie minimale imposée par son apparition dans le tirage et une description géométrique trop courte. »
- **Hypothèse qui rend l’outil applicable** — La taille interdite pour la clique est fixée et vaut au moins cinq. — ancrage : « Les deux textes déterminent ainsi l’exposant du logarithme pour tout $s\ge5$ fixé. »
- **Forme d’obstacle levé** — Écarter une longue suite sans arête tout en gardant une règle d’adjacence qui exclut déjà la clique. — ancrage : « La règle d’adjacence orientée par l’ordre des sommets exclut la clique par indépendance linéaire. Si chaque tirage contenait une longue suite indépendante, une sous-suite extraite aurait à la fois une entropie minimale imposée par son apparition dans le tirage et une description géométrique trop courte. »
- **Ce que l’outil ne donne pas** — Une borne inférieure à facteur constant à l’exposant logarithmique limite.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf) et les renvois dans leurs démonstrations.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Miklós Ajtai, János Komlós et Endre Szemerédi, *A note on Ramsey numbers* | 1980 | [M1 réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=2) · P. 2 et 4, borne supérieure de référence, redémontrée séparément de la minoration. M2 [1], p. 50. | à verser |
| Noga Alon, *Independence numbers of locally sparse graphs and a Ramsey type problem* | 1996 | [M1 réf. 2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=4) · P. 4, échantillonner uniformément un ensemble indépendant pour la borne supérieure. M2 [2], p. 50. | à verser |
| Noga Alon et Michael Krivelevich, *Constructive bounds for a Ramsey-type problem* | 1997 | [M1 réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=6) · P. 6, calcul spectral d’orthogonalité appliqué aux incidences entre points et hyperplans. M2 [3], p. 5. | à verser |
| Noga Alon et Vojtěch Rödl, *Sharp bounds for some multicolor Ramsey numbers* | 2005 | [M1 réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=10) · P. 10, distinguer les étapes qui ont peu de choix et celles qui réduisent beaucoup l’ensemble des choix futurs. M2 [4], p. 30. | à verser |
| Domagoj Bradač, *Off-diagonal Ramsey numbers* | 2026 | [M1 réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=3) · P. 3, 7 et 10, graphe ordonné de drapeaux et marquage des étapes coûteuses. M2 [6], p. 6. | à verser |
| Zeev Dvir, *On the size of Kakeya sets in finite fields* | 2009 | [M1 réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=24) · P. 24, faire disparaître un polynôme de petit degré sur un ensemble de points pour contrôler les droites riches. M2 [9], p. 3. | [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|fiche de résolution]] |
| György Elekes, Haim Kaplan et Micha Sharir, *On lines, joints, and incidences in three dimensions* | 2011 | [M1 réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=24) · P. 24, interpolation et plans tangents dans la preuve sur les droites riches. M2 [10], p. 14. | à verser |
| Jordan S. Ellenberg et Márton Hablicsek, *An incidence conjecture of Bourgain over fields of positive characteristic* | 2016 | [M1 réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=24) · P. 24, identifier l’obstruction de caractéristique positive et garder le degré sous la caractéristique. M2 [11], p. 14. | à verser |
| Larry Guth et Nets Hawk Katz, *Algebraic methods in discrete analogs of the Kakeya problem* | 2010 | [M1 réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=24) · P. 24, méthode polynomiale et plans tangents pour limiter les droites riches. M2 [14], p. 14. | à verser |
| Prasad Raghavendra et Ning Tan, *Approximating CSPs with global cardinality constraints using SDP hierarchies* | 2011 | [M1 réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf#page=12) · P. 12, antécédent du conditionnement qui réduit les corrélations, adapté à un représentant par bloc. M2 [22], p. 33. | à verser |
| Zipei Nie et Anthony Y. Wang, *Hilbert functions and the finite degree Zariski closure in finite field combinatorial geometry* | 2015 | [M2 réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf#page=38) · P. 38–39, borne de fermeture en degré fini, redémontrée par les rangs d’évaluation pour les sous-espaces riches. | à verser |
| OpenAI, *The sharp logarithmic exponent of r(5,t)* | 2026 | [M2 réf. 21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf#page=3) · P. 3, cadre d’entropie sous la loi sélectionnée et descriptions des paires peu incidentes en petite dimension, repris du cas de cinq sommets. | [fiche de la famille 170](#ce-que-démontrent-les-manuscrits) |
| Jacob T. Schwartz, *Fast probabilistic algorithms for verification of polynomial identities* | 1980 | [M2 réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf#page=39) · P. 39, majorer le nombre de zéros d’un polynôme non nul en fonction de son degré. | [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|emploi du lemme dans le carnet]] |
| James B. Shearer, *A note on the independence number of triangle-free graphs* | 1983 | [M2 réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf#page=50) · P. 50, borne pour les graphes sans triangle, dont une forme à constante suffisante est redémontrée pour la majoration. M1 [20], p. 4. | à verser |
| Richard Zippel, *Probabilistic algorithms for sparse polynomials* | 1979 | [M2 réf. 27](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf#page=39) · P. 39, seconde source de la majoration du nombre de zéros sur un corps fini. | [[2 - Constatations du laboratoire/2026-11-29-resolution-kakeya-sur-les-corps-finis\|emploi du lemme dans le carnet]] |

## Un test pour les deux lampes du laboratoire

**Fait du laboratoire.** CYC-0018 tire uniformément un modèle complet d’un montage décrit par ses clauses. Chacune des lampes $U,V$ vaut 1 une fois sur deux. Si le montage a $2N$ modèles et que $k$ d’entre eux donnent 11, les effectifs dans l’ordre 00, 01, 10, 11 sont $k,N-k,N-k,k$. Décider si 11 est possible sur toute entrée promise équivaut à décider 3-SAT par la réduction du cycle. [Démonstration de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

**Outil des manuscrits.** Soient $P$ la loi conjointe de deux observations et $Q$ le produit de leurs lois marginales. L’information mutuelle $I$ est leur divergence $D(P\Vert Q)$. Si $P(E)=0$, l’inégalité variationnelle de M1 donne $I\ge-\log(1-Q(E))$. M2 donne aussi une version pour un événement de probabilité positive, $(1-e^{-1})Q(E)\le I+P(E)$. Ces inégalités portent sur deux lois et un événement, indépendamment de la géométrie qui intervient ensuite dans les articles. [M1, p. 8, équation (4) et sa conséquence](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Sharp-Logarithmic-Exponent-of-r-5-t-September-24-2026/paper.pdf) · [M2, p. 7, lemme 2.5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-Logarithmic-Exponents-for-Fixed-Off-Diagonal-Ramsey-Numbers-September-24-2026/paper.pdf)

**Transfert.** Prenons $E=\{U=V\}$. L’équilibre impose $Q(E)=1/2$. Par le tableau du cycle, $P(E)=k/N$, de sorte que l’absence de double allumage impose $I\ge\log 2$. Une borne certifiée $I<\log 2$ suffit donc à répondre **oui**. Le choix des deux cases diagonales exploite l’équilibre et rend le seuil exact. Pour voir sa limite, j’ai énuméré les huit réglages de trois bits et les deux valeurs de $U$ pour chaque réglage, avec $V=U$ si la formule source est vraie et $V=1-U$ sinon.

| Formule source | Effectifs 00, 01, 10, 11 | Information mutuelle (log naturel) | Double allumage |
|---|---|---:|---|
| $a\land\neg a$ | 0, 8, 8, 0 | $\log 2$ | impossible |
| $a\land b\land c$ | 1, 7, 7, 1 | 0,316377 environ | possible |
| $a\lor\neg a$ | 8, 0, 0, 8 | $\log 2$ | possible |

**Verdict.** L’inégalité de M1 fournit une condition suffisante d’arrêt pour CYC-0018 lorsqu’on dispose déjà d’un majorant strict de l’information mutuelle. À l’égalité, les deux réponses sont possibles. Les manuscrits ne donnent aucune procédure polynomiale qui extraie ce majorant des clauses du montage. Le résultat du cycle et son niveau restent ceux du laboratoire.

**Contrôles.** Lecture dans les textes paginés des énoncés, de la construction et du passage des premiers aux entiers $t$ [M1, p. 39 et M2, p. 50]. Contrôle sur images des théorèmes principaux (p. 2 de chaque PDF), de l’ordre de $P$ et $Q$ dans les deux inégalités (M1, p. 8 et M2, p. 7) et des arrondis du théorème 1.2 (M2, p. 3). Contre-lecture du seuil strict sur les trois tables ci-dessus. L’index de formalisation de la révision `3344da59991ed94f9ba711217b29c1d760badfa6` ne répertorie aucun de ces deux titres. Aucune compilation Lean effectuée. Cette lecture ciblée par un seul lecteur laisse la vérification indépendante des démonstrations géométriques ouverte.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-170/README.md`](../../../fiches/openai-math-170/README.md)
