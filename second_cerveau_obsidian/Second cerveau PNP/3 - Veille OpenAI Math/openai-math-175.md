---
aliases:
  - "Famille 175 · Seuils de recouvrement de Talagrand et décomposition des graphes"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-175/README.md"
---

# Famille 175 · Seuils de recouvrement de Talagrand et décomposition des graphes

Statut — Lecture ciblée des trois prépublications et application d’un lemme à un test du cycle 35  
Relevé — 2026-11-28  
Mots-clés — seuil d’espérance, couverture fractionnaire, convexité discrète, graphe aléatoire, clauses à deux lampes communes  
Concepts — borne, compression, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 32)

## Questions et réponses

**Si des fractions de motifs suffisent à couvrir chaque ensemble, combien faut-il réduire la densité pour pouvoir choisir des motifs entiers au même coût ?** Pour une famille croissante non vide et propre sur un ensemble fini, il suffit de diviser la densité par une constante universelle. Le plafond de coût reste égal à une moitié. Ce facteur ne dépend ni du nombre de positions ni de la taille des motifs.

**Comment passe-t-on d’une couverture fractionnaire à une couverture entière de même plafond de coût ?** Pour une famille croissante non vide et propre, un coût fractionnaire au plus $1/2$ à la densité $r$ assure un coût entier au plus $1/2$ à la densité $r/C$, pour une constante universelle $C$.

**Pourquoi deux lampes allumées parmi 1, 3 et 5 suffisent-elles à certifier les vingt clauses du faisceau ?** Pour le motif $\{1,3,5\}$, la probabilité de réunir les positions éteintes manquantes après ajout indépendant de densité $1/2$ est alors au plus $1/4$. Toute violation donnerait une probabilité d’au moins $1/2$. À l’égalité, le filtre peut laisser un réglage satisfaisant en suspens.

## En mots simples

À chaque ensemble autorisé, on veut pouvoir montrer au moins un motif qu’il contient. Au départ, on peut répartir le poids nécessaire entre plusieurs motifs sans en choisir aucun en entier. Décider lesquels garder devient difficile quand leurs tailles sont très différentes. Un même tirage de couleurs permet de repérer un ensemble dont on récupère assez de poids à plusieurs tailles. On peut alors payer des motifs entiers en abaissant la densité d’un facteur fixe.

## Ce qui a débloqué

- **Familles** — probabilités, combinatoire
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Pour l’arrondi de M2, distribuer le poids des motifs entre leurs positions et comparer sur un même membre la masse saisie à plusieurs échelles.
- **Sphère d’accueil** — probabilités
- **Outil** — Chercher par coloration un seul membre qui capture la masse à plusieurs échelles. — ancrage : « Le mécanisme de preuve sélectionne un même membre dont une coloration aléatoire capture la masse à plusieurs échelles simultanément. »
- **Hypothèse qui rend l’outil applicable** — Partir d’une famille croissante non vide et propre et d’une couverture fractionnaire dont le coût ne dépasse pas une moitié. — ancrage : « Pour une famille croissante non vide et propre, un coût fractionnaire au plus $1/2$ à la densité $r$ assure un coût entier au plus $1/2$ à la densité $r/C$, pour une constante universelle $C$. »
- **Forme d’obstacle levé** — Passer des poids fractionnaires à des motifs entiers sans dépasser le plafond de coût, en abaissant la densité d’un facteur fixe. — ancrage : « Pour une famille croissante non vide et propre, un coût fractionnaire au plus $1/2$ à la densité $r$ assure un coût entier au plus $1/2$ à la densité $r/C$, pour une constante universelle $C$. »
- **Ce que l’outil ne donne pas** — Dans le transfert du lemme de M1 aux vingt clauses, le test suffisant laisse des solutions en suspens.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre la famille

Dans un ensemble fini de positions, on en tire chacune indépendamment avec probabilité $p$. Un motif $I$ est entièrement tiré avec probabilité $p^{|I|}$. Pour majorer la probabilité d’un événement, on peut choisir des motifs tels que toute réalisation de l’événement en contienne au moins un. Le coût de cette **couverture** est la somme des probabilités des motifs. La somme peut compter plusieurs fois une même réalisation, et un motif peut aussi apparaître hors de l’événement. Les trois manuscrits demandent ce qu’on peut déduire lorsqu’une telle somme est au plus $1/2$. [M2, p. 1, définitions]

