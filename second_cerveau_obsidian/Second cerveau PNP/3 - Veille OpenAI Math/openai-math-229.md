---
aliases:
  - "Famille 229 · Jusqu’où un arbre transmet-il la couleur de sa racine ?"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-229/README.md"
---

# Famille 229 · Jusqu’où un arbre transmet-il la couleur de sa racine ?

Statut — Fiche de lecture ciblée. Appui local à la fusion du cycle 2.  
Relevé — 2026-11-28  
Mots-clés — reconstruction sur un arbre, modèle de Potts, produit de Bayes, capacité non linéaire, comptage sur une frontière  
Concepts — modele, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 37)

## Questions et réponses

**Quand les couleurs visibles très loin dans un arbre permettent-elles encore de deviner celle de la racine mieux qu’au hasard ?** Avec quatre couleurs et une transmission qui favorise la couleur du parent, la perte d’information au seuil se voit en combinant deux branches. Sur un arbre irrégulier infini de degré borné, la reconstruction équivaut à l’existence d’un flot positif jusqu’à l’infini dont le potentiel reste borné sur chaque rayon, pour une transmission strictement comprise entre indépendance et copie parfaite.

**Au seuil dλ² = 1, peut-on reconstruire une racine à quatre couleurs ?** Pour le canal ferromagnétique sur les arbres réguliers ou poissoniens étudiés, l’avantage de reconstruction s’annule à l’égalité. Dans le cas poissonien la moyenne inclut les arbres éteints.

**Quels comptes peut-on multiplier à la fusion du cycle 2 ?** On fixe les bits d’interface communs, puis on combine les poids des deux observations lorsque les parties restantes sont conditionnellement indépendantes. Oublier les bits d’interface avant cette étape perd cette condition.

## En mots simples

Chaque enfant reçoit une couleur dont le tirage dépend de la couleur du parent. L’observateur voit une génération lointaine et connaît les branches qui la relient à la racine. Au seuil, suivre ce que transmet chaque branche au premier ordre laisse ouverte la possibilité d’un petit signal persistant. En réunissant deux branches qui portent encore de l’information, on mesure une perte supplémentaire. Sur les arbres réguliers étudiés, cette perte suffit à faire disparaître l’avantage sur le hasard.

## Ce qui a débloqué

- **Familles** — probabilités, flot et potentiel
- **Sphère de départ** — information
- **Transformation** — On suit les lois conditionnelles de la racine à travers les ramifications et, sur l’arbre irrégulier, on traduit leur persistance en une condition de flot.
- **Sphère d’accueil** — probabilités
- **Outil** — Combiner deux branches pour faire apparaître une perte du troisième ordre. — ancrage : « La preuve obtient une perte cubique en combinant deux branches informatives dans une classe de lois préservée par la récurrence. »
- **Hypothèse qui rend l’outil applicable** — La classe de lois utilisée reste stable lorsque la récurrence combine les observations. — ancrage : « La preuve obtient une perte cubique en combinant deux branches informatives dans une classe de lois préservée par la récurrence. »
- **Forme d’obstacle levé** — Il fallait prouver la disparition d’un signal dont le terme linéaire ne diminue plus au seuil. — ancrage : « Au seuil, le contrôle linéaire seul ne force aucune décroissance. »
- **Ce que l’outil ne donne pas** — Le critère de flot ne couvre pas la copie parfaite.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les trois manuscrits

Une racine reçoit au hasard une couleur parmi trois ou quatre. Chaque enfant reçoit une couleur tirée selon celle de son parent. L’observateur connaît l’arbre et voit les couleurs à la profondeur $n$. Quelle information cette génération conserve-t-elle sur la racine quand $n$ tend vers l’infini ? Les auteurs mesurent la distance moyenne, en variation totale, entre la distribution de la racine après observation et la distribution uniforme initiale. Une limite strictement positive suffit pour parler de reconstruction. À profondeur $n$, sur l’arbre régulier à $d$ enfants, l’observation porte sur $d^n$ couleurs.

