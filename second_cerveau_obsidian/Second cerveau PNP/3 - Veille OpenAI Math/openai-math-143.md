---
aliases:
  - "Famille 143 · Combien de cycles limites un champ polynomial du plan peut-il avoir ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-143/README.md"
---

# Famille 143 · Combien de cycles limites un champ polynomial du plan peut-il avoir ?

Statut — Appui de méthode au recollement de CYC-0040. Les bornes sur les orbites restent propres aux systèmes différentiels étudiés.
Relevé — 2026-11-28
Mots-clés — seizième problème de Hilbert, cycles limites, système de Liénard, raccord des extrémités, anneau XOR
Concepts — borne, uniforme, coupure, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 29)

## Questions et réponses

**Comment borner le nombre de trajectoires fermées isolées dans le plan quand les coefficients varient et que seul le degré est fixé ?** Le premier manuscrit compte les raccords entre les morceaux d’un tour. Le second compare, à largeur fixée, les milieux des deux demi-orbites. À degré fixé, le nombre de cycles limites est uniformément borné dans le plan et son maximum vaut deux dans la sous-famille où la force de rappel est l’opposé de la position et où l’amortissement est un polynôme de degré au plus quatre.

**Que compte une borne sur les cycles limites d’un champ polynomial plan de degré fixé ?** Elle compte les images des orbites périodiques isolées. Les trajectoires d’une couronne périodique ne sont pas isolées et un tour répété ne crée pas une nouvelle image.

**Pourquoi conserver les deux extrémités lors du recollement de segments sur un anneau XOR ?** L’égalité des parités de deux segments garantit une paire d’extrémités librement choisie. Si le contexte fixe les deux états à zéro, deux segments tous deux de parité un deviennent incompatibles.

## En mots simples

Une trajectoire peut se refermer sans être isolée si toutes ses voisines se referment aussi. Pour compter les boucles isolées, on coupe un tour en morceaux et on garde ses deux extrémités à chaque coupe. Les morceaux forment une boucle quand leurs extrémités coïncident. Dans la famille à deux demi-tours, comparer leurs milieux à largeur fixée permet de compter les raccords isolés.

## Ce qui a débloqué

- **Familles** — décomposition, local-global
- **Sphère de départ** — équations et dynamique
- **Transformation** — Passer du comptage des orbites à celui des raccords dans des cartes et, pour les deux demi-orbites de la sous-famille, aux zéros isolés d’une différence.
- **Sphère d’accueil** — analyse
- **Outil** — Les extrémités communes imposent la fermeture des morceaux d’un tour. — ancrage : « M1 découpe un tour en passages et impose à deux passages successifs la même extrémité. »
- **Hypothèse qui rend l’outil applicable** — Pour comparer les deux milieux dans le second manuscrit, la demi-largeur doit appartenir aux deux domaines de définition. — ancrage : « À demi-largeur $r$ fixée dans l'intervalle ouvert commun aux deux côtés, les milieux $M_+(0,r)$ et $M_-(0,r)$ déterminent leurs extrémités. »
- **Forme d’obstacle levé** — Il fallait distinguer les cycles isolés des familles continues de trajectoires fermées. — ancrage : « Les cycles limites correspondent alors aux zéros **isolés** de leur différence. »
- **Ce que l’outil ne donne pas** — La borne générale dépend du degré et sa valeur reste non effective.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Une borne pour tout un degré, un maximum exact pour une sous-famille

Un cycle limite est une trajectoire fermée non constante qu'on peut entourer d'un voisinage ne contenant aucune autre trajectoire fermée. On compte son image une fois, quel que soit le nombre de tours parcourus. Ainsi, une couronne remplie de trajectoires périodiques ne fournit aucun cycle limite en son intérieur. [M1, p. 3, introduction] [M2, p. 1, introduction]

**M1.** Pour chaque entier $d\geq 1$, il existe un entier fini $B(d)\geq 0$ qui borne le nombre de cycles limites, dans tout le plan, de **chaque** champ réel $(\dot x,\dot y)=(P(x,y),Q(x,y))$ de degré au plus $d$. La même borne vaut quand les coefficients, la position des cycles et leur stabilité varient. L'entrée mathématique est une paire de polynômes à coefficients réels. Le manuscrit établit la finitude uniforme, sans donner de formule effective pour $B(d)$ ni la disposition des cycles. [M1, p. 3, théorème 1.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf)

M1 découpe un tour en passages et impose à deux passages successifs la même extrémité. Dans chaque carte régulière retenue, des orbites hyperboliques distinctes se trouvent dans des composantes connexes distinctes de l'ensemble des raccords possibles. Le dénombrement exige notamment la finitude des solutions isolées de chaque système auxiliaire de la clôture différentielle et algébrique, avec ses équations de liaison et ses restrictions de domaine. Une petite rotation de signe convenable permet finalement de traiter toute collection finie de cycles limites, y compris les cycles non hyperboliques. [M1, p. 145–146, théorème 11.2] [M1, p. 147–149, théorème 11.4 et construction] [M1, p. 157–158, lemme 11.8]

