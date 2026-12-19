---
aliases:
  - "Famille 117 · Une même coupe optimale pour deux verdicts de la glace"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-117/README.md"
---

# Famille 117 · Une même coupe optimale pour deux verdicts de la glace

Statut — Prépublications du 24 septembre 2026, comparaison au témoin de CYC-0020.  
Relevé — 2026-11-28  
Mots-clés — coupe la plus clairsemée, demande uniforme, NP-difficulté, relaxation de Goemans–Linial, orientation de la glace  
Concepts — coupure, uniforme, borne, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 26)

## Questions et réponses

**Comment prouver qu’il est difficile de trouver une coupe de coût presque minimal quand chaque paire de sommets compte autant ?** Pour chaque facteur constant supérieur à un, le premier manuscrit transforme une formule en un graphe avec un seuil. Une solution donne une coupe de coût au plus égal au seuil, tandis qu’en l’absence de solution toutes les coupes dépassent le seuil multiplié par le facteur. Le second construit des exemples où la relaxation sous-estime ce coût optimal.

**Quelle est la demande au dénominateur de la coupe la plus clairsemée uniforme ?** Une partie de taille s sépare s(n−s) paires de sommets. On divise la capacité de son bord par cet effectif.

**Une coupe optimale pour la demande uniforme distingue-t-elle les deux orientations du témoin de glace ?** La même région donne 1/8 dans les deux cas. Le refus se déduit des cinq sorties déjà fixées et des trois liaisons libres, qui ne peuvent plus équilibrer le bord.

## En mots simples

On coupe un graphe en deux et on rapporte le coût des arêtes coupées au nombre de paires séparées. Chaque paire compte autant que les autres, même si les deux côtés ont des tailles très différentes. On construit le graphe à partir de contraintes à satisfaire. Quand elles ont une solution, une coupe coûte peu. Quand elles sont incompatibles, il faut que toute coupe coûte beaucoup, même celle qui isole un seul sommet.

## Ce qui a débloqué

- **Familles** — réduction, géométrisation
- **Sphère de départ** — complexité et algorithmes
- **Transformation** — M1 convertit une formule en graphe à demandes uniformes et conserve un écart de coût pour toutes les coupes (§ 8). M2 part d’un obstacle au plongement en faible distorsion moyenne et en déduit des capacités par dualité (§ 6).
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Construire à partir d’une formule un graphe à capacités et un seuil pour l’optimum de coupe. — ancrage : « Pour tout réel **fixé** $C>1$, le théorème transforme en temps polynomial toute formule 3-CNF en un graphe à capacités rationnelles positives ou nulles et un seuil rationnel $a>0$. »
- **Hypothèse qui rend l’outil applicable** — Le facteur d’approximation est fixé avant la construction, et l’exposant polynomial peut en dépendre. — ancrage : « La taille du graphe et la longueur binaire des nombres produits sont polynomiales en la taille de la formule, avec un exposant pouvant dépendre de $C$. »
- **Forme d’obstacle levé** — Créer un écart qui vaut pour toutes les coupes lorsque la formule est insatisfiable. — ancrage : « Si elle est insatisfiable, **chaque** coupe a un score $>Ca$. »
- **Ce que l’outil ne donne pas** — La valeur de la coupe du témoin reste identique quand on inverse la flèche qui décide de la faisabilité.
- **Rapport aux barrières** — relativisation : non analysé ; preuves naturelles : non analysé ; algébrisation : non analysé

## Résultat

**Verdict.** Aucun appui établi pour conclure à la difficulté du cycle 20. Dans son témoin à 16 sites, la région qui révèle l’impossibilité est bien une coupe optimale. Sa valeur reste pourtant identique quand on inverse la cinquième flèche et que le nombre de prolongements passe de 16 à zéro.

## Ce que mesurent les deux manuscrits

Chaque paire de sommets distincts a une demande égale à un. Une région $S$ d’un graphe non orienté à $n$ sommets sépare $|S|(n-|S|)$ paires. Son score est la somme des capacités des arêtes de son bord divisée par ce nombre de paires. L’optimum est le plus petit score parmi toutes les régions non vides de complément non vide.