**M1 · Quatre couleurs, transmission favorisant la couleur du parent.** Pour $0\leq\lambda\leq1$, une arête transmet la couleur $j$ depuis $i$ avec probabilité $\lambda\mathbf1_{i=j}+(1-\lambda)/4$. Sur tout arbre régulier à $d\geq2$ enfants, ou de Galton–Watson à descendance de Poisson de moyenne réelle $d>0$, le manuscrit prouve la disparition de l’information si $d\lambda^2\leq1$. Le sens déjà connu au-dessus du seuil donne la reconstruction exactement si $d\lambda^2>1$. Dans le modèle de Poisson, l’arbre entier est connu et la moyenne inclut les arbres éteints. Au seuil, le contrôle linéaire seul ne force aucune décroissance. La preuve obtient une perte cubique en combinant deux branches informatives dans une classe de lois préservée par la récurrence. [M1, p. 2, théorème 1.1, p. 6, proposition 3.2, p. 8, proposition 4.1] · [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/four-state-potts.pdf)

**M2 · Quatre couleurs sur un arbre irrégulier.** Sur tout arbre enraciné infini déterministe dont chaque sommet a au plus $B<\infty$ enfants, pour $0<\lambda<1$, la reconstruction équivaut à l’existence d’un flot non négatif de masse strictement positive vers l’infini. Ce flot $\theta$ doit être conservé à chaque sommet hors racine et satisfaire, sur **tout** rayon infini $\xi$, l’inégalité $\sum_{e\in\xi}(\lambda^{-2|e|}\theta(e))^2\leq1$, où $|e|$ est la profondeur de l’enfant. C’est la positivité de la capacité $L^3$. M2 utilise la perte cubique de M1 pour construire le flot dans un sens, puis exploite le flot pour minorer l’information à toute profondeur dans l’autre. L’exclusion de $\lambda=1$ est nécessaire. Sur un rayon unique avec copie parfaite, la couleur se transmet exactement et tout flot positif a un potentiel infini. [M2, p. 1, équations (1.2)–(1.3), p. 2, théorème 1.1] · [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/four-state-capacity.pdf)

**M3 · Trois couleurs, y compris lorsque le canal défavorise la couleur du parent.** Pour tout $-1/2\leq\lambda\leq1$, sur tout arbre régulier à $d\geq2$ enfants ou arbre de Poisson de moyenne $d>1$, la reconstruction a lieu exactement si $d\lambda^2>1$. L’arbre est observé jusqu’au niveau étudié, avec les couleurs de ce niveau, et la moyenne de Poisson inclut l’extinction. À $d=4$ et $\lambda=-1/2$, chaque enfant doit changer de couleur, pourtant l’information disparaît à la limite. M3 obtient aussi un résultat sur des graphes aléatoires à $n$ sommets et trois communautés indépendamment et uniformément attribuées. Pour des probabilités d’arête $a/n$ dans une communauté et $b/n$ entre communautés, avec $a,b>0$ fixés et $(a+2b)/3>1$, le seuil strict est $(a-b)^2>3(a+2b)$. Au-dessus, un algorithme en $O(n\log n)$ dépasse la proportion correcte $1/3$ d’une constante avec probabilité tendant vers un, à permutation des noms près. À l’égalité et en dessous, la proportion correcte moyenne de tout estimateur tend vers $1/3$. [M3, p. 3, théorème 1.1, p. 5, corollaire 1.2] · [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/paper.pdf)

## Une fusion que l’on peut refaire dans le cycle 2