**M2.** Pour le système de Liénard $\dot x=y-F(x)$, $\dot y=-x$, tout polynôme réel $F$ de degré au plus cinq donne au plus deux cycles limites. Certains en ont exactement deux. Le degré porte sur $F$ (jusqu'à six coefficients réels), l'amortissement de l'équation scalaire étant $F'$, de degré au plus quatre. Aucune parité ni condition de signe sur les coefficients n'est requise. La valeur deux est le maximum de cette sous-famille. [M2, p. 1, théorème 1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/two-limit-cycles-for-quintic-lienard-systems-September-24-2026.pdf)

Après translation pour avoir $F(0)=0$, chaque demi-orbite transversale a deux extrémités sur l'axe vertical. À demi-largeur $r$ fixée dans l'intervalle ouvert commun aux deux côtés, les milieux $M_+(0,r)$ et $M_-(0,r)$ déterminent leurs extrémités. Les deux arcs se referment exactement si ces milieux coïncident. Les cycles limites correspondent alors aux zéros **isolés** de leur différence. Dans le cas de coefficients qui autorise deux cycles, un facteur intégrant positif ramène la dérivée à un facteur positif multiplié par une fonction non décroissante, d'où au plus deux zéros isolés. [M2, p. 9–11, proposition 2.5 et remarque 2.6] [M2, p. 36–37, lemme 6.1 et équation (6.6)]

**Contrôle du maximum atteint.** M2 prend $F(x)=\varepsilon(4x-20x^3/3+8x^5/5)$. Pour l'ordonnée de départ $s>0$, son quotient de déplacement d'énergie à $\varepsilon=0$, divisé par $\pi$, se factorise en $-s^2(s^2-1)(s^2-4)$. Le recalcul donne aux racines 1 et 2 les dérivées respectives $6$ et $-48$. Ces deux racines simples donnent, pour un même $\varepsilon>0$ suffisamment petit, deux orbites isolées distinctes. À $\varepsilon=0$, les cercles de l'oscillateur forment une famille continue. [M2, p. 39, équations (7.1)–(7.3)]

## Ce que le raccord apporte au cycle 40

**Fait du laboratoire.** Sur un anneau simple reconnu dont les arêtes portent des bits publics distincts, CYC-0040 fixe les ports et conserve les états partagés avec le contexte. Sur chaque segment, le bit d'arrivée est le bit de départ additionné modulo deux à la parité des transitions du segment. La propagation fournit un prolongement pour toute paire d'extrémités qui vérifie cette relation. [Démonstration de CYC-0040, § 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md) · [Rapport de CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Transfert et test.** L'opération commune consiste à reconstruire une boucle à partir de morceaux dont les deux extrémités doivent concorder. Pour deux sites partagés de bits $a,b$, appelons $p,q$ les parités des deux segments de l'anneau. Le raccord demande à la fois $b=a\oplus p$ et $a=b\oplus q$. L'énumération des 16 quadruplets $(p,q,a,b)$ donne toute la relation.

| Parités $(p,q)$ | Couples $(a,b)$ admis |
|---|---|
| $(0,0)$ | $(0,0)$, $(1,1)$ |
| $(0,1)$ ou $(1,0)$ | Aucun |
| $(1,1)$ | $(0,1)$, $(1,0)$ |

La seule égalité $p=q$ décide l'existence d'un couple **libre**. Si le contexte fixe $a=b=0$, elle accepte à tort $p=q=1$. La construction de M1 et la proposition 2.5 de M2 éclairent donc l'étape déjà démontrée de CYC-0040 qui conserve les extrémités jusqu'au raccord. La preuve booléenne repose ici sur la propagation XOR. Elle ne fournit ni intervalle réel ordonné ni contrainte de dérivée permettant d'importer le plafond de M2. Aucune amélioration du coût de décision de SAT ne découle de cette comparaison.

## Portée des vérifications

Révision étudiée `3344da59991ed94f9ba711217b29c1d760badfa6`. Les textes paginés couvrent les 160 pages PDF de M1 et les 40 de M2. Lecture ciblée des énoncés, du raccord, du dénombrement et de l'exemple d'égalité aux pages citées. Passages relus sur rendu à 200 ppp aux pages 3, 148 et 149 de M1 et 1, 10, 36 et 39 de M2. La contre-lecture a porté sur l'ordre des quantificateurs, l'isolement des orbites et la fixation des extrémités. L'index officiel associe à M2 la déclaration `OAI.QuinticLienard.main` et le fichier `OAI/Analysis/LienardCycles/Main.lean`. Aucune entrée correspondante n'a été repérée pour M1. Cette lecture de l'index et les deux calculs ci-dessus ne constituent ni une compilation Lean locale, ni une vérification d'un journal de compilation tiers, ni un audit indépendant des preuves.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui citent ces travaux. [M1, p. 158–160](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026/uniform-bounds-for-planar-polynomial-limit-cycles-September-24-2026.pdf#page=158) · [M2, p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/two-limit-cycles-for-quintic-lienard-systems-September-24-2026/two-limit-cycles-for-quintic-lienard-systems-September-24-2026.pdf#page=40).

Les renvois indiquent quels arguments servent à la borne uniforme de M1 et quels autres interviennent dans le calcul du maximum de M2.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Edward Bierstone et Pierre D. Milman, *Semianalytic and subanalytic sets* | 1988 | M1 [2], p. 66, 119 et 156. La finitude locale des composantes écarte l’accumulation intérieure de zéros isolés et la borne en famille contrôle les subdivisions. | à verser |
| A. M. Gabrielov, *Projections of semi-analytic sets* | 1968 | M1 [6], p. 145. La borne classique sur les composantes sous-analytiques sert de référence pour le passage aux systèmes analytiques ouverts, démontré au §11. | à verser |
| Yu. Ilyashenko et Sergei Yakovenko, *Finite cyclicity of elementary polycycles in generic families* | 1995 | M1 [10], p. 4. Les systèmes cycliques du §0.4 sont l’antécédent du raccord des extrémités, avec des coupes mobiles dans M1. | à verser |
| A. G. Khovanskii, *Real analytic varieties with the finiteness property and complex Abelian integrals* | 1984 | M1 [16], p. 145. Modèle du décompte de composantes par équations de points critiques de fonctions propres, redémontré pour la classe de passages. | à verser |
| A. G. Khovanskii, *Cycles of dynamical systems on the plane and Rolle’s theorem* | 1984 | M1 [17], p. 127. Le principe plan de Rolle contrôle les traversées d’un arc transverse. M1 en redonne l’argument de courbe fermée. | à verser |
| Jean-Marie Lion et Jean-Philippe Rolin, *Théorème de préparation pour les fonctions logarithmico-exponentielles* | 1997 | M1 [18], p. 118–119. La préparation sous-analytique donne des pièces cylindriques compatibles avant le traitement des passages. | à verser |
| Andre Opris, *On preparation theorems for $\mathbb R_{\mathrm{an},\exp}$-definable functions* | 2023 | M1 [19], p. 118. Fournit l’énoncé simultané de préparation pour une famille finie de fonctions. | à verser |
| Arthur Sard, *The measure of the critical values of differentiable maps* | 1942 | M1 [21], p. 146. La nullité des valeurs critiques permet de choisir des paramètres donnant des solutions régulières. | à verser |
| Melvin Yeung, *Dulac’s theorem revisited* | 2025 | M1 [22], p. 37. Le défaut de clôture d’une classe de coefficients explique pourquoi M1 vérifie les estimations différentielles avant substitution. | à verser |
| A. Lins Neto, W. de Melo et C. C. Pugh, *On Liénard’s equation* | 1977 | M2 [10], p. 39. Antécédent perturbatif du calcul de déplacement au premier ordre qui réalise deux cycles. M2 calcule son propre quotient. | à verser |
| J. Llibre et X. Zhang, *Limit cycles of the classical Liénard differential systems: A survey on the Lins Neto, de Melo and Pugh’s conjecture* | 2017 | M2 [11], p. 2 et 39. Référence pour les constructions perturbatives de bornes inférieures dont relève l’exemple d’égalité. | à verser |
| M. Hernández Rosales, *A global algebraic variety approach to the maximum number of limit cycles in Liénard equations* | 2026 | M2 [7], p. 1–2. Les coefficients de l’exemple proposé au §9 servent au contrôle par changement de variable et comparaison avec l’exemple d’Odani. | à verser |
| K. Odani, *Existence of exactly N periodic solutions for Liénard systems* | 1996 | M2 [12], p. 2. L’exemple 3 identifie après changement de variable les deux cycles d’un exemple concurrent. La borne supérieure générale est établie aux §§2–6. | à verser |
| V. Ovsienko et S. Tabachnikov, *What Is … the Schwarzian Derivative?* | 2009 | M2 [13], p. 24. L’identité du quotient de solutions et la règle de composition déterminent la dérivée schwarzienne de la correspondance des extrémités. | à verser |
| L. Perko, *Differential Equations and Dynamical Systems* | 2001 | M2 [14], p. 4. La dépendance lisse des solutions et la transversalité rendent différentiables les extrémités des demi-orbites. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-143/README.md`](../../../fiches/openai-math-143/README.md)
