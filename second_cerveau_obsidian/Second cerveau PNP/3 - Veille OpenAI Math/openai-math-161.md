---
aliases:
  - "Famille 161 · Quand deux densités ne suffisent pas à reconnaître le hasard"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-161/README.md"
---

# Famille 161 · Quand deux densités ne suffisent pas à reconnaître le hasard

Statut — Appui local à une étape démontrée de CYC-0036  
Relevé — 2026-11-28  
Mots-clés — conjecture de Sidorenko, graphes quasi-aléatoires, homomorphismes, signe caché, cycle de parité  
Concepts — comptage, affine, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 30)

## Questions et réponses

**La fréquence des arêtes suffit-elle à garantir qu’un motif biparti donné apparaît au moins aussi souvent que si les arêtes étaient indépendantes ?** Le manuscrit construit un motif biparti à 66 arêtes et un graphe fini où sa fréquence est strictement inférieure à cette prédiction. Pour le même motif, il obtient aussi l’égalité à une densité positive dans un modèle où les cycles de longueur quatre révèlent encore un écart au hasard.

**Que compte la densité d’homomorphismes d’un motif dans un graphe hôte ?** On choisit uniformément et indépendamment l’image de chaque sommet du motif. On compte la probabilité que les arêtes soient respectées, y compris pour les applications non injectives.

**Comment éliminer un signe caché partagé par deux facteurs de parité ?** Pour un signe uniforme η, la moyenne de (1+ηA)(1+ηB) vaut 1+AB. Le terme croisé conserve le couplage entre les deux extrémités.

## En mots simples

On choisit au hasard une image pour chaque sommet d’un motif et on regarde si toutes ses arêtes sont respectées. Si les arêtes agissaient indépendamment, leur fréquence suffirait à prévoir celle du motif entier. Le manuscrit construit un motif et un graphe où cette prévision est trop élevée. Il montre aussi qu’une prévision exacte pour ce même motif peut coexister avec un excès de cycles de longueur quatre.

## Ce qui a débloqué

- **Familles** — construction, probabilités
- **Sphère de départ** — combinatoire et graphes
- **Transformation** — Les paires communes aux triplets portent des signes partagés. Leur réalisation par des matrices donne un noyau que l’on échantillonne pour obtenir le graphe hôte.
- **Sphère d’accueil** — algèbre
- **Outil** — Réaliser les contraintes de signes par des matrices symétriques sur un corps fini en fixant la dimension avant le passage à la limite. — ancrage : « Sa réalisation par des matrices symétriques sur un corps fini comporte une erreur $o(1)$, pour toute dimension paire assez grande **fixée avant** de faire tendre le nombre premier impair $q$ vers l’infini. »
- **Hypothèse qui rend l’outil applicable** — Chaque paire retenue figure deux fois dans le système de triplets, ce qui permet de moyenner le même signe sur ses deux occurrences. — ancrage : « Chacune des 33 paires de points qui apparaissent dans les triplets appartient à deux faces. »
- **Forme d’obstacle levé** — Produire un déficit strict pour la fréquence du motif dans un graphe simple fini. — ancrage : « Pour ce motif explicite de 35 sommets et 66 arêtes, il existe un hôte fini simple ayant au moins une arête tel que **$t(H,G)<p(G)^{66}$**. »
- **Ce que l’outil ne donne pas** — Dans le transfert aux clauses, le calcul du nombre de prolongements suppose les contraintes de parité déjà reconnues.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Résultat

**Verdict.** Une identité de la preuve permet de recompter exactement les prolongements des mots dans le cœur de parité de CYC-0036. Elle s’applique une fois les contraintes de parité identifiées. La découverte des contraintes dans les clauses reste une étape distincte du laboratoire.

## Ce que démontre le manuscrit

M1, l’unique manuscrit, traite deux conjectures à l’aide du même graphe. On envoie chaque sommet d’un motif $H$ vers un sommet d’un graphe $G$, indépendamment et uniformément. La probabilité $t(H,G)$ que chaque arête arrive sur une arête compte aussi les applications où deux sommets ont la même image. Pour un hôte simple non orienté à $N\geq1$ sommets, une arête isolée réussit avec probabilité $p(G)=2|E(G)|/N^2$. Sidorenko conjecturait que, pour tout motif biparti ayant au moins une arête, la probabilité de réussir partout était au moins $p(G)^{|E(H)|}$. M1 fixe 13 points et 22 triplets, puis relie chaque triplet à ses trois points. Pour ce motif explicite de 35 sommets et 66 arêtes, il existe un hôte fini simple ayant au moins une arête tel que **$t(H,G)<p(G)^{66}$**. L’existence de l’hôte est obtenue par échantillonnage. [M1, p. 1, théorème 1.1, p. 7, table 1, et p. 16–17, lemme 3.6] [Manuscrit d’OpenAI du 23 septembre 2026, révision figée](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf)