**M1 · Difficulté d’approximation.** Pour tout réel **fixé** $C>1$, le théorème transforme en temps polynomial toute formule 3-CNF en un graphe à capacités rationnelles positives ou nulles et un seuil rationnel $a>0$. Si la formule est satisfiable, l’optimum est $\le a$. Si elle est insatisfiable, **chaque** coupe a un score $>Ca$. La taille du graphe et la longueur binaire des nombres produits sont polynomiales en la taille de la formule, avec un exposant pouvant dépendre de $C$. Trouver en temps polynomial une coupe à facteur $C$ de l’optimum sur toutes ces entrées entraînerait donc P = NP. [M1, p. 2, équation (1) et théorème 1.1, p. 46, § 8.5] [Prépublication M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026.pdf)

**M2 · Limite d’une relaxation précise.** La méthode de Goemans–Linial (GL) attribue un vecteur à chaque sommet et minimise $\sum_{i<j}c_{ij}d(i,j)$, où $c_{ij}$ est la capacité de la paire. Les distances euclidiennes au carré $d(i,j)$ doivent vérifier les inégalités triangulaires et sommer à un sur les paires. Toute coupe fournit des distances admissibles après normalisation, d’où $\mathrm{GL}\le\mathrm{OPT}$. Le théorème construit une suite de graphes à capacités réelles positives ou nulles et à $n_j\to\infty$ sommets. Il existe une constante absolue $c>0$ telle que, pour tout $j$ assez grand, $\mathrm{GL}>0$ et $\mathrm{OPT}/\mathrm{GL}\ge c\sqrt{\log n_j}/(\log\log n_j)^3$. L’écart mesure la sous-estimation de l’optimum par cette relaxation sur les instances construites. [M2, p. 1, équations (1.1)–(1.2) et théorème 1.1, p. 18, § 6.2] [Prépublication M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026.pdf)

## Ce qui décide le témoin du laboratoire

Sur le réseau de période 2, chaque site doit recevoir deux flèches et en émettre deux. Les contributions des liaisons internes à une région s’annulent. Sur le bord à huit liaisons de la région étudiée, quatre flèches doivent donc entrer et quatre sortir. Les quatre observations initiales imposent déjà quatre sorties. La cinquième lecture donne deux cas que la propagation et les six tranches acceptent tous deux. [Énoncé du cycle 20](../../../laboratoire/01_PROBLEM/cycle-0020/spec.md) · [Audit du témoin](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0020-audit.md)

| Cinquième lecture | Sorties imposées | Entrées imposées | Libres | Prolongements complets |
|---|---:|---:|---:|---:|
| `16=0` | 4 | 1 | 3 | 16 |
| `16=1` | 5 | 0 | 3 | 0 |

## Test du transfert

Attribuons une capacité unitaire à chacune des 32 liaisons et zéro aux autres paires. La région sépare huit sites des huit autres. Son score vaut $8/(8\times8)=1/8$ dans les deux cas. L’énumération des 32 767 coupes à complément près donne exactement quatre minimiseurs, tous de score $1/8$. L’incompatibilité de la seconde ligne vient des deux sorties nettes qui subsisteraient même si les trois liaisons libres entraient.

**Sur ce graphe, l’écart de M2 vaut exactement 1.** Répartissons une unité entre les plus courts chemins de chaque paire, à parts égales. Sur cet hypercube, le calcul donne une charge de 8 sur chacune des 32 arêtes. En sommant les inégalités triangulaires le long de ces chemins, toute distance admissible satisfait $1=\sum_{i<j}d(i,j)\le8\sum_{\{i,j\}\text{ arête}}d(i,j)$. D’où $\mathrm{GL}\ge1/8$. La coupe précédente atteint $1/8$, donc $\mathrm{GL}=\mathrm{OPT}=1/8$. [[2 - Constatations du laboratoire/2026-11-28-glace-quatrieme-coupe|Identification du réseau à l’hypercube]]

