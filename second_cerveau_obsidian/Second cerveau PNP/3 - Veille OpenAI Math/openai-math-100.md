---
aliases:
  - "Famille 100 · Couvrir un tétraèdre sous la borne de la demi-aire"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-100/README.md"
---

# Famille 100 · Couvrir un tétraèdre sous la borne de la demi-aire

Statut — Lecture ciblée des quatre manuscrits. Appui local sur un franchissement de seuil.  
Relevé — 2026-11-28  
Mots-clés — tétraèdre, projection orthogonale, couverture finie, franchissement de seuil, taille de circuit  
Concepts — borne, recherche, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 25)

## Questions et réponses

**Peut-on couvrir tout un tétraèdre régulier avec un nombre fini de cylindres dont les bases coûtent ensemble moins de la moitié de sa plus petite ombre ?** Oui. En inclinant des morceaux de la couverture initiale, on économise de l’aire de projection. On fixe d’abord cette économie, puis on choisit le découpage assez fin pour que le coût ajouté reste inférieur au gain.

**Peut-on localiser un franchissement du budget sur un chemin de coûts qui redescend parfois ?** Oui, si le chemin est accessible par indice et si le test de seuil est exact. En gardant deux extrémités de statuts opposés, on localise par dichotomie deux voisins qui encadrent le seuil.

**Quelles fenêtres de coût le saut borné impose-t-il aux deux repères du cycle 31 ?** Pour les couples (10,29) et (11,84), le coût prédécesseur appartient respectivement à [20,29] et [74,84]. La borne sur le saut provient du cycle.

## En mots simples

Deux cylindres suffisent à couvrir le solide et donnent un coût de référence. Si on découpe leurs bases et qu’on incline les morceaux, leur aire projetée diminue. Des trous risquent alors de s’ouvrir entre morceaux voisins. On les couvre en élargissant certaines bases et en choisissant la finesse du découpage après l’inclinaison. La dépense supplémentaire reste inférieure à l’économie et tout le solide reste couvert.

## Ce qui a débloqué

