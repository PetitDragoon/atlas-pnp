# Seuils et limites de la contraction pour 3-SAT · Travaux antérieurs employés

Liste établie d'après la bibliographie de Majdoddin 2026 (34 entrées, p. 50-52, lues en texte extrait ; p. 50 aussi sur l'image) et les passages qui les emploient, lus sur l'image. Elle accompagne la [fiche de résolution](../../fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md). Aucun de ces travaux n'a été lu pour cette liste : leur rôle est celui que l'article leur donne. Rédigée le 7 décembre 2026 par un agent Claude Opus.

## Questions et réponses

**De quels travaux l'article dépend-il vraiment ?** De l'algorithme d'Anthropic (Anthropic 2026), qu'il rend explicite et borne ; des fonctionnelles quantiques (Christandl 2023) pour le lemme des trois cellules ; de l'inégalité de rang à quatre parties (Song 2021) pour la troisième coupure ; des courbes de multiplication matricielle (Vassilevska Williams et coauteurs, 2023, Amanov 2026, Uznański 2026) pour les valeurs à quatre nœuds ; et des meilleurs algorithmes connus, qui fixent les barres.

**Lesquels sont déjà dans le carnet ?** Les deux réfutations d'octobre (fiche 11, famille 378, résolution ETH), la sparsification (fiche 68) et le modèle d'Austrin, Kaski et Kubjas, connu par le dossier T. Les autres sont « à verser » ou non versés.