Cette traduction conserve la frontière géométrique et perd le sens des observations. Un transfert de difficulté exigerait un codage qui préserve la décision de prolongement et les seuils de coupe. Le cycle 20 dispose déjà d’un test exact par flot. La réduction de M1 cible les graphes qu’elle construit, et la suite de M2 ne fournit aucune borne sur ce flot.

**Contrôles effectués.** Lecture ciblée des textes paginés et vérification visuelle à 200 ppp des deux théorèmes 1.1 sur les PDF originaux. Rejeu du témoin du cycle 20, énumération des coupes et calcul rationnel des charges des chemins sur le graphe généré. L’index Lean de la version citée associe au thème la déclaration `OAI.UniformSparsestCut.mainGap` et référence M2 par son titre. Aucune compilation Lean ni reconstruction intégrale des preuves des manuscrits n’a été effectuée ici. La contre-lecture des quantificateurs et des signes relève du même lecteur. [Index officiel](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages où chacun emploie ces travaux. [M1, p. 47–48](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026/Constant-factor-hardness-of-uniform-sparsest-cut-September-24-2026.pdf#page=47) · [M2, p. 20–22](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026/Near-square-root-logarithmic-integrality-gaps-for-uniform-sparsest-cut-September-24-2026.pdf#page=20)

Les 25 travaux et leurs passages d’emploi figurent dans la [liste complète](../../../laboratoire/02_LITERATURE/coupes-a-demande-uniforme-travaux-anterieurs.md). Les étapes décisives sont reprises ici.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Efron et Stein, *The jackknife estimate of variance* | 1981 | M1, réf. 12, p. 30 · Décompose orthogonalement les fonctions des observations selon leurs coordonnées actives. | à verser |
| Garcia et Stichtenoth, *On the asymptotic behaviour of some towers of function fields over finite fields* | 1996 | M1, réf. 13, p. 5 · Tour de corps de fonctions qui produit la liste explicite des directions de test. | à verser |
| Gemmell et al., *Selftesting/correcting for polynomials and for approximate functions* | 1991 | M1, réf. 14, p. 16 · Interpolation majoritaire et contrôle de cohérence sur des grilles transverses pour corriger les valeurs. | à verser |
| Holenstein, *Parallel repetition: Simplifications and the no-signaling case* | 2009 | M1, réf. 17, p. 23 · Conditionne une loi produit sur un événement rare puis répartit le coût entropique entre coordonnées. | à verser |
| Karp, *Reducibility among combinatorial problems* | 1972 | M1, réf. 18, p. 2 · Justifie la complétude du problème des formules à trois littéraux choisi au départ de la réduction. | à verser |
| Linial et al., *The geometry of graphs and some of its algorithmic applications* | 1995 | M2, réf. 14, p. 2, 16 · Dualité entre coupes et plongements, appliquée à la distorsion moyenne pour obtenir des capacités. | à verser |
| Pisier, *Probabilistic methods in the geometry of Banach spaces* | 1986 | M2, réf. 17, p. 13 · Argument de rotation gaussienne pour la comparaison coordonnée par coordonnée. | à verser |
| Schoenberg, *Metric spaces and positive definite functions* | 1938 | M2, réf. 21, p. 10 · Critère du noyau gaussien qui assure la positivité des matrices de Gram. | à verser |

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-12-08-blocage-horaires-partiels-le-nombre-d-horaires-remplace-le-nombre-de-points|Blocage · Des horaires qui ne peuplent pas toutes les étiquettes peuvent-ils faire baisser l’exposant du comptage par interpolation ?]] (précise ce que l'écart d'intégralité c√log n/(log log n)³ de M2 dit du théorème de structure employé : par l'arrondi d'Arora, Rao et Vazirani, aucune séparation meilleure que (log log n)³/√log n ne vaut pour toutes les métriques de type négatif, borne plus faible que l'échelle 1/√log N que le cube binaire impose déjà dans)

## Liens Obsidian

- Concept : [[Concepts/Mesurer les dépendances entre groupes de variables|Mesurer les dépendances entre groupes de variables]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-117/README.md`](../../../fiches/openai-math-117/README.md)
