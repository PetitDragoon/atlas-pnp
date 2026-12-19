---
aliases:
  - "Famille 205 · Un carré qui contient toutes les représentations du groupe symétrique"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-205/README.md"
---

# Famille 205 · Un carré qui contient toutes les représentations du groupe symétrique

Statut — Appui local au lemme de segment de CYC-0040 et au contrôle de positivité d’un comptage de CYC-0037.  
Relevé — 2026-11-28  
Mots-clés — conjecture de Saxl, coefficient de Kronecker, escalier, contraction de chemin, parité, calcul modulaire  
Concepts — transfert, affine, comptage, verification
Repasse — 2026-12-02, GPT (repasse complète, lot 35)

## Questions et réponses

**Comment choisir une seule partition dont le carré contienne toutes les représentations irréductibles du degré donné ?** En degré triangulaire, la partition en escalier convient. Un seul vecteur de son carré suffit à engendrer un sous-espace qui contient tous les constituants. Aux autres degrés admissibles, le premier manuscrit utilise ce vecteur pour construire une partition convenable.

**Quelle partition donne un carré contenant toutes les irréductibles en degré triangulaire ?** Pour $N=m(m+1)/2$, le carré tensoriel de l’escalier $(m,m-1,\ldots,1)$ contient chaque irréductible du groupe symétrique de degré $N$. En degré général, M1 garantit l’existence d’une partition universelle pour $n$ distinct de 2, 4 et 9.

**Comment savoir si les deux extrémités d’un segment XOR sont compatibles ?** Chaque transition conserve ou échange les deux états. Leur produit échange les états exactement quand la parité des basculements vaut un. Les extrémités imposées doivent donc avoir cette même différence modulo deux. Dans la contraction signée, c’est la non-nullité qui certifie la compatibilité.

## En mots simples

On cherche une seule forme dont le carré contienne toutes les formes de la même taille. Pour une forme en escalier, on détache une bande et un triangle plus petit. Il faut retrouver dans le triangle le vecteur précis qui permet de recommencer. Une fois la bande et le triangle réunis, le même vecteur engendre assez de représentations pour couvrir toute la taille considérée.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — algèbre
- **Transformation** — Suivre un générateur du carré sur les parties d’un diagramme, puis recoller les constituants.
- **Sphère d’accueil** — combinatoire et graphes
- **Outil** — Projeter le générateur sur un triangle plus petit et y retrouver le générateur de l’étape précédente. — ancrage : « Ce renforcement permet de détacher un triangle plus petit et de retrouver son générateur dans la projection. »
- **Hypothèse qui rend l’outil applicable** — Dans le résultat de M2, le degré est triangulaire et la partition choisie est l’escalier correspondant. — ancrage : « Pour chaque entier $m\ge1$, poser $N_m=m(m+1)/2$ et prendre l’escalier $\rho_m=(m,m-1,\ldots,1)$. »
- **Forme d’obstacle levé** — Faire apparaître tous les constituants dans le sous-espace engendré par le même vecteur. — ancrage : « Plus précisément, un même vecteur, construit en alternant les lettres par ligne dans un facteur et par colonne dans l’autre, engendre par permutations simultanées un sous-espace qui contient déjà tous ces constituants. »
- **Ce que l’outil ne donne pas** — Dans la vérification finie de M1, plusieurs résidus nuls peuvent masquer un entier positif.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les manuscrits

Une partition de $n$ est une liste décroissante au sens large d’entiers positifs de somme $n$. Chaque partition $\lambda$ indexe une représentation irréductible complexe $S^\lambda$ des permutations de $n$ objets. Dans son carré tensoriel, on applique la même permutation aux deux facteurs. Le coefficient entier $g(\lambda,\lambda,\nu)$ compte combien de copies de $S^\nu$ on obtient en décomposant ce carré. Le problème demande de choisir une seule forme $\lambda$ dont le carré contienne chaque forme $\nu$ au moins une fois.

**M2 donne la forme aux degrés triangulaires.** Pour chaque entier $m\ge1$, poser $N_m=m(m+1)/2$ et prendre l’escalier $\rho_m=(m,m-1,\ldots,1)$. Pour **toute** partition $\nu$ de $N_m$, on a $g(\rho_m,\rho_m,\nu)>0$. Plus précisément, un même vecteur, construit en alternant les lettres par ligne dans un facteur et par colonne dans l’autre, engendre par permutations simultanées un sous-espace qui contient déjà tous ces constituants. Ce renforcement permet de détacher un triangle plus petit et de retrouver son générateur dans la projection. Pour une bande de largeur deux, une contraction le long d’un chemin de $2m-1$ positions détecte dans le générateur de bande toutes les partitions de cette taille ayant au plus quatre lignes ($m\ge3$). La récurrence recolle bande et triangle. [M2, p. 1, théorème 1.1, p. 7, théorème 3.1, p. 9, proposition 4.2, p. 14, proposition 5.3](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf)