**M2 · Remplacer des poids par des motifs.** Sur tout ensemble fini non vide $X$, soit $\mathcal F$ une famille non vide, propre et croissante de parties de $X$. Une couverture fractionnaire attribue à chaque motif $I$ un poids $g(I)\in[0,1]$. Dans chaque membre de $\mathcal F$, les poids des motifs inclus doivent totaliser au moins un. Si le coût pondéré $\sum_I g(I)r^{|I|}$ vaut au plus $1/2$ à la densité $r$, il existe une couverture entière de coût au plus $1/2$ à la densité $r/C$, avec $C=25\cdot512^4$. Ainsi les densités maximales admissibles vérifient $q\le q_f\le Cq$, indépendamment de $|X|$. Le mécanisme de preuve sélectionne un même membre dont une coloration aléatoire capture la masse à plusieurs échelles simultanément. [M2, p. 2, théorème 1.1 et p. 4, théorème 2.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integral-and-fractional-expectation-thresholds-are-equivalent-September-23-2026/paper.pdf)

**M3 · Couvrir ce qui échappe aux unions.** Posons $k=2^{75}$. Pour tout $N\ge1$, toute densité $0<p<1$ et toute famille $D$ de parties de $\{1,\dots,N\}$ de mesure produit au moins $1-1/k$, considérons les ensembles qu’aucune union de $k$ membres de $D$ ne contient. Ils admettent une couverture entière de coût au plus $1/2$ **à la densité initiale $p$**. La famille $D$ est quelconque et les $k$ membres peuvent se répéter. Une variante combine M2 et un résultat de Li pour se contenter de deux membres lorsque la mesure de $D$ dépasse strictement $1/2$, en abaissant la densité de la couverture. [M3, p. 1, théorème 1.1 et p. 2, corollaire 1.2] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Talagrands-discrete-convexity-conjecture-September-23-2026/paper.pdf)

**M1 · Trouver des morceaux d’un graphe.** Il existe un entier $k_0\ge2$ et une constante $L\ge1$ universels tels que, pour tout $n\ge2$ et tout graphe simple $H$ à au plus $n$ sommets, ses arêtes se partagent en $k_0$ morceaux $H_i$ satisfaisant chacun $p_c(H_i;n)\le Lq(H;n)$. Ici $q$ est le seuil d’espérance entier de la famille des graphes contenant $H$. Le seuil $p_c$ est la première densité à laquelle le graphe aléatoire sur $n$ sommets contient une copie du morceau avec probabilité au moins $1/2$. La copie peut être non induite. La partition est fixée avant le tirage, peut comporter des morceaux vides, et les plongements peuvent différer sur un sommet commun. M3 permet d’abord d’enfermer une copie de $H$ dans l’union d’un nombre universel de graphes d’une classe très probable, à une densité strictement supérieure à $q(H;n)$. [M1, p. 1, théorème 1.1 et p. 3, corollaire 2.2] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Graph-Decompositions-at-the-Integral-Expectation-Threshold-October-5-2026/graph-threshold-decompositions.pdf)

## Le lemme qui s’applique aux lampes

**Fait du manuscrit.** Soit $R$ une famille non vide de motifs sur un ensemble fini, de tailles comprises entre $1$ et $s$. Pour tout $0<r<1$, le lemme 3.1 de M1 sélectionne une sous-famille $Q$ contenant au plus $\lceil2r^{-s}\rceil$ motifs. Si $S$ contient un motif quelconque de $R$, alors, après ajout d’un ensemble de Bernoulli indépendant $Z$ de densité $r$, la probabilité $f_Q(S)$ que $S\cup Z$ contienne un motif de $Q$ vaut au moins $1/2$. La preuve ajoute un motif $T$ tant que $f_Q(T)<1/2$. Chaque ajout augmente la probabilité couverte de plus de $r^s/2$, ce qui explique l’arrêt. [M1, p. 4, lemme 3.1]

**Fait du laboratoire.** Le faisceau de CYC-0035 comporte vingt clauses positives sur un cercle de 44 lampes. Chacune exige qu’au moins une des lampes $1,3,i$ soit allumée, pour un indice impair $i$ allant de 5 à 43. Les fenêtres du cercle interdisent trois bits voisins égaux. Le cycle compte exactement 1 217 693 243 solutions en trois passages du compteur. [[2 - Constatations du laboratoire/2026-11-28-quatre-regles-et-deux-lampes-communes|Fiche des lampes]] · [Rapport CYC-0035](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0035.md)

**Inférence et test.** Prenons pour $S$ les positions éteintes et pour $R$ les vingt triples interdits. Un motif inclus dans $S$ correspond exactement à une clause violée. À $r=1/2$, la procédure de M1 peut s’arrêter dès le choix du premier triple $T_1=\{1,3,5\}$. En effet, pour $Q=\{T_1\}$, on a $f_Q(S)=2^{-|T_1\setminus S|}$. Sur $T_1$ cette valeur vaut un, et sur chacun des dix-neuf autres triples elle vaut exactement $1/2$ puisque seule la lampe 5 manque. La contraposée donne un certificat portant sur le réglage **initial**. Dès que deux des trois lampes $1,3,5$ sont allumées, $f_Q(S)<1/2$ et les vingt clauses sont satisfaites. L’ajout aléatoire sert à calculer la borne, sans imposer de modifier le réglage du cercle.

