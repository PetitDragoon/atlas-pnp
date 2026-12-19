---
aliases:
  - "Famille 376 · Quand un écoulement visqueux exécute un programme"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-376/README.md"
---

# Famille 376 · Quand un écoulement visqueux exécute un programme

Statut — Appui local au contrôle des états partagés de CYC-0040. Réalisation effective de la question de CYC-0018 dans un fluide. Complexité de décision ouverte.  
Relevé — 2026-11-28  
Mots-clés — Navier–Stokes forcé, problème de l’arrêt, calcul réversible, historique, états partagés  
Concepts — decision, modele, verification, transfert, uniforme
Repasse — 2026-12-03, GPT (repasse complète, lot 51)

## Questions et réponses

**Peut-on faire entrer une particule dans une zone donnée exactement quand un programme finit son calcul ?** Une construction traduit le programme et son entrée en une force calculable appliquée à un fluide initialement au repos. Dans la première réalisation, la particule entre dans la bande fixée si et seulement si le calcul s’arrête.

**Comment le flot de Navier–Stokes forcé permet-il d’observer l’arrêt d’une machine ?** Une construction compile la machine et son entrée en une force calculable. La trajectoire de la particule désignée entre dans la bande de détection exactement quand la machine s’arrête.

**Quels codes d’état partagé se contredisent sur le mot 0101 ?** Le chemin autorise 01 et 10, de codes 5/9 et 7/9. Le bloc de liaisons impose 00, de code 4/9. L’injectivité du codage permet de constater que les deux ensembles sont disjoints.

## En mots simples

On veut reconnaître la fin d’un calcul en regardant passer une goutte. La difficulté est qu’une instruction peut effacer une information, alors que le mouvement de la goutte garde la trace de son passé. Une coordonnée supplémentaire peut conserver quelle instruction a été exécutée. Une fois la force choisie, la goutte atteint la zone prévue exactement lorsque le programme s’arrête, quel que soit le temps qu’il met.

## Ce qui a débloqué

- **Familles** — réduction, construction
- **Sphère de départ** — logique et preuve
- **Transformation** — Traduire la table et l’entrée d’une machine en une force et son arrêt en une observation du fluide.
- **Sphère d’accueil** — équations et dynamique
- **Outil** — Compiler la description de la machine en un programme d’évaluation de la force et de ses dérivées. — ancrage : « Le compilateur produit un programme fini qui évalue la force et ses dérivées à une précision rationnelle demandée. »
- **Hypothèse qui rend l’outil applicable** — La viscosité est positive et calculable, fixée avant la compilation. — ancrage : « On fixe d’abord une viscosité positive calculable. »
- **Forme d’obstacle levé** — Conserver le choix de l’instruction même quand deux mises à jour ont la même image dans le plan. — ancrage : « Sur le tore unité, une troisième coordonnée mémorise l’instruction exécutée quand deux mises à jour planes peuvent aboutir à la même image. »
- **Ce que l’outil ne donne pas** — Dans la réduction sur les clauses, l’observation est sans horizon et le procédé ne borne pas le temps de décision par un polynôme.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontre la famille

Peut-on lire la fin d’un calcul en regardant où va une goutte de fluide ? Oui, si l’on choisit la force appliquée au fluide à partir du programme et de son entrée. Un compilateur décrit par avance toutes les instructions, y compris celles que l’exécution n’empruntera jamais. La goutte atteint une région fixée si et seulement si la machine s’arrête. Un algorithme qui répondrait toujours à cette question pour les forces de M1 déciderait donc l’arrêt de toute machine. Le fluide part du repos et sa solution reste lisse dans ces exemples. La régularité pour des données de Navier–Stokes quelconques est une autre question. [M1, p. 2, théorème 1.1 et p. 12, corollaire 4.2]

L’entrée discrète est la description finie d’une machine déterministe et d’un mot : sa longueur comprend la table et le mot. On fixe d’abord une viscosité positive calculable. Le compilateur produit un programme fini qui évalue la force et ses dérivées à une précision rationnelle demandée. L’événement quantifie sur **tout le temps futur**, sans date limite. Calculer une force à précision donnée et décider si l’observation arrivera un jour sont deux opérations distinctes. Aucune borne polynomiale en la longueur de l’entrée et la précision demandée n’intervient dans cette réduction. [M1, p. 2, théorème 1.1 ; M3, p. 2, définition précédant le théorème 1.1]

## Neuf réalisations et leurs hypothèses