- **Familles** — construction, approximation
- **Sphère de départ** — géométrie et topologie
- **Sphère d’accueil** — géométrie et topologie
- **Outil** — Incliner les secteurs des bases pour diminuer leur aire projetée. — ancrage : « En subdivisant les bases initiales, on peut incliner chaque secteur pour réduire son aire projetée. »
- **Hypothèse qui rend l’outil applicable** — Dans M3, fixer d’abord une inclinaison dont le gain dépasse la dépense d’élargissement. — ancrage : « La première construction choisit un champ de pentes lisse, puis une inclinaison pour laquelle l’économie de projection excède le coût de l’élargissement des bases. »
- **Forme d’obstacle levé** — Discrétiser la famille de directions sans consommer toute l’économie déjà acquise. — ancrage : « À inclinaison fixée, M2 permet de choisir deux erreurs de discrétisation dont la somme est inférieure au gain acquis. »
- **Ce que l’outil ne donne pas** — Dans le transfert au chemin de coûts, repérer un franchissement suppose que le chemin et son test soient accessibles.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi de M1 à M4, y compris les résultats de M2 que M3 applique après avoir fixé le gain d’aire.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Károly Bezdek, *Tarski’s plank problem revisited* | 2009 | M3, p. 4. La couverture d’égalité par deux cylindres, rapportée au § 3, est la configuration que les auteurs perturbent. [M3, réf. 1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf#page=23) | à verser |
| Károly Bezdek et Alexander E. Litvak, *Covering convex bodies by cylinders and lattice points by flats* | 2009 | M1, p. 3, et M3, p. 2. L’invariance affine du coût directionnel transporte la couverture du tétraèdre régulier à tout tétraèdre non dégénéré. [M3, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf#page=23) | à verser |
| Horst Martini, *Convex polytopes whose projection bodies and difference sets are polars* | 1991 | M1, p. 4, M3, p. 3 et 21, M4, p. 5. La formule par les aires des faces donne l’aire de l’ombre de référence. [M3, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf#page=23) | à verser |
| Mihail Kolountzakis, *Lattice tilings by cubes: Whole, notched and extended* | 1998 | M2, p. 3–4. Le pavage signé donne aussi le recouvrement par carrés dans le cas affine de produit positif. Le manuscrit traite directement les bords et le produit nul. [M2, réf. 3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf#page=12) | à verser |
| Alfred Tarski, *A lattice-theoretical fixpoint theorem and its applications* | 1955 | M2, p. 3–4. La recherche d’un carré couvrant le point se ramène à un point fixe sur une chaîne finie. [M2, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf#page=12) | à verser |
| OpenAI, *Finite cylinder approximation of ruled sets* | 2026 | M3, p. 7, 10–12 et 15–21. Les résultats d’approximation de M2 rendent les couvertures finies une fois le gain d’aire acquis. [M3, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf#page=23) | [Famille 100](#les-quatre-manuscrits) |
| Horst Martini et B. Weissbach, *On quermasses of simplices* | 1992 | M4, annexe A, p. 13. L’identité entre longueur de corde et aire projetée sert aux changements de coordonnées de l’annexe D. [M4, réf. 6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/main.pdf#page=28) | à verser |
| Lothar Heinrich, *Lower and upper bounds for chord power integrals of ellipsoids* | 2014 | M3, p. 22, et M4, p. 13. La source précise la constante de cette identité du simplexe et son attribution. Les manuscrits en redonnent un calcul. [M4, réf. 4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/main.pdf#page=28) | à verser |

## Les quatre manuscrits

Un cylindre s’obtient en faisant glisser une base plane le long d’une droite perpendiculaire. Pour couvrir un solide, on peut choisir plusieurs directions. On paie l’aire de chaque base, même si deux cylindres se recouvrent. Quelle est la dépense minimale ? Pour un tétraèdre régulier, deux cylindres parallèles à deux arêtes opposées coûtent exactement la moitié de sa plus petite ombre orthogonale, d’aire $A_{\min}$. M1, M3 et M4 construisent des couvertures strictement moins coûteuses. M2 explique comment remplacer certaines familles continues de segments par un nombre fini de cylindres en maîtrisant l’aire ajoutée. [M1, p. 1–3, introduction et théorème 1.1]

**M1 — Une construction dont on connaît la taille.** Pour le tétraèdre régulier d’arête 2, $A_{\min}=\sqrt 2$. Pour tout $0<\varepsilon\le 1/2000$, il existe une couverture par $2\lceil 2/\varepsilon^2\rceil$ cylindres à bases triangulaires compactes. Le rapport de leur aire totale à $A_{\min}$ vaut $1/2-13\varepsilon^2/6000+E$, avec $|E|\le 2\varepsilon^4$. En subdivisant les bases initiales, on peut incliner chaque secteur pour réduire son aire projetée. Les côtés voisins restent compatibles et les déplacements radiaux des deux familles se compensent au premier ordre. Pour tout tétraèdre non dégénéré, le corollaire affine donne une couverture pour laquelle la somme des rapports entre chaque aire de base et l’aire de l’ombre dans sa propre direction est strictement inférieure à $1/2$. [M1, p. 2, théorème 1.1 et corollaire 1.2, p. 6–7, proposition 3.1] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-angular-cylinder-covers-below-the-half-area-bound-September-27-2026/main.pdf)

**M2 — Passer du continu au fini.** Un point $p$ d’un compact $D$ du plan désigne le segment $(s,p+sV(p))$, $|s|\le L$, où $L>0$. Supposons le champ $V$ de classe $C^1$ au voisinage de $D$, avec $\operatorname{tr}DV=0$ et $-L^{-2}<\det DV\le0$ sur $D$. En coordonnées euclidiennes ordinaires (cas $h=1$), pour toute tolérance $\eta>0$, des tuiles carrées compactes en nombre fini donnent des cylindres couvrant **tous** les segments, d’aire totale de bases perpendiculaires au plus $\int_D(1+\|V(p)\|^2)^{-1/2}\,dp+\eta$. Les carrés sont dans le plan des paramètres. Leurs projections perpendiculaires sont des parallélogrammes. Le bord de $D$ peut avoir une aire positive. [M2, p. 2, proposition 1.1 et théorème 1.2] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-cylinder-approximation-of-ruled-sets-September-27-2026/main.pdf)

**M3 — Garder le gain après discrétisation.** Pour tout tétraèdre régulier d’arête strictement positive, une même couverture finie dont les bases sont des parallélogrammes compacts vérifie les deux inégalités strictes, aire totale inférieure à $A_{\min}/2$ et somme des rapports directionnels inférieure à $1/2$. Une variante admet des bases ouvertes bornées. La première construction choisit un champ de pentes lisse, puis une inclinaison pour laquelle l’économie de projection excède le coût de l’élargissement des bases. À inclinaison fixée, M2 permet de choisir deux erreurs de discrétisation dont la somme est inférieure au gain acquis. L’ordre de ces choix garantit la stricte inégalité pour une couverture finie. [M3, p. 2, théorème 1.1 et corollaire 1.2, p. 7, §2.3] [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Slope-field-perturbations-of-the-two-cylinder-covering-September-27-2026/main.pdf)

**M4 — Un triangle par intervalle.** Dans un plan, les directions radiales sont $a+tb$ pour deux vecteurs indépendants $a,b$ et $t$ dans un intervalle compact non réduit à un point. Le rayon maximal $R(t)\ge0$ est continu. Chaque rayon est balayé, pour $|s|\le L$ et $L>0$, dans la direction $e+w(t)$, où $e$ est la normale unitaire et $w$ un champ plan de classe $C^1$. Si $w'(t)=\lambda(t)(a+tb)$ pour $\lambda$ continue, **tout** découpage en $N$ intervalles et **tout** choix d’un point d’échantillonnage dans chacun donnent une couverture par $N$ cylindres à bases triangulaires compactes non dégénérées. L’axe de chacun est parallèle à la direction échantillonnée dans son intervalle. On peut les choisir pour que le coût converge vers $\lvert\det(a,b)\rvert\int R(t)^2/(2\sqrt{1+\|w(t)\|^2})\,dt$, uniformément en ces choix lorsque le pas maximal tend vers zéro. L’alignement absorbe le déplacement du premier ordre le long du rayon et laisse une erreur transversale quadratique. Le théorème inclut le sommet et son application au tétraèdre régulier donne une couverture triangulaire sous la demi-aire. [M4, p. 1–2, théorème 1.1 et corollaire 1.2, p. 3, équations (2.1)–(2.4)] [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-triangular-approximation-of-radial-sweeps-September-27-2026/main.pdf)

## Le franchissement utilisé dans CYC-0031

**Fait du manuscrit.** Pour trouver le secteur qui contient une coordonnée $y$, M1 construit une liste finie dont les extrémités vérifient $F_0\le y\le F_n$. Le premier indice $i\ge1$ tel que $F_i\ge y$ donne $F_{i-1}\le y\le F_i$, même si la liste oscille. L’argument vaut aussi quand $y$ égale une extrémité. La profondeur radiale fait ensuite l’objet d’une preuve distincte. [M1, p. 6, preuve de la proposition 3.1]

**Fait du laboratoire.** Le cycle 31 cherche une fonction de coût minimal exactement $r$ portes. Il part de la table nulle sur $t$ entrées et rejoint une table de coût supérieur à $r$ en basculant un bit à la fois. Une bascule augmente le coût d’au plus $t$ portes. Si deux voisines franchissent $r$, le coût entier $u$ de la première vérifie donc $r-t+1\le u\le r$. Dans les conditions du cycle, $u\ge2$ et des variables fraîches permettent de combler les $r-u$ portes par XOR. [Preuve du cycle 31, « Vérification de la contre-épreuve »](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0031.md) · [Rapport et bornes numériques](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0031.md)

**Inférence de transfert.** La liste des coûts joue le rôle de la liste des coordonnées. Le témoin commun est une paire d’indices voisins encadrant le seuil. Aux deux repères du cycle, $(t,r)=(10,29)$ et $(11,84)$, la borne sur le saut donne respectivement $20\le u\le29$ et $74\le u\le84$. Si l’on fournit le chemin avec accès par indice et un test exact « coût supérieur à $r$ », on peut conserver après chaque sondage au milieu deux extrémités de statuts opposés, dans l’ordre bas puis haut. Après au plus $\lceil\log_2 m\rceil$ sondages intérieurs pour $m$ pas, elles sont voisines. Un tel franchissement suffit, même s’il en existe un autre plus tôt. Cette précision porte sur le nombre d’appels au test. Le cycle établit par dénombrement l’existence de la table finale. Trouver cette table et décider si un coût dépasse le budget restent des opérations distinctes.

**Verdict.** M1 éclaire une étape déjà démontrée de CYC-0031, la localisation d’un prédécesseur proche du budget sur un chemin de coûts qui peut redescendre. La borne sur le saut et la réalisation du coût exact viennent du cycle. La contribution des autres fonctions au solde signé reste ouverte. [Audit du cycle 31](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0031-audit.md)

## Contrôles et portée

À $\varepsilon=1/2000$, le calcul rationnel donne 16 000 000 cylindres dans M1 et une économie normalisée d’au moins $13\varepsilon^2/6000-2\varepsilon^4=12997/24000000000000>0$. Pour tester la recherche discrète, j’ai énuméré les $2^7=128$ listes de neuf statuts commençant par 0 et finissant par 1. Trois sondages intérieurs trouvent dans les 128 cas une transition adjacente $0,1$, y compris dans les 120 listes à franchissements multiples. Ce contrôle évalue la logique de recherche sur des statuts donnés.

Révision lue — 3344da59991ed94f9ba711217b29c1d760badfa6. Lecture ciblée des textes paginés et contre-lecture des quantificateurs, des deux normalisations et des seuils. Les pages originales relues en image à 200 ppp sont M1 p. 2 et 6, M2 p. 2, M3 p. 2 et 7 et M4 p. 2. Les quatre titres sont absents de l’index de formalisation fourni. Aucune compilation Lean locale. La vérification porte sur les énoncés cités et les deux calculs ci-dessus. Un audit indépendant de l’ensemble des preuves reste extérieur à cette lecture.

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Produire et mettre à l'épreuve une conjecture|Produire et mettre à l’épreuve une conjecture]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-100/README.md`](../../../fiches/openai-math-100/README.md)
