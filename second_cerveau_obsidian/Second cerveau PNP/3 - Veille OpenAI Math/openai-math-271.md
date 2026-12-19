---
aliases:
  - "Famille 271 · Comment un aimant choisit une direction et perd de son aimantation"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-271/README.md"
---

# Famille 271 · Comment un aimant choisit une direction et perd de son aimantation

Statut — Lecture ciblée, appui local à deux opérations déjà établies dans le laboratoire

Relevé — 2026-11-28

Mots-clés — ferromagnétisme quantique, loi de Bloch, projection de clauses, coefficient linéaire, classes de translations

Concepts — modele, asymptotique, compression, decision, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 41)

## Questions et réponses

**Comment mesurer la perte d’aimantation due à un faible réchauffement dans un réseau à trois dimensions ?** À spin et interaction fixés, on prend la limite de volume avant de faire tendre la température vers zéro. Le terme dominant dépend de toutes les directions d’échange. Pour les seuls premiers voisins de poids un, une compensation permet de calculer la première correction due au réseau.

**Quelle est la puissance dominante du déficit d’aimantation du ferromagnétique tridimensionnel à basse température ?** La loi de Bloch donne T^(3/2) à spin fixé pour les couplages symétriques positifs ou nuls, de portée finie, dont le support engendre le réseau.

**Que devient un pivot privé dans les deux clauses du cycle 47 ?** Une valeur du pivot satisfait simultanément les deux clauses exactement quand au moins l’une des disjonctions restantes est vraie. La contraction remplace la paire par cette condition sur ses entrées.

## En mots simples

Dans un aimant froid, des spins voisins tendent à pointer dans la même direction. Un léger réchauffement réduit leur alignement. La perte dépend des directions dans lesquelles les voisins peuvent échanger leurs spins et de la force de ces échanges. Pour distinguer la première correction, il faut garder les signes de deux effets qui se compensent en partie. Les additionner en valeur absolue ferait perdre cette précision.

## Ce qui a débloqué

- **Familles** — approximation, probabilités
- **Sphère de départ** — physique mathématique
- **Transformation** — Passer de la représentation des spins par cycles d’échange aux estimations de retour qui donnent la loi de basse température et sa première correction.
- **Sphère d’accueil** — probabilités
- **Outil** — Représentation géométrique des spins et de leurs échanges par des cycles. — ancrage : « La preuve représente chaque spin par $2S$ emplacements et suit les cycles formés par leurs échanges. »
- **Hypothèse qui rend l’outil applicable** — Les échanges de portée finie ont des poids symétriques positifs ou nuls et leurs pas engendrent le réseau. — ancrage : « La loi de Bloch donne T^(3/2) à spin fixé pour les couplages symétriques positifs ou nuls, de portée finie, dont le support engendre le réseau. »
- **Forme d’obstacle levé** — Il fallait contrôler l’erreur assez finement pour distinguer la première correction due au réseau. — ancrage : « Dans la preuve, le déplacement d’un obstacle et la perte d’une arête produisent des contributions signées qui se compensent partiellement, ce qui rend le second terme accessible. »
- **Ce que l’outil ne donne pas** — Le calcul des composantes accessibles, dans sa traduction aux clauses, suppose les déplacements connus.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que disent les quatre manuscrits

Des spins placés sur un réseau préfèrent s’aligner avec leurs voisins. À température positive, leur agitation réduit l’aimantation. Trois questions se distinguent. Un état d’équilibre peut-il choisir une direction en l’absence de champ extérieur ? Combien d’aimantation perd-il quand on le réchauffe un peu ? Que mesure-t-on lorsque l’échantillon traite toutes les directions de façon symétrique ? Le spin $S$ désigne l’aimantation maximale par site et prend les valeurs $1/2,1,3/2,\ldots$. La température est $T=1/\beta$.