1. **M1 · Cisaillements.** Sur le tore plat unité, la force est de moyenne nulle et de divergence nulle. À partir de l’instant 1, elle répète avec période 1 un mécanisme dépendant uniquement de la machine. La particule issue de $(1/8,3/8,1/2)$ atteint la bande $1/2<x<1$ exactement en cas d’arrêt, y compris si la machine est déjà arrêtée à l’initialisation. La pression est nulle. [M1, p. 2, théorème 1.1] [PDF de M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/manuscript.pdf)

2. **M2 · Conserver la branche choisie.** Sur le tore unité, une troisième coordonnée mémorise l’instruction exécutée quand deux mises à jour planes peuvent aboutir à la même image. La particule part cette fois de $(1/8,3/8,0)$. Elle atteint $1/2<x<1$ exactement en cas d’arrêt. Pour chaque dérivée mixte de la force et de la vitesse, le supremum spatial est à la fois borné et de carré intégrable en temps. Les constantes peuvent dépendre de l’instance et de l’ordre de dérivation. [M2, p. 3, théorème 1 et équations (2)–(3) ; p. 6, figure 1] [PDF de M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026/manuscript.pdf)

3. **M3 · Une force qui devient stationnaire.** Sur le tore unité, la force de moyenne nulle devient indépendante du temps pour $t\geq1$. Toutes ses dérivées sont bornées. Une coordonnée spatiale donne la phase des instructions successives. En partant de $(1/4,1/4,0)$, la particule atteint $1/32<Y<1/8$ exactement en cas d’arrêt. La solution issue du repos est unique dans la classe classique précisée sur chaque intervalle fini. [M3, p. 2, théorème 1.1] [PDF de M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf)

4. **M4 · Initialisation périodique et action sur un plan.** La force de divergence et de moyenne nulles peut être de période 1 dès l’instant 0. Le départ est $(1/4,1/2,1/4)$ et la bande détectrice $1/2<x_1<7/8$. Un second théorème réalise sur le plan de hauteur 2 des applications affines diagonales positives rationnelles entre rectangles fermés de sommets rationnels dans $[2,3]^2$. Les sources sont séparées entre elles, les cibles entre elles. Une cible peut recouper une source. L’action transverse compense une variation d’aire sur le plan. [M4, p. 2, théorèmes 1.1 et 1.2] [PDF de M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Geometric-Programs-for-Solenoidal-Forcing-September-27-2026/manuscript.pdf)

5. **M5 · Un historique parmi les lettres de travail.** La force générale sur le tore unité est de moyenne nulle et devient périodique de période 1 pour $t\geq1$. Son motif répété dépend de la table seule. Seule l’impulsion de chargement utilise le mot. La particule issue de $(1/8,1/4,1/4)$ atteint $1/2<x_1<1$ exactement en cas d’arrêt. Ce premier processeur intercale les traces des anciennes instructions entre les lettres et utilise une troisième échelle pour conserver le volume. [M5, p. 2, théorème 1.1] [PDF de M5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/manuscript.pdf)

6. **M6 · Une force qui s’éteint rapidement.** Dans l’espace euclidien à trois dimensions, force et vitesse sont supportées pour tout temps dans $[-2,1]\times[-1,2]\times[-1,1]$. Pour chaque dérivée mixte et tout entier $J\geq0$, le produit de sa norme par $(1+t)^J$ reste borné. La particule issue de l’origine traverse $x_1<-1$ exactement en cas d’arrêt. Les anciens codes persistent à des échelles plus grossières. Les étapes occupent des intervalles de temps unité successifs. [M6, p. 4, théorème 3.1 ; p. 8, fin du §3.6] [PDF de M6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf)

7. **M7 · Lire directement la vitesse.** Deux constructions détectent l’arrêt sans suivre une particule. Sur le tore unité, il existe un temps et un point de la bande $1/32<y<1/8$ où la composante verticale $u_3$ dépasse strictement $1/2$ exactement en cas d’arrêt. Les bornes sur les dérivées de la force portent sur chaque intervalle de temps fini. Sur $\mathbb R^2\times\mathbb T$, l’événement est que l’intégrale de $u_3$ sur la région $X_2>0$, coordonnée périodique entière comprise, dépasse strictement $1/2$ à un certain temps. Les dérivées de cette seconde force sont globalement bornées, son support horizontal est compact sur chaque intervalle fini. [M7, p. 1, équations (2)–(3) ; p. 2, théorème 1.1] [PDF de M7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/manuscript.pdf)

8. **M8 · Ralentir l’horloge.** Une horloge logarithmique parcourt un temps de calcul non borné à une vitesse décroissante. Dans $\mathbb R^3$, sous support spatial compact fixe et à pression nulle, chaque dérivée d’ordre temporel $j$ et d’ordre spatial quelconque fixé de la force ou de la vitesse est bornée en norme supremum par $C_{j,\alpha}(1+t)^{-1-j}$, où $\alpha$ indique les dérivations spatiales. Depuis l’origine, l’entrée dans $x_1<-1$ équivaut à l’arrêt. [M8, p. 1, théorème 1.1 ; p. 5, lemme 3.1] [PDF de M8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/manuscript.pdf)

