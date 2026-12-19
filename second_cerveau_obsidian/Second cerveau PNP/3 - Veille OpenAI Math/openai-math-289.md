---
aliases:
  - "Famille 289 · Quand la proximité des algèbres détermine un changement de coordonnées"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-289/README.md"
---

# Famille 289 · Quand la proximité des algèbres détermine un changement de coordonnées

Statut — Appui explicatif local à CYC-0038 par un argument de M3 sur les projections centrales minimales.  
Relevé — 2026-11-28  
Mots-clés — Kadison–Kastler, algèbres de von Neumann, conjugaison unitaire, projections centrales, composantes connexes  
Concepts — uniforme, restriction, transfert, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 43)

## Questions et réponses

**Deux algèbres peuvent-elles être aussi proches que l’on veut et avoir la même clôture sans qu’un changement de coordonnées unitaire transforme l’une en l’autre ?** Oui pour les algèbres séparables en norme de M3. Leur clôture commune contient des projections qui obligeraient tout unitaire de conjugaison à permuter les coordonnées, et la condition imposée à la limite empêche cette conjugaison.

**Une petite quasi-inclusion unilatérale garantit-elle une petite unitaire d’implémentation ?** Les contre-exemples possèdent des plongements spatiaux, mais chaque unitaire qui les réalise reste à distance positive de l’identité, même lorsque l’écart unilatéral tend vers zéro.

**Que conserve un renommage des variables dans la fusion de composantes de CYC-0038 ?** Il permute les composantes sans changer leur partition en blocs reliés. Cette invariance permet de vérifier la fusion, tandis que reconnaître l’anneau et déterminer sa relation aux ports restent des opérations distinctes.

## En mots simples

On compare deux ensembles d’opérateurs dont chaque élément de la boule unité approche un élément de l’autre. Ils peuvent même avoir la même clôture lorsqu’on teste leur action sur des vecteurs. Dans l’exemple, les opérateurs sont décrits par des suites. Un changement de coordonnées devrait permuter leurs morceaux tout en respectant la condition imposée en bout de suite. Les deux conditions à la limite rendent cela impossible.

## Ce qui a débloqué

- **Familles** — construction, invariants
- **Sphère de départ** — analyse
- **Transformation** — Dans M3, traduire la conjugaison spatiale en une permutation des coordonnées de deux algèbres de suites.
- **Sphère d’accueil** — analyse
- **Outil** — Algèbres de suites définies par des conditions distinctes à la limite. — ancrage : « La preuve forme des algèbres de suites convergentes dont la condition à la limite varie. »
- **Hypothèse qui rend l’outil applicable** — Le centre de chaque algèbre de coordonnée est scalaire, ce qui distingue ses projections dans la clôture. — ancrage : « Lorsque l’algèbre de chaque coordonnée a pour centre les scalaires, les projections sur les coordonnées sont exactement les projections centrales minimales non nulles. »
- **Forme d’obstacle levé** — Il fallait contraindre tous les changements de coordonnées possibles pour pouvoir les exclure. — ancrage : « Toute conjugaison doit donc permuter ces coordonnées. »
- **Ce que l’outil ne donne pas** — M3 exclut la conjugaison spatiale et laisse ouverte la comparaison abstraite de ses deux algèbres.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Les trois résultats des manuscrits

**M1. Un même changement de coordonnées pour toute l’algèbre.** Deux familles d’opérateurs agissent sur le même espace de Hilbert complexe $H$. La distance de Kadison–Kastler mesure en norme d’opérateur le pire écart d’un élément de la boule unité fermée à la boule unité de l’autre algèbre, en prenant le maximum des deux sens. Pour tout $\varepsilon>0$, il existe $\delta(\varepsilon)>0$ valable pour tout $H$ et toutes algèbres de von Neumann $M,N\subseteq B(H)$ d’unité commune $I_H$. Si $d(M,N)<\delta(\varepsilon)$, un unitaire $u$ satisfait simultanément $uMu^*=N$ et $\lVert u-I_H\rVert<\varepsilon$. La tolérance est uniforme même sur les espaces non séparables. L’enjeu est de passer d’approximations choisies élément par élément à un seul opérateur valable pour tous. [M1, p. 2, formule (1.1) et théorème 1.1, p. 3, §1.1] · [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf)

