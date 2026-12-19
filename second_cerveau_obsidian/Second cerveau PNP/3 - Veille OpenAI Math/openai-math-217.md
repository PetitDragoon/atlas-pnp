---
aliases:
  - "Famille 217 · À basse température, de combien fluctue l’énergie libre d’un verre de spins ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-217/README.md"
---

# Famille 217 · À basse température, de combien fluctue l’énergie libre d’un verre de spins ?

Statut — Lecture ciblée de deux prépublications, appui algébrique aux cycles 17 et 18  
Relevé — 2026-11-28  
Mots-clés — Sherrington–Kirkpatrick, énergie libre, variance, couplages probabilistes, collisions  
Concepts — modele, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 36)

## Questions et réponses

**Comment savoir si les variations de l’énergie libre à basse température suivent une même loi quand le nombre de spins augmente ?** À température fixée, M2 détermine la puissance de la taille qui gouverne l’écart-type du logarithme de la fonction de partition. M1 compare ensuite les tailles entre une valeur donnée et son double avec des erreurs sommables. Après centrage et division par l’écart-type, les moments caractérisent une même loi limite.

**Quelle quantité du verre de spins présente des fluctuations d’ordre $n^{1/6+o(1)}$ ?** Pour chaque température inverse $\beta>1$ fixée, c’est l’écart-type du logarithme de la fonction de partition totale dans le modèle de Sherrington–Kirkpatrick. La variance correspondante est $n^{1/3+o(1)}$.

**Pourquoi deux origines d’une même fonction produisent-elles davantage de collisions que deux fonctions indépendantes ?** Pour l’empreinte $y$, les probabilités de collision correspondantes contribuent $\mathbb E[q_F(y)^2]$ et $(\mathbb E[q_F(y)])^2$. L’excès total est la somme des variances des fréquences $q_F(y)$ entre fonctions. Il peut être nul si ces fréquences sont constantes.

## En mots simples

À chaque nouveau tirage des interactions, le poids total des configurations change. Connaître l’ordre de grandeur des fluctuations de son logarithme laisse ouverte la forme de leur distribution. La preuve compare des systèmes de tailles voisines et borne les erreurs accumulées en passant d’une taille à son double. Ces erreurs sont assez petites pour que les fluctuations, une fois ramenées à une échelle commune, aient une seule loi limite.

## Ce qui a débloqué

- **Familles** — probabilités, compacité et limite
- **Sphère de départ** — physique mathématique
- **Transformation** — Comparer les moments centrés à des tailles successives, puis identifier leur limite commune.
- **Sphère d’accueil** — probabilités
- **Outil** — La comparaison des tailles successives contrôle la constante de variance. — ancrage : « Pour passer de l’exposant de M2 à cette constante, M1 compare les tailles entre $N$ et $2N$ avec des erreurs sommables. »
- **Hypothèse qui rend l’outil applicable** — Le champ extérieur est nul et la température inverse est fixée au-dessus de un pour le système gaussien décrit dans la fiche. — ancrage : « Sans champ extérieur et à température inverse $\beta>1$ fixée, la fonction de partition additionne les poids des $2^n$ configurations. »
- **Forme d’obstacle levé** — Déterminer l’échelle de fluctuation ne suffisait pas à identifier la distribution limite. — ancrage : « Connaître l’ordre de grandeur des fluctuations de son logarithme laisse ouverte la forme de leur distribution. »
- **Ce que l’outil ne donne pas** — La loi est caractérisée par ses moments.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les deux résultats de la famille

On dispose de $n$ spins valant chacun $-1$ ou $1$. Pour chaque paire de spins, on tire une interaction gaussienne standard, indépendamment des autres, soit $n(n-1)/2$ réels aléatoires. Sans champ extérieur et à température inverse $\beta>1$ fixée, la fonction de partition additionne les poids des $2^n$ configurations. Les auteurs étudient de combien son logarithme $F_n$ varie quand on tire un nouvel ensemble d’interactions. L’espérance et la variance portent sur ces tirages.