9. **M9 · Déplacer des boîtes pleines.** Pour deux familles de boîtes solides rationnelles à côtés positifs, disjointes à l’intérieur de chaque famille, toute correspondance affine diagonale positive entre boîtes appariées dont le produit des trois facteurs vaut 1 se réalise par un écoulement incompressible sur un voisinage de chaque boîte source. Un enregistreur à trois piles exploite cette conservation du volume. La particule issue de $(4,0,0)$ entre dans le cube ouvert $(-1,2)^3$ exactement en cas d’arrêt. Force et vitesse ont un support spatial compact et une période 1 après le chargement. [M9, p. 10–11, théorème 3.4 ; p. 12, théorème 4.1] [PDF de M9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/manuscript.pdf)

## Un calcul qui se transporte au témoin de CYC-0040

**Dans M2.** Avec $J$ branches numérotées de 1 à $J$ et $\Lambda=J+1$, après $n$ instructions de numéros $j_0,\ldots,j_{n-1}$, la coordonnée vaut $z_n=\sum_{i=0}^{n-1}j_i\Lambda^{-i-1}$. Multiplier par $\Lambda^n$ donne un entier dont l’écriture en base $\Lambda$ restitue chaque instruction. Une fois le chiffre suivant ajouté, la partie fractionnaire de $\Lambda^n z_{n+1}$ vaut $j_n/\Lambda$. On peut donc agir selon la dernière branche tout en conservant la distinction entre deux passés. [M2, p. 3, équations (2)–(3)]

**Dans le laboratoire.** Le cycle 40 joint deux blocs de clauses sur les mêmes fils privés $y_1,y_2$. Pour le mot public $0101$, le chemin accepte les couples $01,10$ car $y_2=y_1\mathbin\oplus1$. Le bloc de liaisons accepte seulement $00$, car ses deux fils doivent égaler le premier bit public, qui vaut zéro. Les blocs ont chacun un témoin. Ils n’en ont aucun en commun. [Rapport de CYC-0040](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md) · [Fichier des 19 clauses](../../../laboratoire/07_EXPERIMENTS/CYC-0040/chemin-deux-liaisons.cnf)

**Inférence de transfert.** Pour coder un état partagé, prenons les deux branches de M2, les chiffres $1+b$ pour un bit $b$, et la même convention d’ordre des fils des deux côtés. Les codes des couples $00,01,10,11$ valent respectivement $4/9,5/9,7/9,8/9$. Les codes admis par le chemin sont donc $\{5/9,7/9\}$ et ceux du bloc de liaisons $\{4/9\}$. Leur intersection vide certifie le NON. À longueur fixée, l’injectivité de l’écriture en base 3 prouve qu’intersecter ces codes revient exactement à comparer les affectations sur les fils partagés. La traduction exige que ces fils soient déjà identifiés. À $s$ fils elle distingue $2^s$ mots et ne borne pas le coût de construction de l’ensemble admis. Le rapport local établit séparément quand une représentation symbolique évite cette énumération. [Garantie de remplacement et coûts](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0040.md)

**Autre conséquence, pour CYC-0018.** Fixons une machine qui lit le montage et les noms de deux lampes, énumère les affectations, s’arrête dès qu’elle satisfait toutes les clauses avec les deux lampes allumées et boucle si elle épuise la liste. En appliquant M1 à cette machine fixe, seul le chargement dépend de l’instance. L’entrée de la particule dans la bande équivaut à la coïncidence recherchée. Pour le montage construit par le cycle à partir d’une formule $F$, elle équivaut donc à l’existence d’une solution de $F$. On transfère le verdict OUI/NON. La trajectoire ne restitue pas le nombre de doubles allumages et l’énumération peut examiner toutes les affectations. Le cycle demande un décideur polynomial en la longueur des clauses. [Démonstration de CYC-0018](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0018.md)

## Contrôles et verdict

Lecture ciblée sur la révision `3344da59991ed94f9ba711217b29c1d760badfa6`. La pagination des neuf PDF correspond aux textes fournis. J’ai confronté les énoncés cités aux textes paginés et examiné en image les passages de M1 p. 2, M2 p. 3, M3 p. 2, M4 p. 2, M5 p. 2, M6 p. 4, M7 p. 1–2, M8 p. 1 et M9 p. 11–12, rendus à 200 ppp. La contre-lecture a porté sur la portée temporelle des bornes, le sens des seuils, l’information gardée dans le code et l’absence d’horizon de décision. L’énumération des $2^9=512$ affectations du DIMACS de CYC-0040 redonne, sur 16 mots publics, 12 OUI sans liaison ajoutée, 12 avec chacune isolément et 6 avec les deux. Le calcul rationnel des quatre étiquettes donne le certificat ci-dessus. Je n’ai simulé aucun écoulement. L’index Lean fourni ne répertorie aucun des neuf titres. Aucune compilation Lean locale ni relecture indépendante de cette fiche.

