---
aliases:
  - "Famille 300 · Paver un opérateur et vérifier une fusion de comptages"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-300/README.md"
---

# Famille 300 · Paver un opérateur et vérifier une fusion de comptages

Statut — Appui local à CYC-0002 par un argument de la preuve de M2  
Relevé — 2026-11-28  
Mots-clés — pavage, topologie forte, blocs indépendants, logarithme formel, frontière  
Concepts — borne, comptage, verification, transfert
Repasse — 2026-12-02, GPT (repasse complète, lot 44)

## Questions et réponses

**Combien de blocs faut-il pour rendre un opérateur presque diagonal sur des vecteurs choisis ?** On fixe le nombre de blocs avant de choisir les vecteurs. Le premier manuscrit pave en norme un opérateur voisin. Le second contrôle l’opérateur donné après compression par une projection qui conserve presque chaque vecteur de test.

**Que change le passage du pavage approché en norme au pavage en topologie forte ?** Le premier théorème borne le nombre de projections par Cε⁻⁶ pour des approximants. La formulation forte permet une borne 5 × 10⁸ ε⁻² pour chaque autoadjoint et chaque sous-algèbre abélienne maximale.

**Comment repérer l’oubli prématuré du bit partagé dans une fusion de CYC-0002 ?** Le coefficient mixte du logarithme de la fonction génératrice est la covariance des deux indicatrices d’échec. Une valeur non nulle exclut l’indépendance requise pour multiplier les comptes après cet oubli.

## En mots simples

On répartit les coordonnées en groupes et on efface les interactions entre groupes. On voudrait que ce qui reste ressemble à une diagonale avec un nombre de groupes fixé à l’avance. Une première possibilité consiste à modifier légèrement l’opérateur sur les vecteurs à tester. Une seconde conserve l’opérateur et mesure l’erreur après une projection qui déplace très peu ces vecteurs. La précision demandée fixe alors à elle seule une borne sur le nombre de groupes.

## Ce qui a débloqué

- **Familles** — spectral, approximation
- **Sphère de départ** — analyse
- **Sphère d’accueil** — analyse
- **Outil** — Pour le pavage fort, contrôler les moments spectraux au moyen des coefficients du logarithme d’un polynôme de déterminants moyens. — ancrage : « Pour établir la localité d’un moment spectral, les auteurs normalisent un polynôme de déterminants moyens afin que son terme constant vaille 1. »
- **Hypothèse qui rend l’outil applicable** — Le contrôle après compression vaut pour toute sous-algèbre abélienne maximale. — ancrage : « Ce résultat quadratique vaut pour toute sous-algèbre abélienne maximale, y compris en l’absence d’espérance conditionnelle normale. »
- **Forme d’obstacle levé** — Il fallait choisir combien de projections suffisent avant de connaître les tests. — ancrage : « Le nombre de projections est fixé avant le choix des tests. »
- **Ce que l’outil ne donne pas** — Dans un comptage par blocs, l’annulation du seul coefficient d’ordre deux laisse des dépendances possibles entre groupes.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que donnent les deux pavages

Dans une matrice, paver consiste à répartir les coordonnées en groupes, à effacer les coefficients entre groupes, puis à comparer le résultat à une diagonale. Les deux manuscrits travaillent aussi en dimension infinie. La « diagonale » y est une sous-algèbre abélienne maximale $A$ d’une algèbre de von Neumann complexe $M\subseteq B(H)$, où $H$ est l’espace de Hilbert sur lequel agissent les opérateurs. Une partition $P$ de l’identité en projections orthogonales $p_i\in A$ donne l’opérateur par blocs $S_P(z)=\sum_i p_i z p_i$. Les données sont une inclusion d’algèbres, un opérateur et des tests vectoriels. La quantité bornée est le nombre de blocs. [M1, p. 1, §1] [M2, p. 1, §1]

**M1 pave un opérateur voisin.** Il existe une constante universelle $C_{\rm ap}>0$ telle que, pour tout $0<\varepsilon<1$, on puisse fixer un entier $R(\varepsilon)\le C_{\rm ap}\varepsilon^{-6}$. Pour toute inclusion comme ci-dessus, tout $x=x^*\in M$, tout ensemble fini $F\subset H$ et tout $\delta>0$, il existe $y=y^*\in M$, une partition $P$ à $R(\varepsilon)$ projections et $a=a^*\in A$ tels que