**M2 établit l’échelle des fluctuations.** Pour tout $1<\beta<\infty$ fixé et tout $\eta>0$, à partir d’un rang $n_0(\beta,\eta)$, l’écart-type de $F_n$ est compris entre $n^{1/6-\eta}$ et $n^{1/6+\eta}$. La probabilité que $|F_n-\mathbb EF_n|$ appartienne au même intervalle tend vers un. La variance vaut donc $n^{1/3+o(1)}$. Pour le logarithme par spin, la division par $n$ donne un écart-type $n^{-5/6+o(1)}$. Ces exposants concernent une température fixe. [M2, p. 1, théorème 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf#page=1)

**M1 identifie une loi limite par ses moments.** Il emploie une somme brute sur les spins, ce qui ajoute $n\log 2$ au logarithme de M2 et préserve les fluctuations centrées. Pour tout $\beta>1$ fixé, $(F_n-\mathbb EF_n)/\operatorname{sd}(F_n)$ converge en loi le long de tous les entiers vers une loi $\nu_\beta$ de moyenne nulle et de variance un. Elle admet un moment exponentiel au voisinage de zéro. De plus, $n^{-1/3}\operatorname{Var}(F_n)\to a_2(\beta)$ avec $0<a_2(\beta)<\infty$. Pour passer de l’exposant de M2 à cette constante, M1 compare les tailles entre $N$ et $2N$ avec des erreurs sommables. La proposition 1.3 caractérise les moments à l’aide de copies finies indépendantes à taille fixée. Les auteurs ne l’identifient à aucune loi nommée. [M1, p. 2–5, théorèmes 1.1–1.2 et proposition 1.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026.pdf#page=3)

## Ce que reprend le laboratoire

**Le mécanisme du manuscrit.** Le lemme 2.12 de M2 compare deux lois conjointes dont les deux marginales conditionnelles coïncident, compte tenu de l’histoire commune autorisée. Dans la différence des espérances du produit, on peut soustraire à chaque facteur sa moyenne conditionnelle. En développant le produit, les autres termes se compensent. Cette identité algébrique s’applique aussi aux lois finies. Les estimations quantitatives faites pour les arbres gaussiens demandent des hypothèses supplémentaires. [M2, p. 14–15, lemme 2.12](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf#page=14)

**Cycle 17 · Deux façons de tirer une empreinte cubique.** On choisit une fonction $F$ uniformément parmi les fonctions distinctes calculables avec le budget de portes fixé. Soit $q_F(y)$ la fréquence de l’empreinte $y$ quand on translate l’origine de cette fonction et $p_y=\mathbb E_F q_F(y)$. Deux origines indépendantes de la même fonction donnent une collision de probabilité $\sum_y\mathbb E_F q_F(y)^2$. Avec deux fonctions indépendantes, elle vaut $\sum_y p_y^2$. Les marginales des empreintes coïncident grâce à la symétrie par translation. Appliqué aux indicatrices de chaque empreinte, le centrage du lemme, ici avec une histoire commune vide, retrouve l’excédent exact $\sum_y\operatorname{Var}_F(q_F(y))$. Le cycle avait déjà établi cette formule. [Dérivation de l’équipe A](../../../laboratoire/03_EXPLORATION/TEAM_A/CYC-0017.md)

À quatre variables et quatre portes, les 13 624 fonctions se répartissent entre deux empreintes d’effectifs 8 360 et 5 264. Pour le score du cycle, égal à deux fois la probabilité de collision moins un à cette taille, les fonctions indépendantes donnent $2(8360^2+5264^2)/13624^2-1=149769/2900209<1/16$. Le calcul sur une fonction partagée donne $1023/1703>1/16$. Changer le couplage change donc le verdict du test. L’estimation des fréquences aux longueurs et aux budgets exigés par C-169 reste ouverte. [Expérience du cycle 17](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

**Cycle 18 · Deux lampes équilibrées.** Dans le montage du laboratoire, $N$ affectations de la formule source, dont $s$ la satisfont, donnent $2N$ états complets. Les deux lampes $U,V$ ont chacune pour moyenne $1/2$. Leur couplage réel donne $\mathbb E[(U-1/2)(V-1/2)]=s/(2N)-1/4$, puisque $s$ états donnent le double allumage. Pour les deux témoins à trois variables, ce produit centré vaut $-3/16$ avec une solution et $-1/4$ avec zéro. Le centrage décrit exactement la quantité qu’il faudrait lire dans les clauses. Il ne fournit pas son coût de calcul. [[2 - Constatations du laboratoire/2026-11-28-deux-lampes-equilibrees|Construction et deux témoins du cycle 18]]

**Verdict.** L’identité de centrage de M2 retrouve la correction de collision du cycle 17 et explique l’information conjointe manquante au cycle 18. L’exposant $1/6$ et la loi limite concernent le modèle gaussien et ne donnent de borne sur aucun de ces deux problèmes de circuits.

**Contrôles effectués.** Lecture ciblée des textes paginés et vérification sur les images PDF des énoncés de M1, p. 3–4, et de M2, p. 1 et 14. Rejeu de la routine du cycle 17 à quatre variables, calcul rationnel des scores et énumération des seize états de chacun des deux témoins du cycle 18. L’index de formalisation fourni pour la révision `3344da59991ed94f9ba711217b29c1d760badfa6` ne répertorie aucun des deux titres. La preuve analytique complète n’a pas été reproduite et cette lecture par un seul intervenant ne constitue pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies de [M1, p. 124–126](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-free-energy-limiting-law-September-24-2026.pdf#page=124), [M2, p. 79–80](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf#page=79), à la révision `3344da59`, et les passages qui emploient ces travaux. Les pages indiquées dans le tableau sont celles des emplois.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Herm Jan Brascamp et Elliott H. Lieb, *On extensions of the Brunn–Minkowski and Prékopa–Leindler theorems, including inequalities for log concave functions, and with an application to the diffusion equation* | 1976 | M1, p. 11, réf. [6]. L’inégalité de variance pour les densités strictement log-concaves donne le contrôle des fluctuations conditionnelles. | à verser |
| Sourav Chatterjee, [*Disorder chaos and multiple valleys in spin glasses*](<https://arxiv.org/abs/0907.3381v4>) | 2009 | M1, p. 119, réf. [7]. L’identité de variance exprime la variance par les recouvrements sous corrélation des désordres. | à verser |
| Partha S. Dey et Taegu Kang, [*Fluctuations of the free energy of the Sherrington–Kirkpatrick model with ferromagnetic interaction*](<https://arxiv.org/abs/2608.25362v1>) | 2026 | M1, p. 119, réf. [13]. La borne sur la différence des deux énergies permet la comparaison avec le modèle à interaction ferromagnétique. | à verser |
| OpenAI, [*The low-temperature Sherrington–Kirkpatrick fluctuation scale*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026/The-low-temperature-Sherrington-Kirkpatrick-fluctuation-scale-September-24-2026.pdf>) | 2026 | M1, p. 122, réf. [19]. Les estimations du compagnon sur les fluctuations permettent de comparer les tailles et d’identifier la loi. | [[3 - Veille OpenAI Math/openai-math-217\|Fiche 217]] |
| András Prékopa, *On logarithmic concave measures and functions* | 1973 | M1, p. 27, réf. [24]. L’intégration des variables auxiliaires préserve la log-concavité de la densité. | à verser |
| Chang-Han Rhee et Peter W. Glynn, *Unbiased estimation with square root convergence for SDE models* | 2015 | M1, p. 32, réf. [25]. L’échantillonnage aléatoire du niveau avec répétition conditionnelle donne l’approximation multiéchelle. | à verser |
| Michael Aizenman, Robert Sims et Shannon L. Starr, [*Extended variational principle for the Sherrington–Kirkpatrick spin-glass model*](<https://doi.org/10.1103/PhysRevB.68.214403>) | 2003 | M2, p. 32, réf. [2]. Le retrait d’un site est repris pour écrire un développement à reste contrôlé. | à verser |
| P. M. Aronow et Patrick Lopatto, [*Quantitative Parisi formulas and fluctuations in the Sherrington–Kirkpatrick model*](<https://arxiv.org/abs/2609.09103v1>) | 2026 | M2, p. 27, réf. [3]. La comparaison variationnelle quantitative est adaptée localement aux unités échantillonnées. | à verser |
| Antonio Auffinger et Wei-Kuo Chen, *On properties of Parisi measures* | 2015 | M2, p. 48, réf. [4]. Les identités de moments sont spécialisées à la diffusion du modèle. | à verser |
| Antonio Auffinger et Wei-Kuo Chen, [*The Parisi formula has a unique minimizer*](<https://doi.org/10.1007/s00220-014-2254-z>) | 2015 | M2, p. 55, réf. [5]. Le contrôle stochastique et la stricte convexité donnent la caractérisation du minimiseur. | à verser |
| Francesco Guerra, [*Broken replica symmetry bounds in the mean field spin glass model*](<https://doi.org/10.1007/s00220-002-0773-5>) | 2003 | M2, p. 3, réf. [13]. L’interpolation gaussienne fournit le cadre de comparaison pour les arbres de la preuve. | à verser |
| Francesco Guerra et Fabio L. Toninelli, *The thermodynamic limit in mean field spin glass models* | 2002 | M2, p. 3, réf. [14]. La comparaison par interpolation entre tailles est reprise dans la construction hiérarchique. | à verser |
| Aukosh Jagannath et Ian Tobasco, *Some properties of the phase diagram for mixed p-spin glasses* | 2017 | M2, p. 48, réf. [15]. Le calcul des moments est repris sous sa forme de diffusion. | à verser |
| Patrick Lopatto, [*Full replica symmetry breaking in the Sherrington–Kirkpatrick model*](<https://arxiv.org/abs/2607.11756v3>) | 2026 | M2, p. 56, réf. [17]. Le support plein de la mesure et l’identité sur ce support fixent la condition initiale. | à verser |
| David Ruelle, [*A mathematical reformulation of Derrida’s REM and GREM*](<https://doi.org/10.1007/BF01210613>) | 1987 | M2, p. 3, réf. [24]. Les cascades à ancêtres communs fournissent le modèle des arbres finis construits dans la preuve. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-217/README.md`](../../../fiches/openai-math-217/README.md)
