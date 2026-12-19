---
aliases:
  - "Famille 073 · Les distances déterminées par un ensemble fractal"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-073/README.md"
---

# Famille 073 · Les distances déterminées par un ensemble fractal

Statut — Appui méthodologique à une estimation du cycle 17. Son seuil de collision reste ouvert.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Falconer, dimension de Hausdorff, distances euclidiennes, collisions, profil cubique  
Concepts — comptage, borne, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 22)

## Questions et réponses

**Comment montrer que les distances entre les points d’un compact occupent une longueur positive dès que sa dimension dépasse la moitié de celle de l’espace ?** La preuve compte à plusieurs échelles les paires dont les distances sont presque égales. Les estimations sur les directions et les fréquences produisent une mesure absolument continue de masse non nulle sur les distances.

**Quelle collision est la plus probable entre deux empreintes indépendantes de même loi, avec ou sans décalage XOR fixé ?** La collision sans décalage majore toute collision décalée. Cauchy–Schwarz compare la loi des profils à sa permutation par le XOR, qui conserve la somme des carrés.

**Le théorème de distance de Falconer borne-t-il numériquement cette somme de carrés pour des petits circuits ?** Il donne une longueur positive à l’ensemble des distances d’un compact de dimension supérieure à la moitié de la dimension ambiante. La distribution discrète des profils au budget de portes reste à estimer.

## En mots simples

Deux paires de points différentes peuvent donner la même distance. Une multitude de paires ne garantit donc pas à elle seule que leurs distances occupent une longueur positive. On compte les distances presque égales avec des tolérances de plus en plus fines et on tient compte des directions des paires. Il reste sur les distances une masse positive qui ne peut se concentrer sur un ensemble de longueur nulle.

## Ce qui a débloqué

- **Familles** — décomposition, spectral
- **Sphère de départ** — géométrie et topologie
- **Transformation** — Passer de la longueur de l’ensemble des distances à la construction d’une mesure absolument continue de masse non nulle portée par cet ensemble.
- **Sphère d’accueil** — analyse
- **Outil** — Contrôler directions et fréquences pour produire une mesure absolument continue sur les distances. — ancrage : « Les estimations sur les directions et sur les fréquences permettent finalement de construire une mesure de masse non nulle, portée par les distances d’origine et absolument continue. »
- **Hypothèse qui rend l’outil applicable** — Exiger que la dimension du compact soit strictement supérieure à la moitié de la dimension ambiante. — ancrage : « Il donne une longueur positive à l’ensemble des distances d’un compact de dimension supérieure à la moitié de la dimension ambiante. »
- **Forme d’obstacle levé** — Tenir compte des répétitions de distances en comparant des paires à une même échelle. — ancrage : « Une étape compte avec leurs poids deux paires dont les distances sont presque égales. »
- **Ce que l’outil ne donne pas** — Les deux points du compact varient librement et l’hypothèse sur la dimension est stricte.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Manuscrit · De la dimension d’un ensemble à la longueur de ses distances

Dans le plan, imaginons un compact dont la dimension de Hausdorff dépasse un. Si l’on choisit librement deux de ses points et que l’on reporte leur distance sur une droite graduée, quelle longueur totale occupent les valeurs obtenues ? L’unique manuscrit de la famille affirme que cette longueur est strictement positive. En toute dimension entière $d\ge 2$, pour **tout** compact $E\subset\mathbb R^d$ tel que $\dim_H E>d/2$, l’ensemble $\Delta(E)=\{|x-y|:x,y\in E\}$ a une mesure de Lebesgue unidimensionnelle strictement positive. L’égalité au seuil et le cas où l’on exige un point de départ fixe restent hors de l’énoncé. La donnée est un compact mathématique, sans taille d’encodage finie spécifiée. [M1, p. 2, théorème 1.1 et p. 3, § 1.1] [Prépublication d’OpenAI, 23 septembre 2026, version figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf)