Les puissances du premier hôte rendent le rapport $t(H,G)/p(G)^{66}$ arbitrairement petit en laissant varier la densité. Une autre construction conserve, à une densité limite positive, un déficit relatif fixe de copies injectives étiquetées. Enfin, pour **une** densité $p\in(0,1)$, il existe un noyau symétrique non constant $W$ de moyenne $p$, donnant pour chaque paire de sommets la probabilité d’une arête. Il satisfait exactement $t(H,W)=p^{66}$. Les graphes finis échantillonnés peuvent tendre vers ces deux densités tout en ayant une densité de cycles à quatre sommets qui tend vers une valeur strictement supérieure à $p^4$. Ainsi, même si $H$ est connexe, biparti et contient un cycle, observer les bonnes fréquences de l’arête et de $H$ laisse échapper cet écart au hasard. [M1, p. 5–6, corollaires 1.2 et 1.3, p. 47–49, preuves]

## Le calcul qui passe d’un problème à l’autre

**Dans M1.** Chacune des 33 paires de points qui apparaissent dans les triplets appartient à deux faces. Quand ses deux occurrences sont actives, chacune porte un facteur de la forme $1+\eta A$ ou $1+\eta B$. Ici $\eta$ est un même signe uniforme, et $A,B$ sont les produits des deux signes d’incidence de chaque face, multipliés par la même constante de signe. En moyennant sur $\eta$, on obtient exactement $1+AB$, puisque $\mathbb E\eta=0$ et $\eta^2=1$. La constante disparaît au carré. Ce qui subsiste vaut deux si les quatre signes ont un produit positif, zéro sinon. Cette identité est exacte dans le modèle de signes. Sa réalisation par des matrices symétriques sur un corps fini comporte une erreur $o(1)$, pour toute dimension paire assez grande **fixée avant** de faire tendre le nombre premier impair $q$ vers l’infini. Le manuscrit contrôle séparément les configurations singulières dans cette limite. [M1, p. 2, p. 10, lemme 3.1 et équations (3.2)–(3.4), p. 46–47, proposition 7.7 et conclusion du lemme]

**Dans le laboratoire.** Le cœur du cycle attaché est formé de quatre clauses par position. Elles imposent $y_{i+1}=y_i\oplus x_i$, où $x_i$ est le bit visible et $y_i$ l’état interne, avec retour à $y_1$. Le rapport démontre que le cœur accepte précisément les mots de parité paire. Le bloc attaché impose en plus $x_1\lor(x_2=x_3)$. [Démonstration de CYC-0036, §§1 et 4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0036.md) · [Rapport du cycle](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0036.md)

**Transfert calculé.** Deux contraintes consécutives imposent $h=u\oplus x$ puis $v=h\oplus z$. Fixons les bits visibles $u,x,z,v$ et sommons sur le bit interne $h$. Avec $\eta=(-1)^h$, $A=(-1)^{u+x}$ et $B=(-1)^{v+z}$, chaque contrainte a pour indicatrice $(1+\eta A)/2$ ou $(1+\eta B)/2$. Le nombre de prolongements est donc $(1+AB)/2$. Il vaut un si $u\oplus x\oplus z=v$, zéro sinon. On peut ainsi fusionner les contraintes de proche en proche. En refermant l’anneau, les deux valeurs de l’état initial conviennent si le mot est pair, aucune s’il est impair. C’est une seconde dérivation de la condition d’arrêt du cœur. Elle n’évalue ni le temps de détection, ni la règle du bloc attaché.