**Verdict.** Le registre de M2 donne un certificat exact d’incompatibilité sur les fils partagés de CYC-0040. M1 permet de représenter la coïncidence de CYC-0018 par l’entrée d’une particule dans une bande. Le premier transfert suppose les fils connus, le second laisse ouvert le coût de la décision sur les clauses.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des neuf manuscrits liés dans « Neuf réalisations et leurs hypothèses » et leurs renvois de preuve. Les quatre dernières entrées sont des emprunts entre manuscrits de la famille. M7 et M8 distinguent le théorème de détection et son application au processeur plan.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. M. Turing, *On computable numbers, with an application to the Entscheidungsproblem* | 1936 | M1 [8] · La section 8 donne l’indécidabilité de l’impression d’un symbole, ramenée à l’arrêt pour conclure à l’indécidabilité de l’observation (M1, cor. 4.2). | à verser |
| R. Landauer, *Irreversibility and heat generation in the computing process* | 1961 | M1 [5] · La section 3 motive la conservation de l’information qu’une instruction effacerait, principe repris dans les enregistreurs. | à verser |
| C. H. Bennett, *Logical reversibility of computation* | 1973 | M1 [1] · Les équations 9 à 11 conservent le numéro de l’instruction sur un historique. M1 et M2 adaptent ce mécanisme à leurs registres. | à verser |
| C. Moore, *Unpredictability and undecidability in dynamical systems* | 1990 | M2 [7] · Le codage positionnel des symboles transforme les instructions en applications affines dans les constructions M2 et M3. | à verser |
| C. Moore, *Generalized shifts: unpredictability and undecidability in dynamical systems* | 1991 | M1 [7] · Le lemme 0 et la section 6 donnent le codage des préfixes et la suspension d’une application en un flot, repris notamment dans M1, M3 et M8. | à verser |
| R. Cardona, E. Miranda, D. Peralta-Salas et F. Presas, *Constructing Turing complete Euler flows in dimension 3* | 2021 | M1 [3] · La prop. 5.1 est l’antécédent du déplacement de rectangles par contraction, transport et expansion (M1, M5 et M9). | à verser |
| J. Leray, *Sur le mouvement d’un liquide visqueux emplissant l’espace* | 1934 | M1 [6] · La comparaison d’énergie des différences de solutions (§ 18) donne l’unicité dans la classe de solutions considérée par chaque construction. | à verser |
| Donald G. Aronson, *Non-negative solutions of linear parabolic equations* | 1968 | M7 [1] · M7 renvoie au cadre des noyaux paraboliques et du principe du maximum pour lire la vitesse. Les estimations quantitatives de détection sont établies sur place. | à verser |
| OpenAI, *Finite Instructions and Solenoidal Shear Flows* | 2026 | M4 [10] · M4 importe le th. 3.2 de M1 sur les cisaillements de rectangles. M5 reprend l’enregistreur et l’invariant du lem. 2.1. | [[3 - Veille OpenAI Math/openai-math-376\|Famille 376, réalisations]] |
| OpenAI, *A Fixed Particle Test for Computation in a Forced Viscous Flow* | 2026 | M6 [9] · M6 emploie le lem. 1 de M2 pour la projection périodique effective et son lem. 3 pour la réalisation et l’unicité. M7 reprend aussi ce dernier lemme. | [[3 - Veille OpenAI Math/openai-math-376\|Famille 376, réalisations]] |
| OpenAI, *Universal Computation with Eventually Stationary Navier–Stokes Forcing* | 2026 | M7 [12] · M7 importe le compilateur et la réalisation plane de M3. M9 applique au § 15.2 son processeur plan et son horloge spatiale. | [[3 - Veille OpenAI Math/openai-math-376\|Famille 376, réalisations]] |
| OpenAI, *Velocity-Field Detection of Computation in Forced Navier–Stokes Flows* | 2026 | M8 [10] · Au § 7.5, M8 applique le th. 3.1 de M7 à son processeur plan pour détecter le calcul par une composante de la vitesse. | [[3 - Veille OpenAI Math/openai-math-376\|Famille 376, réalisations]] |

## Liens Obsidian

- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-376/README.md`](../../../fiches/openai-math-376/README.md)