La preuve suit des paires de points sur plusieurs échelles. Une étape compte avec leurs poids deux paires dont les distances sont presque égales. Les estimations sur les directions et sur les fréquences permettent finalement de construire une mesure de masse non nulle, portée par les distances d’origine et absolument continue. Cet ensemble de distances a donc une longueur positive. [M1, p. 4, § 1.4, p. 47, définition 9.1, et p. 63, proposition 11.5]

## Du lemme de collision au cycle 17

**Fait du manuscrit.** Pour une mesure positive finie sur la droite et une largeur $\varepsilon>0$, le lemme 9.3 répartit la masse entre les intervalles $[j\varepsilon,(j+1)\varepsilon)$, de masses $b_j$. Pour tout décalage entier $h$, Cauchy–Schwarz donne $\sum_j b_j b_{j+h}\le\sum_j b_j^2$. Pour deux mesures de masses par intervalle $b_j,c_j$, la même preuve majore le produit croisé par $(\sum_j b_j^2\sum_j c_j^2)^{1/2}$. Dans l’application aux distances, plusieurs décalages entiers peuvent correspondre à une tolérance donnée. [M1, p. 48, lemme 9.3, preuve de (9.4)–(9.6)]

**Fait du laboratoire.** Le cycle 17 tire avec remise deux fonctions indépendantes, uniformément parmi les fonctions booléennes distinctes calculables avec au plus $m$ portes binaires sur $n$ entrées. Leur empreinte $Y$ est un mot de $k=\lfloor(n-2)/2\rfloor$ coefficients cubiques. Si $p_y=\Pr(Y=y)$, la probabilité de collision exacte est $\sum_y p_y^2$. Le cycle demande si son excès normalisé $X=2^k\sum_y p_y^2-1$ est au plus $1/16$ à des tailles arbitrairement grandes pour chacun des calendriers prescrits. [Énoncé du cycle 17](../../../laboratoire/01_PROBLEM/cycle-0017/spec.md) · [Bilan et décision](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Inférence de transfert.** Prenons comme classes les mots binaires et comme décalage l’addition bit à bit modulo deux d’un mot fixe $h$. Cette addition permute les classes. Le calcul du lemme donne alors $\Pr(Y(F)=Y(G)\oplus h)=\sum_y p_y p_{y\oplus h}\le\sum_y p_y^2$. Il éclaire aussi une étape déjà acquise du cycle. Si $q_F$ est la loi des empreintes aux origines translatées d’une même fonction, le cycle établit $p=\mathbb E_F q_F$. L’inégalité croisée du lemme, appliquée aux lois $q_F,q_G$ puis moyennée, donne $\sum_y p_y^2\le\mathbb E_F\sum_y q_F(y)^2$. Le cycle calcule en outre la différence exacte par une variance. Pour borner $X$, il manque encore le contrôle quantitatif de la répartition des fonctions entre les mots. [Démonstration du cycle 17, § 1](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0017.md)

**Contrôle numérique.** À $n=m=4$, les deux classes du bit observé contiennent 8 360 et 5 264 fonctions. Sur deux tirages, les collisions sans décalage ont pour probabilité $(8360^2+5264^2)/13624^2=1524989/2900209$. Après inversion du bit sur le second tirage, cette probabilité descend à $2\cdot8360\cdot5264/13624^2=1375220/2900209$. La première fraction redonne $X=149769/2900209<1/16$. Cette taille est hors calendrier. [Effectifs de l’expérience locale](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

## Verdict et vérifications

Le calcul par classes du lemme 9.3 appuie la comparaison des collisions du cycle 17. L’estimation géométrique qui fait gagner une puissance dans le manuscrit repose sur la distribution des directions de points euclidiens. Une estimation correspondante sur les empreintes cubiques de la population entière reste à établir.

Lecture ciblée du texte paginé de M1 (64 pages), avec contre-lecture du seuil strict, des deux points libres et du sens des inégalités. Les passages des pages PDF 2, 48 et 63 ont été contrôlés sur des rendus à 200 dpi. Les fractions ont été recalculées à partir des effectifs publiés par le laboratoire. L’index Lean fourni recense la déclaration `OAI.PlanarFalconer.mainTarget_proved` sous `PlanarFalconer`. Cette entrée concerne la cible plane. La compilation par un tiers et la formalisation de l’énoncé en toute dimension ne sont pas attestées par ce contrôle. Aucune compilation locale ni revue indépendante de la démonstration intégrale n’a été réalisée pour cette fiche.

## Travaux antérieurs employés

Liste établie d’après les notices bibliographiques de [M1, p. 63–64](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=63) et les passages qui les emploient. Les pages indiquées dans le tableau sont celles des PDF.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| K. J. Falconer, *On the Hausdorff dimensions of distance sets* | 1985 | Donne l’argument de seuil classique utilisé dans le cas de grande dimension de la mesure. [M1, p. 24, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=24) | à verser |
| Gerald B. Folland, *Real Analysis: Modern Techniques and Their Applications* | 1999 | Identifie par dualité la densité de la mesure limite. [M1, p. 26, réf. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=26) | à verser |
| Tamás Keleti et Pablo Shmerkin, *New bounds on the dimensions of planar distance sets* | 2019 | Décompose la mesure en classes régulières aux échelles dyadiques. [M1, p. 7, réf. 12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=7) | à verser |
| L. H. Loomis et H. Whitney, *An inequality related to the isoperimetric inequality* | 1949 | Borne la taille d’un ensemble discret par les tailles de ses projections coordonnées. [M1, p. 15, réf. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=15) | à verser |
| Pertti Mattila, *Geometry of sets and measures in Euclidean spaces: Fractals and rectifiability* | 1995 | Relie l’énergie des mesures à une intégrale de Fourier pondérée. [M1, p. 26, réf. 17](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=26) | à verser |
| Tuomas Orponen, *On the dimension and smoothness of radial projections* | 2019 | Donne l’argument d’énergie adapté pour borner les projections radiales. [M1, p. 25, réf. 19](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=25) | à verser |
| Tuomas Orponen et Pablo Shmerkin, *On the Hausdorff dimension of Furstenberg sets and orthogonal projections in the plane* | 2023 | Fournit l’estimation d’incidences plane servant au contrôle des tubes. [M1, p. 11, réf. 20](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=11) | à verser |
| Tuomas Orponen, Pablo Shmerkin, Hong Wang, *Kaufman and Falconer estimates for radial projections and a continuum version of Beck’s Theorem* | 2024 | Donne la formulation par tubes fins de l’estimation d’incidences. [M1, p. 11, réf. 21](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=11) | à verser |
| Kevin Ren, *Discretized radial projections in ℝᵈ* | 2023 | Quantifie l’élimination des plaques trop chargées. [M1, p. 27, réf. 22](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=27) | à verser |
| Pablo Shmerkin, *A non-linear version of Bourgain’s projection theorem* | 2023 | Localise les plaques lourdes avant l’estimation radiale. [M1, p. 27, réf. 23](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=27) | à verser |
| Pablo Shmerkin et Hong Wang, *On the distance sets spanned by sets of dimension d/2 in ℝᵈ* | 2025 | Fait intervenir les profils d’échelles dans l’amélioration itérée des bornes radiales. [M1, p. 21, réf. 24](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=21) | à verser |
| Leon Simon, *Introduction to geometric measure theory* | 2014 | Justifie le passage à la limite des mesures de Radon restreintes. [M1, p. 26, réf. 25](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Falconer-distance-conjecture-in-all-dimensions-September-23-2026/paper.pdf#page=26) | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-073/README.md`](../../../fiches/openai-math-073/README.md)