**Contrôles et portée.** L’énumération des deux valeurs de $h$ a confirmé la formule pour les 16 choix de $u,x,z,v$. Sur les anneaux à 3, 4 et 6 positions, l’essai a parcouru tous les mots et tous les états internes. Il retrouve respectivement 4, 8 et 32 mots à deux prolongements, et autant à zéro. Ces essais portent sur le cœur XOR seul. La contre-lecture a distingué l’égalité du noyau de la convergence des graphes échantillonnés et vérifié le facteur $1/2$ qui convertit une moyenne de signes en nombre de prolongements. Lecture ciblée du texte paginé et contrôle sur les images des pages PDF 1, 6, 10 et 48 à 200 ppp. Les estimations géométriques des sections 4 à 7 n’ont pas été reproduites. L’index Lean fourni ne répertorie pas ce manuscrit. Cette lecture individuelle et ces calculs ne constituent pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après la bibliographie de [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-counterexample-to-Sidorenkos-conjecture-September-23-2026/paper.pdf) et les passages du manuscrit qui reprennent ces travaux. Les numéros de référence sont ceux de chaque texte.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| F. R. K. Chung, R. L. Graham et R. M. Wilson, *Quasi-random graphs* | 1989 | M1, réf. 1. La caractérisation par les fréquences de l’arête et du cycle à quatre sommets permet d’interpréter l’écart au hasard du corollaire 1.3. | à verser |
| David Conlon, Jacob Fox et Benny Sudakov, *An approximate version of Sidorenko’s conjecture* | 2010 | M1, réf. 2. Le principe des puissances tensorielles du § 2 amplifie le déficit dans le corollaire 1.2. Le § 1 formule aussi le critère de forçage testé par le corollaire 1.3. | à verser |
| Leonardo N. Coregliano, *Left-cut-percolation and induced-Sidorenko bigraphs* | 2024 | M1, réf. 6. M1 vérifie au § 1 que les effectifs par degré de son motif n’atteignent les seuils suffisants du théorème 3.6 dans aucune des deux orientations. | à verser |
| Paul Erdős, László Lovász et Joel Spencer, *Strong independence of graphcopy functions* | 1979 | M1, réf. 8. La comparaison entre applications injectives et quelconques quand l’ordre croît est reprise avec une erreur de collision explicite. | à verser |
| W. T. Gowers et Julia Wolf, *Linear forms and quadratic uniformity for functions on Fₚⁿ* | 2011 | M1, réf. 9. Le lemme 3.3 borne une somme quadratique en fonction du rang. M1 refait le calcul pour ses signes. | à verser |
| Hamed Hatami, *Graph norms and Sidorenko’s conjecture* | 2010 | M1, réf. 10. La condition nécessaire de régularité des deux parts permet au § 1 d’exclure que le motif construit soit faiblement normant. | à verser |
| Yuanji Huo et Zhexian Wan, *Non-symmetric association schemes of symmetric matrices* | 1993 | M1, réf. 11. Le rang et le signe des différences de matrices symétriques fournissent les relations utilisées pour réaliser le modèle de signes. | à verser |
| Linus Kramer et Katrin Tent, *A Maslov cocycle for unitary groups* | 2010 | M1, réf. 14. Le théorème 6 et le § 2.3 donnent la classification des triplets lagrangiens transverses employée au voisinage de (5.26). | à verser |
| László Lovász et Balázs Szegedy, *Limits of dense graph sequences* | 2006 | M1, réf. 17. Le § 2.6, lemme 2.4, donne l’échantillonnage indépendant d’un graphe fini à partir d’un noyau, repris au lemme 3.6 et au corollaire 1.3. | à verser |
| Brendan D. McKay, *Practical graph isomorphism* | 1981 | M1, réf. 18. Les §§ 2.3–2.6 décrivent les partitions équitables qui interprètent le raffinement des étiquettes de la proposition 2.1. | à verser |
| Kai-Uwe Schmidt, *Symmetric bilinear forms over finite fields with applications to coding theory* | 2015 | M1, réf. 19. La proposition 2.1 du § 2 fournit les comptages par rang et signe. M1 en redémontre les estimations au § 4. | à verser |
| Donald E. Taylor, *The Geometry of the Classical Groups* | 1992 | M1, réf. 25. Les formules de géométrie classique servent à compter les sous-espaces isotropes, les lagrangiens et leurs intersections aux §§ 4–5. | à verser |
| B. Yu. Weisfeiler et A. A. Leman, *A reduction of a graph to canonical form and an algebra arising during this reduction* | 1968 | M1, réf. 26. Le raffinement des couleurs par histogrammes de voisinage construit les scores de type du système de triplets au § 2. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-161/README.md`](../../../fiches/openai-math-161/README.md)