$$
\|y\|\le 3\|x\|,\quad \|(y-x)\xi\|<\delta\quad(\xi\in F),\qquad
\|a\|\le\|y\|,\quad \|S_P(y)-a\|\le\varepsilon\|y\|.
$$

La proximité de $y$ avec $x$ est testée sur $F$. L’erreur du pavage de $y$ porte sur sa norme entière. Le théorème général s’applique sans séparabilité ni espérance conditionnelle. Lorsque $A$ est l’image d’une espérance conditionnelle normale, le corollaire 1.3 ramène le nombre de blocs à $C\varepsilon^{-2}$ en utilisant M2. [M1, p. 2, théorème 1.1 et corollaire 1.3, p. 46, §7.4] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf)

**M2 conserve l’opérateur $x$ et contrôle sa compression.** Pour tout $0<\varepsilon<1$, fixer $r_\varepsilon=\lceil400\,000\,000\varepsilon^{-2}\rceil+\lceil4/\varepsilon\rceil+1\le500\,000\,000\varepsilon^{-2}$. Pour toute inclusion et tout $x=x^*\in M$, puis pour chaque $F$ fini et $\delta>0$, il existe une partition $P$ à $r_\varepsilon$ projections, $a=a^*\in A$ avec $\|a\|\le\|x\|$, et une projection $q\in M$ tels que

$$
\|(1-q)\xi\|<\delta\quad(\xi\in F),\qquad
\|q(S_P(x)-a)q\|\le\varepsilon\|x\|.
$$

Ainsi $q$ conserve presque chacun des vecteurs de test. Le nombre de projections est fixé avant le choix des tests. La partition, la diagonale et $q$ peuvent en dépendre. Ce résultat quadratique vaut pour toute sous-algèbre abélienne maximale, y compris en l’absence d’espérance conditionnelle normale. [M2, p. 1, définition 1.1 et théorème 1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf)

## Un test exact pour la fusion de CYC-0002

**Fait de la preuve de M2.** Pour établir la localité d’un moment spectral, les auteurs normalisent un polynôme de déterminants moyens afin que son terme constant vaille 1. Sur un ensemble de sommets déconnecté, la matrice se scinde en blocs et les choix aléatoires des blocs sont indépendants. Le polynôme se factorise. Son logarithme formel est donc une somme, et tout coefficient dont le monôme relie deux composantes s’annule. [M2, p. 18, lemme 4.5, preuve p. 19]