**M4. Existence d’un état aimanté.** Pour chaque dimension entière $d\ge 3$ et chaque $S$, il existe un seuil fini $\beta_0(d,S)>0$. Pour tout $\beta$ fini supérieur ou égal au seuil, le modèle isotrope de Heisenberg à premiers voisins, à champ nul sur $\mathbb Z^d$, admet un état d’équilibre $\omega$ invariant par translation qui satisfait la condition thermique KMS et $\omega(S^z_0)\ge S/4$. L’inégalité porte sur la composante verticale du spin à l’origine dans cet état choisi. La preuve représente chaque spin par $2S$ emplacements et suit les cycles formés par leurs échanges. [M4, p. 2–4, théorème 1.1 et § 1.3] · [Manuscrit M4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf)

**M1. Terme dominant en dimension trois.** Dans des cubes libres de $(2N+1)^3$ sites, l’interaction $J$ est positive ou nulle, symétrique, de support fini, avec $J(0)=0$. Ses déplacements de poids strictement positif engendrent $\mathbb Z^3$ sur les entiers. Pour chaque $S,J$ fixés, on prend d’abord la limite de volume de la pression, puis sa dérivée à droite en champ nul, qui définit l’aimantation $m_{S,J}(\beta)$. La limite de basse température vient en dernier. Avec $D_{S,J}=(S/2)\sum_z J(z)zz^\mathsf T$ et $\zeta$ la fonction zêta de Riemann, le résultat est

$$
\lim_{\beta\to\infty}\beta^{3/2}\bigl(S-m_{S,J}(\beta)\bigr)
=\frac{\zeta(3/2)}{8\pi^{3/2}\sqrt{\det D_{S,J}}}.
$$

La matrice tient compte de toutes les directions, y compris lorsque les forces d’échange diffèrent suivant les axes. Pour les six premiers voisins de poids un, la somme des six matrices $zz^\mathsf T$ vaut $2I$ et donne $D_{S,J}=SI$. [M1, p. 2, théorème 1.1] · [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/bloch-law-heisenberg.pdf)

**M2. Première correction due au réseau.** Pour les premiers voisins de poids un en dimension trois, à chaque $S$ fixé et dans le même ordre de limites, le déficit d’aimantation diffère de la densité idéale des ondes de spin du réseau de $o((\beta S)^{-5/2})$. En posant $b=\beta S$, la formule explicite est

$$
S-m_S(\beta)=\frac{\zeta(3/2)}{8\pi^{3/2}}b^{-3/2}
+\frac{3\zeta(5/2)}{128\pi^{3/2}}b^{-5/2}+o(b^{-5/2}).
$$

Le premier coefficient retrouve M1 dans son cas isotrope. Le second provient de la dispersion sur le réseau. Dans la preuve, le déplacement d’un obstacle et la perte d’une arête produisent des contributions signées qui se compensent partiellement, ce qui rend le second terme accessible. [M2, p. 2, théorème 1.1 et corollaire 1.2, p. 3, § 1.3] · [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/first-lattice-correction-bloch-law.pdf)

**M3. Direction uniforme, longueur déterminée.** Sur les tores cubiques à premiers voisins, de côté pair $L\ge4$ et de volume $V=L^3$, on fixe $S$ et une inverse de température finie $\beta\ge\beta_0(S)$. En champ nul et pour tout $t\in\mathbb R^3$, l’espérance de Gibbs de $\exp(t\cdot M_L/V)$, où $M_L$ est le spin total, tend vers $\sinh(m|t|)/(m|t|)$ quand $L$ croît par valeurs paires. Le quotient vaut 1 en zéro. C’est la transformée de la direction uniforme sur la sphère de rayon déterministe $m>0$, égal à la dérivée à droite de la pression infinie. Chaque test utilise une seule combinaison autoadjointe des composantes du spin. La symétrie seule permettrait plusieurs rayons. [M3, p. 1–3, théorème 1.1] · [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/spherical-magnetization.pdf)

## Une fusion de clauses expliquée par le lemme de M4