**M1 étend l’existence aux degrés non triangulaires admissibles.** Pour tout entier $n\ge1$ distinct de $2,4,9$, il existe une partition $\lambda$ de $n$ telle que, pour toute partition $\nu$ de $n$, $g(\lambda,\lambda,\nu)>0$. La présence de la représentation signe force la symétrie du diagramme de $\lambda$ sous transposition. Pour les grands degrés, M1 ajoute des cases par paires transposées à un escalier compatible en parité. Il utilise le sous-espace précis de M2 et deux critères suffisants portant sur la forme de la cible. Les contrôles finis règlent notamment les 61 degrés admissibles de 1 à 64 par calcul de caractères. Le contrôle entier rapporté jusqu’au degré 12 trouve aussi l’absence de carré couvrant aux trois degrés exclus. Le corollaire 1.2 donne, pour ces mêmes partitions admissibles et toute puissance de premier $q$, la couverture des caractères unipotents de $\mathrm{GL}_n(\mathbf F_q)$. [M1, p. 2, théorème 1.1 et corollaire 1.2, p. 6, théorème 2.4, p. 28, propositions 6.7 et 7.1, p. 31–32, vérifications](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-Tensor-Squares-for-Symmetric-Groups-September-24-2026/main.pdf)

## Un lemme qui retrouve la parité de CYC-0040

**Fait du laboratoire.** Sur un chemin de quartets XOR déjà reconnus, chaque arête fait passer de l’état privé $y$ à $y\oplus d_i$, où le bit $d_i$ tient compte du port public fixé et des signes de la clause. Deux valeurs imposées aux bouts se prolongent exactement lorsque leur différence modulo deux est la parité des $d_i$. Si elles se prolongent, les bits internes sont déterminés. [CYC-0040, démonstration, § 6](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0040.md)