**M2. Une approximation dans un seul sens.** Ici $\gamma(M,N)=\sup_{x\in M,\,\lVert x\rVert\leq 1}\inf_{y\in N}\lVert x-y\rVert$ autorise tout $y\in N$. Il existe un $\varepsilon_0>0$ et des paires d’algèbres de von Neumann $M_n,N_n$ d’unité commune sur des espaces complexes séparables $H_n$ telles que $\gamma(M_n,N_n)\to0$. Pour tout $n$ suffisamment grand, tout unitaire réalisant $uM_nu^*\subseteq N_n$ vérifie $\lVert u-I_{H_n}\rVert\geq\varepsilon_0$. De tels plongements existent dans les exemples. L’obstruction provient de deux matrices unitaires d’ordre $n\geq3$ dont le défaut de commutation vaut $|e^{2\pi i/n}-1|\to0$, tandis qu’un indice d’enroulement vaut 1 et vaudrait 0 pour une paire commutante voisine. La construction ne fournit aucune approximation dans le sens inverse. [M2, p. 1, formule (1.1), p. 2, théorème 1.1, p. 7, lemme 4.1] · [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf)

**M3. Ce qui se perd en passant à la clôture de von Neumann.** Pour tout $\varepsilon>0$, il existe sur un même Hilbert complexe séparable deux C*-algèbres unitaires $A,B$, séparables pour la norme et d’unité $I_H$, telles que $d_{KK}(A,B)<\varepsilon$ et $A''=B''$. Aucun unitaire de $B(H)$ ne conjugue $A$ sur $B$, quelle que soit sa distance à l’identité. L’énoncé laisse ouverte la question d’un isomorphisme abstrait de cette paire. La preuve forme des algèbres de suites convergentes dont la condition à la limite varie. Lorsque l’algèbre de chaque coordonnée a pour centre les scalaires, les projections sur les coordonnées sont exactement les projections centrales minimales non nulles. Toute conjugaison doit donc permuter ces coordonnées. C’est ce passage de la preuve qui concerne le laboratoire. [M3, p. 1, théorème 1.1, pp. 2–4, proposition 2.1 et corollaire 2.4] · [Manuscrit M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/paper.pdf)

## Ce que retrouve le cycle 38

Le localiseur joint deux noms privés lorsqu’ils figurent dans la même clause. Il teste ensuite, sur chaque composante connexe, les types de clauses et les ports publics touchés. Sur le fichier de 921 clauses à douze ports, une copie extérieure conserve une composante de 578 privés correspondant aux 871 occurrences de l’anneau. Sur la variante où une égalité relie un privé de l’anneau à un état du contexte, les deux composantes fusionnent et le localiseur perd son candidat. Le rapport établit séparément la préservation des mots publics pour ce dernier témoin. [Rapport CYC-0038](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0038.md)

## Inférence de transfert et calcul sur le témoin

L’étape commune consiste à caractériser des blocs par leurs projections minimales pour démontrer qu’un renommage doit les transporter. Soit $G$ le graphe des privés construit par le cycle et $T$ sa matrice d’adjacence. Considérons l’algèbre commutative des matrices diagonales $D=\operatorname{diag}(d_i)$ qui commutent avec $T$. L’entrée $(i,j)$ de $DT-TD$ vaut $(d_i-d_j)T_{ij}$. Les coefficients $d_i$ doivent donc être constants sur chaque composante, où ils peuvent être choisis librement. Les projections sont les indicatrices d’unions de composantes. Les projections minimales non nulles sont exactement les indicatrices des composantes individuelles. Une permutation des noms transporte ces projections par conjugaison, et changer les signes des littéraux conserve les arêtes. On obtient ainsi la version finie de l’argument de M3. Ajouter une arête entre deux composantes force leurs deux coefficients à devenir égaux et fait disparaître la projection qui isolait l’anneau.

J’ai recalculé les composantes à partir des clauses, en écartant les noms publics 1 à 12. Les 919 premières clauses donnent les rangs **12 et 578** pour les deux projections minimales. Ajouter la copie $13=603$ donne **13 et 578** sur 921 clauses. Ajouter à la même base le pont $13=25$ donne **590** sur 921 clauses, soit un seul bloc. Ces trois calculs portent sur les incidences, sans appel à un solveur SAT. [DIMACS canonique](../../../laboratoire/07_EXPERIMENTS/CYC-0038/cycle-12-copie-etat.cnf) · [Définition des variantes](../../../laboratoire/07_EXPERIMENTS/CYC-0038/instances.py)