**Manuscrit.** Pour une permutation fixée, supprimer un point intermédiaire d’un cycle raccorde son prédécesseur à son successeur. Le lemme 3.5 réalise ce raccord en identifiant les deux marques du point à une indéterminée $t$ et en extrayant le coefficient de degré un du produit des deux facteurs incidents. L’identité élémentaire est $[t]\,(A+t)(t+B)=A+B$ pour $A,B$ indépendants de $t$. Un point fixe isolé contribue un facteur 2. [M4, p. 14–15, lemme 3.5 et preuve]

**Laboratoire.** Dans CYC-0047, une variable privée $q$ relie une feuille à sa voisine. Elle apparaît exactement deux fois, sous des signes opposés. Résoudre $(A\lor q)\land(\neg q\lor B)$ sur $q$ réunit les deux disjonctions restantes en $A\lor B$. Les contractions successives projettent chaque arbre sur ses ports publics. [Preuve de CYC-0047, élimination des intérieurs](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0047.md)

**Inférence et essai.** On peut lire la contraction de M4 sur les indicatrices $A,B\in\{0,1\}$ des deux disjonctions. La positivité de $A+B$ équivaut exactement à l’existence d’une valeur de $q$ qui satisfait les deux clauses. Sur l’arbre de hauteur un du laboratoire, les trois clauses sont $(u\lor v),(\neg u\lor x),(\neg v\lor y)$. Marquons les deux arêtes privées par les indéterminées $s,t$. Deux extractions donnent $[st]\,(s+t)(s+x)(t+y)=x+y$. Pour les mots publics $xy=00,01,10,11$, les valeurs obtenues sont $0,1,1,2$. L’énumération des quatre choix de $u,v$ donne respectivement $0,1,1,3$ prolongements. Le test de positivité restitue donc les quatre verdicts. Le dernier mot montre exactement où une interprétation du coefficient comme nombre de modèles échoue. Le transfert explique le pas de résolution sur les arbres promis. La découverte de l’arbre et le coût de la préparation relèvent du travail des agents. [Générateur de l’arbre](../../../laboratoire/07_EXPERIMENTS/CYC-0047/instances.py) · [Rapport de CYC-0047](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0047.md)

## Quelles directions réunissent les sites du tore ?

**Manuscrit.** M1 choisit trois déplacements indépendants, colonnes d’une matrice entière $A$. En utilisant ces seuls déplacements et leurs opposés, les sommets accessibles depuis $x$ forment la classe $x+A\mathbb Z^3$. Il existe $|\det A|$ classes. Cette décomposition sert aux estimations géométriques, puis la marche qui détermine le coefficient de Bloch reprend tous les déplacements de l’interaction. [M1, p. 13–15, § 3.1–3.2]

**Laboratoire et transfert.** Dans CYC-0030, les couches conservées imposent des égalités entre coordonnées de sites séparés par leurs pas. Le même argument de chemin s’applique au plan fini $\mathbb F_p^2$ pour $p$ premier. Si les pas engendrent le sous-espace $U$, les classes sont les $x+U$ et leur nombre vaut $p^{2-\dim U}$. Pour $p=11$, un parcours depuis les sites encore inexplorés avec les huit pas $(1,0),\ldots,(8,0)$ donne onze composantes de onze sites. Ajouter $(0,1)$ donne une composante de 121 sites. Cela explique la fragmentation observée puis sa disparition. La traduction commence une fois les pas identifiés dans les clauses. Leur découverte et la vérification signée du certificat sur les occurrences initiales exigent les arguments propres au laboratoire. [Rapport de CYC-0030](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0030.md)

**Verdict.** Deux appuis locaux se dégagent, la contraction d’un pivot privé dans CYC-0047 et le calcul des classes accessibles dans CYC-0030. Ces rapprochements portent sur des étapes déjà démontrées dans leurs familles respectives. Les lois thermodynamiques ne fournissent ici ni nouvelle borne de complexité ni décision pour SAT général.