**Traduction du lemme 5.1 de M2.** La bande du manuscrit porte un tenseur signé $u$. Pour $K=2m-1$, sa contraction avec des matrices $X_1,\ldots,X_K$ de taille deux vaut $(-1)^{m-1}$ fois l’entrée $(1,1)$ du produit $X_1\operatorname{adj}(X_2)X_3\cdots\operatorname{adj}(X_{K-1})X_K$, où $\operatorname{adj}$ est l’adjugée. Pour un segment XOR, choisir $T_0=I$ et pour $T_1$ la matrice qui échange les deux états. À la position $i$, prendre $X_i=T_{d_i}$ si $i$ est impair et $X_i=\operatorname{adj}(T_{d_i})$ si $i$ est pair. En dimension deux l’adjugée est involutive. Le produit devient donc $T_{d_1}\cdots T_{d_K}=T_{d_1\oplus\cdots\oplus d_K}$. Son entrée $(1,1)$ vaut un si les deux bouts peuvent avoir la même valeur, zéro sinon. Pour deux valeurs prescrites $a,b$, incorporer $a\oplus b$ au premier bit $d_1$. On peut allonger tout segment non vide jusqu’à une longueur impaire d’au moins cinq avec des transitions identité. [M2, p. 12, lemme 5.1, équations (5.4) à (5.6)](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf#page=12)

**Contrôle calculé.** En sommant directement les termes de (5.5) pour chaque mot de basculements, extrémités égales, on obtient à cinq positions 16 contractions égales à $1$ et 16 nulles. À sept positions, 64 valent $-1$ et 64 sont nulles. Dans les 160 cas, la contraction est non nulle exactement pour une parité paire. L’exemple à sept positions montre pourquoi il faut tester la non-nullité ou corriger le signe avant de lire une valeur comme un compte. L’appui porte sur la projection d’un segment ordonné. La découverte des quartets au sein des clauses et son coût linéaire reposent sur la preuve du laboratoire.

## Un contrôle de comptage issu de M1

Pour sa vérification finie, M1 certifie qu’un entier de multiplicité est strictement positif dès que son résidu est non nul pour au moins un des deux nombres premiers employés. Les résidus tous nuls laissent la question ouverte. La même implication s’applique à un nombre de modèles. Dans CYC-0037, le témoin à douze lampes donne 238 modèles avec le raccord prescrit contre 243 avec le raccord inverse. J’ai retrouvé 238 en énumérant les 4 096 mots et en contrôlant chaque fenêtre et les deux clauses signées. Une évaluation de ce transfert modulo 7 distingue les deux raccords ($238\equiv0$, $243\equiv5$). Le zéro du bon raccord souligne la limite du test de positivité. Modulo 5, son résidu 3 certifie l’existence de modèles, mais les deux raccords donnent cette fois le même résidu. Ce contrôle arithmétique s’applique au transfert déjà construit, sans fournir de comptage rapide sur tout câblage disjoint. [M1, p. 29–31, calcul modulaire et preuve de la proposition 7.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-Tensor-Squares-for-Symmetric-Groups-September-24-2026/main.pdf#page=29) · [CYC-0037, témoin et sens du raccord](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0037.md)

**Verdict.** La famille fournit une dérivation exacte de la condition de parité du cycle 40 et un contrôle modulaire du comptage du cycle 37. L’universalité des carrés concerne des partitions de taille fixée. Elle ne fournit ici ni encodage de clauses SAT ni nouvelle borne de complexité.

**Portée de la lecture.** J’ai consulté les textes paginés (37 et 17 pages PDF), revu sur les images M1 p. 2 et 31 et M2 p. 1 et 12, puis contrôlé les signes, les exceptions, l’ordre des quantificateurs et les calculs locaux. La notice Lean fournie répertorie `OAI.Saxl.saxl_conjecture` dans `OAI/RepresentationTheory/Saxl/Main.lean`. Cette mention concerne Saxl. Je n’ai compilé ni cette preuve ni les programmes de M1. Les tests de la fiche vérifient les deux rapprochements à la portée indiquée. La contre-lecture a été effectuée par le même lecteur, sans audit indépendant. Révision publique des manuscrits : `3344da59991ed94f9ba711217b29c1d760badfa6`.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui appellent leurs références. [M1, p. 36](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-Tensor-Squares-for-Symmetric-Groups-September-24-2026/main.pdf#page=36) · [M2, p. 16](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Cyclic-Polytabloid-Proof-of-Saxls-Conjecture-September-24-2026/paper.pdf#page=16).

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Andrew A. H. Brown, Stephanie van Willigenburg, Mike Zabrocki, *Expressions for Catalan Kronecker products* | 2010 | M1 [4] · Détermine le support ambiant de la contraction sur une bande impaire. M2 [BWZ10] · Identifie le support du carré de la bande à deux lignes. La preuve doit encore le retrouver dans le vecteur prescrit. | à verser |
| Vesselin Drensky et Antonio Giambruno, *Cocharacters, codimensions and Hilbert series of the polynomial identities for 2 × 2 matrices with involution* | 1994 | M2 [DG94] · Donne le précédent des évaluations alternées de matrices de taille deux avec adjugation. | à verser |
| William Fulton et Joe Harris, *Representation Theory: A First Course* · ISBN 9780387975276 | 1991 | M1 [6] · Donne la décomposition des produits de représentations et la dualité utilisées pour les blocs alternés. M2 [FH91] · Fournit la semi-simplicité et la réciprocité entre induction et restriction. | à verser |
| Christian Ikenmeyer, *The Saxl conjecture and the dominance order* | 2015 | M2 [Ike15] · Fournit la disposition triangulaire des deux couches de tenseurs alternés. | à verser |
| G. D. James, *The Representation Theory of the Symmetric Groups* · ISBN 9783540089483 | 1978 | M1 [10] · Donne la réalisation des modules par polytabloïdes et les règles de branchement employées sur les blocs. M2 [Jam78] · Identifie les modules indexés par les partitions et leur comportement sous dualité et torsion par le signe. | à verser |
| Emmanuel Letellier, *Tensor products of unipotent characters of general linear groups over finite fields* | 2013 | M1 [11] · Transfère la positivité ordinaire aux multiplicités des caractères unipotents. | à verser |
| Emmanuel Letellier et GyeongHyeon Nam, *The Saxl conjecture and the tensor square of unipotent characters of GL\_n(q)* | 2025 | M1 [12] · Rappelle le transfert de positivité utilisé dans le corollaire unipotent. | à verser |
| I. G. Macdonald, *Symmetric Functions and Hall Polynomials* · ISBN 9780198534891 | 1995 | M1 [15] · Fournit les règles de multiplication des fonctions symétriques appliquées au recollement. | à verser |
| OpenAI, *A Cyclic Polytabloid Proof of Saxl's Conjecture* | 2026 | M1 [16] · Fournit le sous-module cyclique de l’escalier, avec son générateur prescrit. | [[3 - Veille OpenAI Math/openai-math-205\|fiche de la famille 205]] |
| H. J. Ryser, *Combinatorial properties of matrices of zeros and ones* | 1957 | M2 [Rys57] · Donne les inégalités de marges dont le cas d’égalité force la sous-figure triangulaire. | à verser |
| Andrei Zelevinsky, *Littlewood–Richardson semigroups* | 1999 | M1 [18] · Permet d’additionner les triples de partitions ayant un coefficient positif. | à verser |

## Liens Obsidian

- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Concept : [[Concepts/Reconnaître des équations linéaires cachées|Reconnaître des équations linéaires cachées]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-205/README.md`](../../../fiches/openai-math-205/README.md)