**Fait du laboratoire.** Dans le témoin du contradicteur, la fusion réunit les clauses $h\lor u$ et $h\lor v$. Elle doit conserver les affectations compatibles avant de distinguer au bord du parent les cas $u=v$ et $u\ne v$. Les deux cases comptent respectivement 3 et 2 affectations. Dans le cas général, l’arbre est fourni et la borne du cycle est $O(4^w\,\mathrm{poly}(N))$, pour une largeur $w$ et une entrée explicite de longueur binaire $N$. [Rapport CYC-0002](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

**Transfert et calcul.** L’argument du logarithme permet de vérifier si l’on a oublié le bit partagé $h$ trop tôt. Tirons les trois bits uniformément et indépendamment avant d’imposer les clauses. Soient $L$ et $R$ les indicatrices de l’échec de la première et de la seconde clause. Dans $G(s,t)=\mathbb E[(1+sL)(1+tR)]$, le coefficient de $st$ dans $\log G$ vaut $\mathbb E[LR]-\mathbb E[L]\mathbb E[R]$. Un coefficient non nul réfute la factorisation proposée. En conditionnant sur $h$, on obtient le même test dans chacune des deux fibres.

| Bits tirés | $\mathbb E[L]$ | $\mathbb E[R]$ | $\mathbb E[LR]$ | Coefficient mixte |
|---|---:|---:|---:|---:|
| $u,v$ avec $h=0$ | $1/2$ | $1/2$ | $1/4$ | $0$ |
| $u,v$ avec $h=1$ | $0$ | $0$ | $0$ | $0$ |
| $h,u,v$ libres | $1/4$ | $1/4$ | $1/8$ | $1/16$ |

À $h$ fixé, l’indépendance suit directement des bits privés distincts $u,v$. Si $h=0$, seul $(u,v)=(1,1)$ satisfait les deux clauses. Si $h=1$, les quatre couples conviennent. Le tri par égalité redonne $(1,0)+(2,2)=(3,2)$. Oublier $h$ avant de multiplier donnerait une probabilité de double succès de $(3/4)^2=9/16$, alors que le compte exact donne $5/8$.

**Verdict.** Le mécanisme de factorisation de M2 fournit un contrôle exact de la dépendance dans cette fusion déjà établie. Un coefficient mixte nul d’ordre deux ne certifie pas toutes les indépendances entre groupes plus grands. Les théorèmes de pavage ne donnent ni description finie des états de bord ni nouvelle borne de coût pour les construire.

**Contrôles effectués.** Lecture ciblée des textes paginés, avec confrontation aux images de M1 p. 2 et M2 p. 1 et 19. La contre-lecture a porté sur l’ordre des quantificateurs, la norme de référence, l’espérance conditionnelle dans le corollaire et l’indépendance exigée pour factoriser. Les huit triples de bits ont été énumérés en arithmétique rationnelle. L’index Lean fourni ne contient aucune entrée sous « paving ». Cette fiche est la lecture d’un seul intervenant, sans compilation Lean ni audit indépendant des démonstrations.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des manuscrits [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf), ainsi que les passages où chacun emploie ces travaux.

La [liste complète des 24 travaux](../../../laboratoire/02_LITERATURE/pavage-des-operateurs-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous interviennent dans les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| A. W. Marcus, D. A. Spielman et N. Srivastava, [*Interlacing families II: Mixed characteristic polynomials and the Kadison–Singer problem*](<https://arxiv.org/abs/1306.3969v4>) | 2015 | [M1, réf. MSS15, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=10). Borne la plus grande racine du polynôme caractéristique mixte à partir des traces des covariances. | à verser |
| Sorin Popa et Stefaan Vaes, [*Paving over arbitrary MASAs in von Neumann algebras*](<https://arxiv.org/abs/1412.0631v3>) | 2015 | [M1, réf. PV15, p. 46](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=46). La proposition 2.4 relie les deux notions de pavage et permet de transporter la borne sur le nombre de projections. [M2, réf. PV15, p. 2–3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=2). Son obstruction en norme quadratique impose l’exposant deux au nombre de blocs. | à verser |
| OpenAI, [*Quadratic Strong-Operator Paving over Arbitrary Maximal Abelian Subalgebras*](<https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf>) | 2026 | [M1, réf. OpenAI26, p. 46](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=46). Le théorème de pavage fort du manuscrit compagnon donne l’exposant deux du corollaire avec espérance normale. | [Famille 300](#ce-que-donnent-les-deux-pavages) |
| Mohan Ravichandran et Nikhil Srivastava, [*Asymptotically optimal multi-paving*](<https://arxiv.org/abs/1706.03737v2>) | 2021 | [M1, réf. RS21, p. 7, 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=7). Fournit la comparaison de la plus grande racine et le modèle à couleurs indépendantes non uniformes. [M2, réf. RS17, p. 15](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=15). La formule déterminantale et la monotonie des racines permettent de comparer un polynôme de pavage et ses suppressions de sites. | à verser |
| Jacob Feldman et Calvin C. Moore, [*Ergodic equivalence relations, cohomology, and von Neumann algebras. II*](<https://doi.org/10.1090/S0002-9947-1977-0578730-2>) | 1977 | [M1, réf. FM77, p. 31](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Approximation-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=31). Représente l’inclusion de Cartan par une relation d’équivalence mesurée. [M2, réf. FM77, p. 10](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=10). Décrit les normalisateurs et l’espérance diagonale dans la représentation par groupoïde. | à verser |
| Yoshimichi Ueda, [*Amalgamated free product over Cartan subalgebra*](<https://doi.org/10.2140/pjm.1999.191.359>) | 1999 | [M2, réf. Ued99, p. 40](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026/Quadratic-Strong-Operator-Paving-over-Arbitrary-Maximal-Abelian-Subalgebras-September-25-2026.pdf#page=40). Construit le produit libre réduit amalgamé à partir d’espérances normales fidèles. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-300/README.md`](../../../fiches/openai-math-300/README.md)