**Fait du laboratoire.** Dans le témoin du contradicteur, deux clauses sœurs sont $A=(h\lor u)$ et $B=(h\lor v)$. Le parent doit compter leurs prolongements selon la parité $u\oplus v$. Le rapport trouve trois triplets de parité nulle et deux de parité un. Dans l’algorithme général, le produit des comptes se fait pour chaque choix compatible sur les bords enfants, puis on somme vers la case du parent. Sur l’arbre fourni, la borne est $O(4^w\,\mathrm{poly}(N))$, où $N$ est la longueur binaire de l’entrée explicite et $w$ sa largeur de coupure. [Témoin et recollement](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0002-critique.md) · [Rapport du cycle 2](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Fait du manuscrit.** Pour une même entrée uniforme à quatre états et deux observations indépendantes conditionnellement à cette entrée, M1 combine leurs distributions conditionnelles $p$ et $q$. Le poids de l’observation conjointe, relativement au produit de ses deux probabilités marginales, est $z=4\sum_i p_iq_i$. Si $z>0$, la probabilité conditionnelle de l’état $i$ devient $4p_iq_i/z$. Si $z=0$, la paire d’observations a une masse nulle. Le lemme demande l’indépendance après fixation de l’entrée et s’applique même à des observations dépourvues de symétrie de couleurs. [M1, p. 4, lemme 2.1]

**Inférence et calcul.** Prenons trois bits uniformes indépendants et choisissons $(h,u)$ comme entrée à quatre états, ordonnés $00,01,10,11$. Une fois cette paire fixée, la réponse de $A$ est déterminée et seule la réponse de $B$ peut dépendre de $v$. L’hypothèse du lemme est donc satisfaite. Après l’observation « clause satisfaite », les deux distributions de $(h,u)$ sont respectivement $(0,1,1,1)/3$ et $(1,1,2,2)/6$. Leur produit donne $z=10/9$ et la distribution conjointe $(0,1,2,2)/5$. Chaque clause est vraie avec probabilité $3/4$. Le nombre de triplets admis par les deux vaut donc $8(3/4)^2(10/9)=5$. On retrouve un triplet quand $h=0$, à savoir $(0,1,1)$, et les quatre choix de $(u,v)$ quand $h=1$. La répartition par parité est bien $(3,2)$. Dans le témoin, la clause unitaire $t$ et l’équation $t=1\oplus u\oplus v$ gardent les trois triplets de parité nulle. Le bit libre $s$ porte le compte final à six.

Le facteur $z$ explique pourquoi multiplier les probabilités marginales des clauses sous-compte leur intersection. Garder ce facteur est indispensable pour retrouver l’effectif à partir de probabilités normalisées. Le calcul éclaire une étape déjà close. Le choix de $(h,u)$ est propre au témoin. La bijection du cycle 2 justifie le recollement sur des frontières affines arbitraires, dont le nombre de cases peut croître exponentiellement avec $w$.

**Limite du rapprochement avec le cycle 16.** Le certificat de la glace doit saturer un excédent entier sur un réseau fini et décider si les flèches observées peuvent être complétées. Le flot de M2 porte une masse positive jusqu’à l’infini sous une contrainte quadratique sur chaque rayon. Aucun passage de cette condition à la saturation des quotas du réseau fini n’est établi. [Audit du cycle 16](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0016-audit.md)

**Verdict.** Le lemme 2.1 de M1 appuie le calcul exact d’une fusion du cycle 2. Les seuils de reconstruction et le critère de capacité ne donnent ici aucune amélioration établie du coût de décision de SAT.

**Contrôles effectués.** Lecture ciblée des trois textes paginés, contrôle de la continuité des 22, 11 et 60 pages respectives, puis confrontation au rendu PDF des pages 2 et 4 de M1, 1 et 2 de M2, 3 et 5 de M3. La contre-lecture a porté sur l’égalité au seuil, le domaine de $\lambda$, la moyenne sans condition de survie et le facteur de normalisation du produit. Une énumération des huit triplets avec arithmétique rationnelle, puis des 32 affectations à cinq bits, retrouve les distributions, les deux cases et le total de six. L’index de formalisation fourni ne liste aucun de ces titres. Les programmes de certification des manuscrits n’ont pas été rejoués et aucune preuve Lean de ces manuscrits n’a été compilée ici. Ces contrôles sont ceux d’un seul lecteur. Révision publique des trois PDF : `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des trois manuscrits ([M1, p. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/four-state-potts.pdf#page=16), [M2, p. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Capacity-Criterion-for-Four-State-Potts-Reconstruction-on-Trees-October-5-2026/four-state-capacity.pdf#page=11), [M3, p. 59–60](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-exact-reconstruction-threshold-for-the-three-state-symmetric-channel-September-25-2026/paper.pdf#page=59)) et les passages qui emploient chaque travail. Les notices et les liens d’accès sont réunis dans le [registre du lot](../../../memoire/bibliographie-a-integrer/2026-12-02-repasse-complete-lot-37.csv).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Harry Kesten et Bernt P. Stigum, [*Additional limit theorems for indecomposable multidimensional Galton–Watson processes*](<https://doi.org/10.1214/aoms/1177699139>) | 1966 | M1 [6], p. 2. Donne la reconstruction au-dessus du seuil par le second moment.<br>M3 [8], p. 3. Donne la direction de reconstruction par second moment au-dessus du seuil. | à verser |
| R. Leroy, *Convergence under subdivision and complexity of polynomial minimization in the simplicial Bernstein basis* | 2012 | M1 [7], p. 9. Certifie le signe des polynômes sur des simplexes par leurs coefficients après subdivision. | à verser |
| R. Lyons, [*Random walks and percolation on trees*](<https://doi.org/10.1214/aop/1176990730>) | 1990 | M1 [8], p. 2. Identifie le nombre de branchement sur l’événement de survie de l’arbre. | à verser |
| Marc Mézard et Andrea Montanari, [*Reconstruction on trees and spin glass transition*](<https://doi.org/10.1007/s10955-006-9162-3>) | 2006 | M1 [9], p. 3. Donne la mise à jour des lois a posteriori avec changement de loi des observations.<br>M2 [4], p. 4. Donne le produit renormalisé des lois conditionnelles de deux observations indépendantes à entrée fixée. | à verser |
| E. Mossel et Y. Peres, [*Information flow on trees*](<https://doi.org/10.1214/aoap/1060202828>) | 2003 | M1 [11], p. 2. Assure la reconstruction au-dessus du seuil via le nombre de branchement. | à verser |
| OpenAI, [*The Reconstruction Threshold for the Ferromagnetic Four-State Potts Model*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Reconstruction-Threshold-for-the-Ferromagnetic-Four-State-Potts-Model-October-5-2026/four-state-potts.pdf>) | 2026 | M2 [7], p. 4. Fournit la classe de lois stable par produit et la perte cubique pour quatre couleurs. | [[3 - Veille OpenAI Math/openai-math-229\|Famille 229, M1]] |
| Robin Pemantle et Yuval Peres, *The critical Ising model on trees, concave recursions and nonlinear capacity* | 2010 | M2 [8], p. 4. Traduit la récurrence de capacité en contrainte de potentiel sur les flots de l’arbre. | à verser |
| Emmanuel Abbe et Colin Sandon, [*Proof of the achievability conjectures for the general stochastic block model*](<https://arxiv.org/abs/1512.09080v4>) | 2018 | M3 [1], p. 34. Donne l’algorithme de détection au-dessus du seuil et la conversion en étiquetage des trois groupes. | à verser |
| Nayantara Bhatnagar et Elitza Maneva, [*A computational method for bounding the probability of reconstruction on trees*](<https://arxiv.org/abs/0903.4812v1>) | 2011 | M3 [2], p. 4–5. Fournit le procédé de discrétisation des lois a posteriori utilisé pour certifier la récurrence. | à verser |
| Marco Formentin et Christof Külske, [*A symmetric entropy bound on the non-reconstruction regime of Markov chains on Galton–Watson trees*](<https://arxiv.org/abs/0903.2962v3>) | 2009 | M3 [5], p. 13. Donne l’identité de récurrence pour l’entropie symétrisée. | à verser |
| Elchanan Mossel, Allan Sly et Youngtak Sohn, [*Exact phase transitions for stochastic block models and reconstruction on trees*](<https://arxiv.org/abs/2212.03362v2>) | 2025 | M3 [10], p. 34. Transfère l’absence de reconstruction de l’arbre vers l’impossibilité de détecter les groupes du graphe. | à verser |
| Allan Sly, [*Reconstruction for the Potts model*](<https://arxiv.org/abs/0811.1208v1>) | 2011 | M3 [13], p. 4. Combine une analyse près de la loi uniforme et une contraction globale, reprise pour traiter les deux régimes. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-229/README.md`](../../../fiches/openai-math-229/README.md)