**Verdict.** L’argument de M3 explique exactement la fusion observée dans CYC-0038 et l’invariance des composantes par renommage. La sélection de l’anneau parmi les composantes et le calcul de sa relation aux ports restent à la charge du cycle. Le parcours du graphe réalise déjà le calcul directement. Les seuils de proximité de M1 et M2 portent sur des opérateurs sans encodage fini imposé et ne fournissent ici ni test sur les clauses ni borne de coût supplémentaire.

**Portée des contrôles.** Lecture ciblée du texte paginé et comparaison visuelle des trois théorèmes avec les pages PDF M1 p. 2, M2 p. 2 et M3 p. 1. Les formules du témoin matriciel de M2 p. 7 et l’identification des projections dans M3 p. 3 ont également été relues sur les images. La contre-lecture a distingué les deux distances, l’existence d’un plongement et celle d’un petit unitaire, puis la conjugaison spatiale et l’isomorphisme abstrait. Le calcul local vérifie les trois partitions indiquées. Les preuves intégrales n’ont pas été reproduites et cette lecture individuelle ne constitue pas un audit indépendant. Révision des trois publications étudiées `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf), [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf), [M3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/paper.pdf) et les passages où la démonstration emploie ces travaux. Les numéros de page renvoient au manuscrit citant.

Le [relevé complet des 30 travaux](../../../laboratoire/02_LITERATURE/openai-math-289-travaux-anterieurs.md) détaille les apports à chaque étape.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| J. Cameron, E. Christensen, A. M. Sinclair, R. R. Smith, S. White, A. D. Wiggins, [*Kadison–Kastler stable factors*](<https://arxiv.org/abs/1209.4116>) | 2014 | [M1, réf. 8](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf#page=32) — Mise en position standard du facteur, lemme 4.10 repris p. 32. | à verser |
| E. Christensen, [*Near inclusions of C∗-algebras*](<https://link.springer.com/article/10.1007/BF02392125>) | 1980 | [M1, réf. 13](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf#page=7) — Petit déplacement unitaire d’une sous-algèbre moyennable presque incluse, p. 7. | à verser |
| S. Popa, [*Independence properties in subalgebras of ultraproduct II1 factors*](<https://arxiv.org/abs/1308.3982>) | 2014 | [M1, réf. 36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf#page=17) — Indépendance relative pour choisir une algèbre libre dans l’ultrapuissance, p. 17. | à verser |
| É. Ricard et J. Roydor, [*A noncommutative Amir–Cambern theorem for von Neumann algebras and nuclear C∗-algebras*](<https://arxiv.org/abs/1108.1970>) | 2014 | [M1, réf. 38](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-strong-Kadison-Kastler-stability-September-23-2026/paper.pdf#page=8) — Correction de la multiplication perturbée par une application complètement bornée, p. 8. | à verser |
| Ruy Exel et Terry A. Loring, *Almost commuting unitary matrices* | 1989 | [M2, réf. 5](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf#page=7) — Argument logarithmique qui sépare la paire des couples commutants, p. 7. | à verser |
| Tadeusz Pytlik et Ryszard Szwarc, [*An analytic family of uniformly bounded representations of free groups*](<https://doi.org/10.1007/BF02392596>) | 1986 | [M2, réf. 9](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf#page=3) — Déformation des représentations du groupe libre utilisée dans la construction, p. 3. [M3, réf. 7](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Close-Separable-Cstar-Algebras-Without-Spatial-Conjugacy-October-5-2026/paper.pdf#page=5) — Déformation dont le coefficient distingue les représentations attachées aux coordonnées, p. 5. | à verser |
| Dan Voiculescu, *Asymptotically commuting finite rank unitary operators without commuting approximants* | 1983 | [M2, réf. 11](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Near-Inclusions-of-von-Neumann-Algebras-Without-Small-Spatial-Embeddings-October-5-2026/near-inclusions.pdf#page=7) — Paire de matrices unitaires presque commutantes du contre-exemple, p. 7. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Restreindre les entrées ou les opérations|Restreindre les entrées ou les opérations]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-289/README.md`](../../../fiches/openai-math-289/README.md)