Sur les huit fixations des lampes $1,3,5$, j’ai additionné avec le compteur circulaire celles qui passent ce test. Elles représentent **784 198 803** des **1 568 397 606** mots qui respectent les fenêtres. La symétrie allumé/éteint échange exactement les deux moitiés. Parmi les mots laissés en suspens figurent **433 494 440** solutions du faisceau. Par exemple, si les lampes 1 et 3 sont éteintes et tous les autres ports impairs allumés, les vingt clauses sont satisfaites alors que $f_Q(S)=1/2$. Le cycle compte quatre mots circulaires dans ce cas. Le filtre fournit donc une condition d’arrêt partielle. Le gain en temps par rapport à la règle exacte du cycle n’a pas été mesuré. [Compteur utilisé](../../../laboratoire/07_EXPERIMENTS/CYC-0032/recouvrements.py) · [Définition du faisceau et calcul de référence](../../../laboratoire/07_EXPERIMENTS/CYC-0035/essai.py)

**Verdict.** M1 fournit un certificat suffisant pour écarter en bloc vingt motifs de violation sur une partie des réglages de CYC-0035. Le résultat exact du cycle repose toujours sur sa décomposition selon les deux lampes communes. La question générale de SAT reste ouverte.

**Contrôles et portée.** Lecture ciblée des textes paginés de M1 (p. 1–6), M2 (p. 1–4) et M3 (p. 1–3 et 9). Vérification sur rendus PDF à 200 dpi des trois théorèmes 1.1 et du lemme 3.1 de M1. La contre-lecture a porté sur les puissances, le seuil strict d’arrêt, le sens de l’implication et le recalcul des effectifs ci-dessus. L’index Lean de la révision mentionne les déclarations `OAI.TalagrandThreshold.talagrand_expectation_threshold_equivalence` et `OAI.TalagrandDiscreteConvexity.talagrand_discrete_convexity` pour M2 et M3. Aucune déclaration identifiée pour M1. Le présent contrôle par un seul lecteur ne comprend ni compilation locale ni audit indépendant des preuves. Révision commune `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits et les passages où chacun emploie les travaux. [M1, p. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Graph-Decompositions-at-the-Integral-Expectation-Threshold-October-5-2026/graph-threshold-decompositions.pdf#page=11) · [M2, p. 11 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Integral-and-fractional-expectation-thresholds-are-equivalent-September-23-2026/paper.pdf#page=11) · [M3, p. 9 et suiv.](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Talagrands-discrete-convexity-conjecture-September-23-2026/paper.pdf#page=9)

La [liste complète des 16 travaux](../../../laboratoire/02_LITERATURE/seuils-de-recouvrement-et-decomposition-des-graphes-travaux-anterieurs.md) donne les renvois pour chaque étape. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Ruben Ascoli, Xiaoyu He, Jinyoung Park et Michel Talagrand, *A reformulation of the discrete Convexity Conjecture via k-thresholds* | 2026 | M1 [1], p. 3, 8 et 11. La scission par dégénérescence, les centres d’étoiles et le partage par parité sont adaptés à la partition. | à verser |
| OpenAI, *Talagrand’s discrete-convexity conjecture* | 2026 | M1 [6], p. 2–3. La couverture à densité inchangée fournit le théorème 2.1, puis le corollaire sur une copie contenue dans une union. | [[3 - Veille OpenAI Math/openai-math-175\|fiche 175, M3]] |
| Jinyoung Park et Huy Tuan Pham, *On a conjecture of Talagrand on selector processes and a consequence on positive empirical processes* | 2024 | M2 [13], p. 3–4. Le choix de fragments minimaux entre dans l’estimation simultanée aux différentes échelles. | à verser |
| Huy Tuan Pham, *A sharp version of Talagrand’s selector process conjecture and an application to rounding fractional covers* | 2025 | M2 [15], p. 3–4 et 8. Les tours de fragments et la distribution du poids d’un motif entre ses sommets relient sélection et couverture. | à verser |
| Witold Bednorz, Rafał Martynek et Rafał Meller, *The suprema of selector processes with the application to positive infinitely divisible processes* | 2022 | M2 [2], p. 3–4. Les troncatures maximales servent à choisir les fragments qui vérifient les inégalités à toutes les échelles. | à verser |
| Chen Li, *On p-Spread Measures* | 2026 | M2 [11], p. 10, M3 [6], p. 2–3 et 7. La couverture fractionnaire donne le corollaire à deux unions. Le noyau signé à deux lignes sert aussi de point de départ à M3. | à verser |
| OpenAI, *Integral and fractional expectation thresholds are equivalent* | 2026 | M3 [8], p. 2. Le théorème 1.1 convertit la couverture fractionnaire en couverture entière dans le corollaire à deux unions. | [[3 - Veille OpenAI Math/openai-math-175\|fiche 175, M2]] |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-175/README.md`](../../../fiches/openai-math-175/README.md)