**Contrôles et limites.** À la révision publique `3344da59991ed94f9ba711217b29c1d760badfa6`, les quatre PDF comptent respectivement 38, 37, 47 et 54 pages, en accord avec les repères continus des textes fournis. Lecture ciblée des introductions et des passages de preuve cités. Vérification sur les images rendues à 200 dpi de M1 p. 2 et 13, M2 p. 2, M3 p. 2, M4 p. 3 et 14–15. Contre-lecture des hypothèses de portée et d’ordre des limites, contrôle du signe de la correction et des deux calculs finis ci-dessus. L’index Lean fourni ne répertorie aucun des quatre titres. Aucune compilation locale ni reproduction des preuves physiques complètes. Les passes de cette fiche ont été effectuées par un seul lecteur et ne constituent pas un audit indépendant.

## Travaux antérieurs employés

Liste établie d’après les bibliographies et les passages d’emploi des manuscrits [M1 (références p. 37)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Blochs-Law-for-Finite-Range-Heisenberg-Ferromagnets-in-Three-Dimensions-October-5-2026/bloch-law-heisenberg.pdf#page=37), [M2 (références p. 36)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-first-lattice-correction-to-Blochs-law-October-5-2026/first-lattice-correction-bloch-law.pdf#page=36), [M3 (références p. 46)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-spherical-magnetization-law-for-the-three-dimensional-quantum-Heisenberg-ferromagnet-October-5-2026/spherical-magnetization.pdf#page=46), [M4 (références p. 52)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/paper.pdf#page=52).

La [liste complète des 32 travaux](../../../laboratoire/02_LITERATURE/aimantation-et-loi-de-bloch-travaux-anterieurs.md) précise les emprunts de chaque manuscrit. Les étapes principales figurent ci-dessous.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Julius Borcea, Petter Brändén et Thomas M. Liggett, *Negative dependence and the geometry of polynomials* | 2009 | Symétrisation partielle qui préserve la stabilité du polynôme générateur. M4, p. 12 (réf. 4). Voir aussi M1, p. 8 et M3, p. 6. | à verser |
| Michał Dereziński, Feynman Liang et Michael W. Mahoney, *Exact expressions for double descent and implicit regularization via surrogate random design* | 2020 | Identité déterminantale des mineurs pour un produit de permutations indépendantes. M4, p. 19 (réf. 8). | à verser |
| Bruno Nachtergaele, *Quasi-state decompositions for quantum spin systems* | 1994 | Représentation d’un spin quelconque par des emplacements symétrisés. M4, p. 6 (réf. 28). Voir aussi M1, p. 5, M2, p. 4 et M3, p. 5. | à verser |
| John Nash, *Continuity of solutions of parabolic and elliptic equations* | 1958 | Contrôle de la diffusion à partir d’une inégalité entre norme et énergie. M4, p. 29 (réf. 31). Voir aussi M1, p. 16 et M2, p. 14. | à verser |
| Bálint Tóth, *Improved lower bound on the thermodynamic pressure of the spin 1/2 Heisenberg ferromagnet* | 1993 | Représentation du spin un demi par cycles d’échange. M4, p. 6 (réf. 36). Voir aussi M1, p. 5, M2, p. 4 et M3, p. 5. | à verser |
| OpenAI, *Spontaneous magnetization in the quantum Heisenberg ferromagnet* | 2026 | Loi des cycles et estimations de diffusion sous obstacles reprises pour le terme dominant. M1, p. 5–8, 16–24 (réf. 15). Voir aussi M2, p. 5 et M3, p. 6–14. | [[3 - Veille OpenAI Math/openai-math-271\|fiche de la famille 271]] |
| OpenAI, *Bloch’s Law for Finite-Range Heisenberg Ferromagnets in Three Dimensions* | 2026 | Identités à une marque et estimations d’exposition utilisées dans la première correction. M2, p. 5–10 (réf. 12). Voir aussi M3, p. 7–14. | [[3 - Veille OpenAI Math/openai-math-271\|fiche de la famille 271]] |
| Taro Asano, *Theorems on the partition functions of the Heisenberg ferromagnets* | 1970 | Contraction des paires de variables en préservant l’absence de zéros. M3, p. 10 (réf. 1). | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Décider si une solution existe|Décider si une solution existe]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-271/README.md`](../../../fiches/openai-math-271/README.md)