| Travail | Année | Rôle dans l'article | Dans le carnet |
|---|---|---|---|
| Claude (Anthropic), *A 2^{o(n)} time algorithm for 3-SAT* (Anthropic 2026) | 2026 | Objet de l'article : récursion (5), pièces de l'annexe B (ρ = 1/√2), lemme 8 de regroupement, théorèmes A, B et D ; toutes les sections 3 et 4 en dépendent. | [fiche 11](../../fiches/11-sat-sous-exponentiel.md) · [dossier T](route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md) · à verser : fiche de résolution sur l'article lui-même |
| OpenAI, *The Exponential Time Hypothesis is false* (OpenAI 2026) | 2026 | Seconde réfutation : seuils de ses deux routes (section 3.9), conséquence sur Max-3-SAT (section 3.8), exclue de la classe (remarque 4.3). | [résolution ETH](../../fiches/2026-11-29-resolution-eth-par-deformation-et-interpolation.md) · [famille 378](../../fiches/openai-math-378/README.md) |
| S. Szeider, *OpenAI's claimed refutation of ETH: exhaustive search below 2^131071* (Szeider 2026) | 2026 | Seuil de la route principale d'OpenAI (2^{1,09·10^10} variables) ; valeur 2^275616 pour Anthropic à m = 5n, reproduite. | à verser |
| V. Tulsyan, *Crossover: where the ETH-refutation algorithms first beat brute force* (Tulsyan 2026) | 2026 | Calcul indépendant de la colonne (P) du tableau 4 contre la recherche exhaustive ; lecture de la condition u ≥ λ^{4/5} de l'annexe D d'OpenAI. | à verser |
| M. Christandl, P. Vrana, J. Zuiddam, *Universal points in the asymptotic spectrum of tensors* (Christandl 2023 ; version STOC 2018) | 2018 | Fonctionnelles quantiques F^θ : monotonie, additivité, multiplicativité, F^θ ≤ ∏ R_x^{θ_x} ; outil du lemme 4.11. | à verser |
| M. Christandl, P. Vrana, J. Zuiddam, *Asymptotic tensor rank of graph tensors: beyond matrix multiplication* (Christandl 2019) | 2019 | Tenseur de graphe T_K ; borne de rang log₇(9/2) par arête, N^{4,638} à K = 4. | à verser |
| P. Austrin, P. Kaski, K. Kubjas, *Tensor network complexity of multilinear maps* (Austrin 2017 ; Theory of Computing 2022) | 2017 | Modèle des arbres de contraction (définition 2.1) et borne en largeur de branche. | [dossier T](route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md) · à verser |
| J. Cadney, M. Huber, N. Linden, A. Winter, *Inequalities for the ranks of multipartite quantum states* (Cadney 2014) | 2014 | Inégalité de rang à quatre parties conjecturée ; inégalités employées dans l'argument de taille. | à verser |
| Z. Song, L. Chen, Y. Sun, M. Hu, *A complete picture of the four-party linear inequalities in terms of the 0-entropy* (Song 2021) | 2021 | Proposition 4.22 : rang(BC|AD) ≤ rang(AB|CD)·rang(AC|BD) ; lève la condition du plancher à trois coupures à K = 4. | à verser |
| V. Vassilevska Williams, Y. Xu, Z. Xu, R. Zhou, *New bounds for matrix multiplication: from alpha to omega* (Vassilevska Williams et coauteurs, SODA 2024) | 2023 | Courbe relue par des pairs ; ω(1, ½, 1) ≤ 2,042994 pour la base par arbre (lemme 3.7). | à verser |
| Amanov, van den Berg, Zuiddam, arXiv:2610.30054 (Amanov 2026) | 2026 | Courbe actuelle (α ≥ ½, ω ≤ 9/4), prépublication. | à verser |
| P. Uznański, arXiv:2610.10494 (Uznański 2026) | 2026 | Seconde preuve indépendante de la courbe actuelle, prépublication. | à verser |
| C. Calabro, R. Impagliazzo, R. Paturi, *A duality between clause width and clause density for SAT* (Calabro 2006) | 2006 | Cité dans la bibliographie, sparsification. | [fiche 68](../../fiches/68-sparsification-partition-et-recouvrement.md) |
| S. DeSalvo, I. Pak, *Log-concavity of the partition function* (DeSalvo 2015) | 2015 | Citation de la borne de reste de Lehmer, pour la constante explicite du lemme 3.5. | non versé : outil de constante |
| D. H. Lehmer, *On the remainders and convergence of the series for the partition function* (Lehmer 1939) | 1939 | Borne de reste de la série de Rademacher, d'où log₂ p(E) > c_HR √E − log₂ E − 3,84. | non versé : outil de constante |
| J. Alman, B. Li, *Asymptotic rank speedup theorems, revisited* (Alman 2026b) | 2026 | Meilleure borne connue sur le rang asymptotique du tenseur des octonions (environ 21,94 à ω = 9/4), trop grande pour la construction à huit carrés si ω > 2. | [dossier T](route-3sat-2026-12-07/T-rang-de-bord-et-tenseurs.md) |
| OpenAI, *An upper bound of 9/4 for the matrix multiplication exponent* (OpenAI 2026) | 2026 | Courbe « OpenAI » du tableau 2 (ω ≤ 9/4, α > 0,465), non relue, Lean annoncé. | [famille 107](../../fiches/openai-math-107/README.md) |
| P. Bürgisser, M. Clausen, M. A. Shokrollahi, *Algebraic Complexity Theory* (Bürgisser 1997) | 1997 | Complexité bilinéaire au plus double de la complexité multiplicative (remarque 2.6). | à verser |
| L. Lovász, *On the ratio of optimal integral and fractional covers* (Lovász 1975) ; S. K. Stein, *Two combinatorial covering theorems* (Stein 1974) | 1975 | Recouvrement glouton de l'hybride de recouvrement à K = 4. | non versé : outil classique |
| J. Peng, Z. Sheng, M. Xiao, *New algorithms for #2-SAT and #3-SAT* (Peng 2025) | 2025 | Barre en clauses O*(1,4423^m) pour #3-SAT. | à verser |
| K. Kutzkov, *Complementary branching for #SAT* (Kutzkov 2026) | 2026 | Barre en variables O*(1,637^n) pour #3-SAT. | à verser |
| K. Kutzkov, *New upper bound for the #3-SAT problem* (Kutzkov 2007) | 2007 | Borne antérieure O(1,6423^n), barre de comptage 0,7157. | non versé |
| S. C. Liu, *Chain, generalization of covering code, and deterministic algorithm for k-SAT* (Liu 2018) | 2018 | Barre de décision déterministe 2^{0,4092 n} pour 3-SAT général. | à verser |
| T. Jiang, S. Cai, *A better analysis for PPSZ for 3-SAT* (Jiang 2026) | 2026 | Barre aléatoire 0,3865. | à verser |
| T. M. Apostol, *Introduction to Analytic Number Theory* (Apostol 1976) | 1976 | Théorème 14.5 : borne supérieure de Hardy–Ramanujan pour p(E). | non versé : manuel |
| C. Calabro, *The Exponential Complexity of Satisfiability Problems* (Calabro 2009) | 2009 | Sparsificateur de comptage, Δ(ε) ≤ 2(2 + 8192 ε^{−2} log₂²(128/ε)) + 2 pour k = 3 ; question ouverte de la dépendance en ε. | [fiche 68](../../fiches/68-sparsification-partition-et-recouvrement.md) |
| H. Dell, T. Husfeldt, D. Marx, N. Taslaman, M. Wahlén, *Exponential time complexity of the permanent and the Tutte polynomial* (Dell 2014) | 2014 | Modification de l'annexe A employée avec le sparsificateur de Calabro. | à verser |
| M. Xiao, *An exact MaxSAT algorithm: further observations and further improvements* (Xiao 2022) | 2022 | Barre O*(1,2886^m) pour Max-SAT. | à verser |
| K. Brilliantov, V. Alferov, I. Bliznets, *Improved algorithms for maximum satisfiability and its special cases* (Brilliantov 2023) | 2023 | Borne O*(1,0911^L), plus faible pour les 3-CNF. | non versé |
| A. Lincoln, V. Vassilevska Williams, R. Williams, *Tight hardness for shortest cycles and paths in sparse graphs* (Lincoln 2018) | 2018 | L'hypothèse Max-3-SAT dense suivrait d'une réfutation de l'hypothèse de l'hyperclique 3-uniforme. | non versé |
| T. Sakai, K. Seto, S. Tamaki, J. Teruyama, *Improved exact algorithms for mildly sparse instances of Max SAT* (Sakai 2015) | 2015 | Temps (2 − ε(Δ))^n déjà connu à densité bornée. | non versé |
| J. Alman, V. Vassilevska Williams, *OV graphs are (probably) hard instances* (Alman 2020) | 2020 | Hypothèses 3 et 4 (Max-3-SAT et Max-2-SAT creux), réfutées. | à verser |
| R. Impagliazzo, R. Paturi, F. Zane, *Which problems have strongly exponential complexity?* (Impagliazzo 2001) | 2001 | Théorème 5 : réduction par circuit qui transporte toute réfutation d'ETH à Max-3-SAT creux. | à verser |
| R. Majdoddin, *Uniform CSP parameterized by solution size is in W[1]* (Majdoddin 2018) | 2018 | Test exact par inversion de Möbius, comparé à la coupure de l'inclusion-exclusion du théorème D. | non versé |
| K. Ye, L.-H. Lim, *Tensor network ranks* (Ye 2018) | 2018 | Rangs indexés par un graphe : ce qu'une borne inférieure forçant le facteur log Δ devrait employer (non examiné par l'auteur). | à verser |

Outils classiques cités sans référence dans l'article, non ajoutés à la bibliographie : l'inégalité de Hoeffding pour l'échantillonnage sans remise, la coloration équitable des arêtes de McDiarmid, l'inégalité de Tchebychev, la série de Rademacher, les bornes de Hardy et Ramanujan, la correspondance bosons-fermions.

## Sources

- Majdoddin 2026, bibliographie p. 50-52 `[lu, texte extrait ; p. 50 sur l'image]`.
