---
aliases:
  - "Famille 130 · Calculer exactement une transformée de Fourier sous le seuil de n log n"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-130/README.md"
---

# Famille 130 · Calculer exactement une transformée de Fourier sous le seuil de n log n

Statut — Fiche de lecture et rapprochements mathématiques vérifiés sur des cas finis  
Relevé — 2026-11-28  
Mots-clés — transformée de Fourier discrète, convolution, puissances tensorielles, loi hypergéométrique, fusion de tables  
Concepts — modele, uniforme, asymptotique, comptage, transfert
Repasse — 2026-12-02, GPT (repasse pilote) ; complément 2026-12-02, GPT (Fournit, Manque)

## Questions et réponses

**Peut-on calculer exactement toutes les fréquences d’une suite en économisant une partie du travail répété à chaque étage ?** Une économie sur un petit produit tensoriel s’amplifie quand le nombre de facteurs augmente. M1 organise ces calculs pour toute longueur avec préparation des scalaires. M2 obtient un gain sur une suite de longueurs quand la préparation est gratuite.

**Quelle transformation diagonalise la convolution XOR des tables binaires d’une fusion ?** À état commun fixé, la matrice de Walsh–Hadamard transforme la convolution sur les bits en produits composante par composante, avec la normalisation inverse correspondante.

**À quel moment faut-il sommer sur l’état commun dans la fusion témoin ?** Convoluer séparément pour chaque valeur de h conserve la compatibilité. Les deux tables de sortie (1,0) et (2,2) donnent ensemble (3,2).

## En mots simples

Pour calculer toutes les fréquences, on effectue de nombreuses fois la même petite opération. Sur un groupe de coordonnées, quelques appels peuvent être économisés tout en donnant exactement le même résultat. En répétant ce groupe, on amplifie le gain. Une construction prépare aussi les coefficients et adapte le calcul à toute longueur. L’autre garantit des longueurs arbitrairement grandes auxquelles on peut faire cette économie.

## Ce qui a débloqué

- **Familles** — décomposition, construction
- **Sphère de départ** — complexité et algorithmes
- **Sphère d’accueil** — algèbre
- **Outil** — Amplifier l’économie d’un réseau fini par puissances tensorielles et synchroniser les facteurs de Fourier (M1, p. 11–12 ; M2, p. 8 et 14). — ancrage : « Le gain fini s’amplifie ensuite en circuits pour $A^{\otimes k}$ de taille $O(q^k(k+1)^\alpha)$ avec un $\alpha<1$, puis se transmet aux longueurs de Fourier retenues. »
- **Hypothèse qui rend l’outil applicable** — Les constantes du modèle autorisent un calcul arithmétique exact sans plafond sur les valeurs intermédiaires (M1, p. 2–3 ; M2, p. 2). — ancrage : « Une opération complexe exacte coûte une unité, les coefficients et les valeurs intermédiaires peuvent être arbitrairement grands. »
- **Forme d’obstacle levé** — Répéter moins d’opérations tout en calculant chaque sortie exactement, aux longueurs précisées par chaque théorème (M1, p. 2 ; M2, p. 3). — ancrage : « Les articles économisent une partie de ce facteur en regroupant des opérations qui se répètent sur plusieurs coordonnées. »
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Deux résultats sur le coût d’une transformée exacte

Une transformée de Fourier discrète reçoit $n$ nombres complexes. Chacune de ses $n$ sorties est une somme des entrées pondérées par les puissances d’une racine de l’unité. Les deux articles étudient la matrice non normalisée $F_n=(e^{2\pi i jh/n})_{0\le j,h<n}$. Le logarithme de la longueur intervient dans le coût classique de $O(n\log n)$ opérations. Les articles économisent une partie de ce facteur en regroupant des opérations qui se répètent sur plusieurs coordonnées.

**M1 — Un algorithme uniforme à toute longueur.** Pour tout entier $n\ge1$ et tout $x\in\mathbb C^n$, le même algorithme déterministe calcule exactement $F_nx$ en $O(n(\log n)^\theta(\log\log n)^{4-\theta})$ opérations quand $n$ tend vers l’infini, avec $\theta=0{,}999999999999789356\ldots$. Il en résulte la borne plus lisible $O(n(\log n)^{1-10^{-13}})$. Une opération complexe exacte coûte une unité, les coefficients et les valeurs intermédiaires peuvent être arbitrairement grands. L’algorithme reçoit une racine spécifiée d’ordre $D_*<1024n^3$. Il paie la préparation des autres scalaires, la construction des instructions et l’indexation sur des mots de $O(\log(n+2))$ bits. Les constantes de la construction laissent inconnue la longueur à laquelle un calcul pratique en profiterait. [M1, p. 2, théorème 1.1 et corollaire 1.2, p. 3, premier paragraphe] [Manuscrit M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/main.pdf)

La construction commence par une seule matrice $C=\tfrac12\begin{pmatrix}1+i&1-i\\1-i&1+i\end{pmatrix}$. Pour tout entier $k\ge0$, elle applique sa puissance tensorielle $C^{\otimes k}$ aux $2^k$ cases d’un tableau en $O(2^k(k+1)^\theta)$ opérations, en utilisant seulement $i$ et des constantes rationnelles. Elle compile ensuite chaque petite matrice de Fourier en couches qui tiennent sur ses propres coordonnées, synchronise ces couches, puis ramène la longueur demandée à une convolution. Pour **deux** vecteurs quelconques de longueur $n$, trois transformées de longueur $2n-1$ et des produits terme à terme donnent la convolution linéaire, donc le produit exact de deux polynômes complexes de degrés $<n$, avec la même borne asymptotique. Les produits de deux valeurs dépendant des entrées sont alors comptés. L’annexe donne aussi une voie qualitative vers $o(n\log n)$ à toute longueur, à partir de certificats finis et d’un programme qui imprime des circuits et leurs préparations explicites. [M1, p. 11, théorème 2.6, p. 12, proposition 3.1, p. 3, corollaire 1.3, p. 24, §5.5, et annexe A, p. 28–30, théorème A.4]

**M2 — Un gain fini suffit sur une suite de longueurs.** Soit $L(n)$ le nombre minimal de portes d’un circuit linéaire complexe qui calcule $F_nx$ pour tout $x$. Chaque addition, soustraction ou multiplication par un scalaire compte pour une porte. Le graphe et les coefficients peuvent être choisis séparément pour chaque longueur, et leur préparation est gratuite. Pour tout $c>0$ et tout entier $N_0\ge2$, il existe $n\ge N_0$ tel que $L(n)<cn\log_2 n$. La preuve construit la suite de longueurs à partir de produits de nombres premiers distincts. Ce quantificateur réfute la minoration uniforme en longueur $\Omega(n\log n)$ dans ce modèle de circuits non uniformes à coefficients libres. [M2, p. 2, §1.1, p. 3, théorème 1.1] [Manuscrit M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/main.pdf)

M2 prouve qu’il existe une matrice complexe inversible $A$ de largeur $q\ge2$, distincte d’une permutation suivie d’une diagonale inversible, et un entier $b\ge2$ tels que $A^{\otimes b}$ se calcule sur exactement $q^b$ coordonnées avec strictement moins de $bq^{b-1}$ appels à $A$. Pour compter ces seuls appels, on intercale librement permutations et diagonales inversibles. Leurs multiplications scalaires sont payées dans le circuit final. Si toute économie finie était impossible, les lois de coût obtenues pour une même réflexion imposeraient $d\le30$ pour tout entier fixé $d\ge1$. Choisir $d=31$ donne la contradiction. Le gain fini s’amplifie ensuite en circuits pour $A^{\otimes k}$ de taille $O(q^k(k+1)^\alpha)$ avec un $\alpha<1$, puis se transmet aux longueurs de Fourier retenues. [M2, p. 6, définition 2.1, p. 8, lemme 2.3, p. 14, proposition 3.4, p. 46–47, théorème 8.3]

## Travaux antérieurs employés

Liste établie d’après les bibliographies de M1 et M2 et les passages de démonstration qui précisent chaque emprunt, dans la révision du dépôt citée par la fiche. [M1, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/main.pdf#page=31) · [M2, bibliographie](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/main.pdf#page=47).

La [liste complète des 17 travaux](../../../laboratoire/02_LITERATURE/openai-math-130-travaux-anterieurs.md) précise le rôle de chacun. Les travaux ci-dessous portent les étapes décisives.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| M1 [13] · OpenAI, *Integer multiplication below n log n* | 2026 | M1, § 2. Le réseau fini à deux coordonnées de la prop. 8 et du § 3.5 fournit l’économie stricte qui fixe l’exposant explicite. | [[3 - Veille OpenAI Math/openai-math-109\|famille 109]] |
| M1 [12] · OpenAI, *Finite tensor savings and exact Fourier circuits* | 2026 | M1, § 3 et annexe A. Le manuscrit compagnon fournit le mécanisme de largeur exacte et une seconde voie vers les certificats finis. | [famille 130, M2](#deux-résultats-sur-le-coût-dune-transformée-exacte) |
| M2 [12] · Thomas Kailath, Sun-Yuan Kung et Martin Morf, *Displacement ranks of a matrix* | 1979 | M1, p. 15 et M2, p. 11. Le faible rang d’une différence décalée permet de reconstruire les facteurs de convolution. | à verser |
| M2 [13] · Alexey Kuznetsov, *Using q-Calculus to Study LDLᵀ Factorization of a Certain Vandermonde Matrix* | 2018 | M2, p. 13. La factorisation d’une matrice de Vandermonde géométrique donne les facteurs triangulaires de la matrice de Fourier. | à verser |
| M2 [11] · I. J. Good, *The interaction algorithm and practical Fourier analysis* | 1958 | M1, § 5.2 et M2, § 3.3. Les longueurs premières entre elles se séparent en facteurs tensoriels par permutation des indices. | à verser |
| M2 [6] · Leo I. Bluestein, *A Linear Filtering Approach to the Computation of Discrete Fourier Transform* | 1970 | M1, § 5.3. L’identité de phase quadratique ramène une longueur quelconque à une convolution. | à verser |

## Cycle 17 · Calculer les collisions à partir des effectifs par poids

**Fait du laboratoire.** Le cycle tire uniformément une fonction distincte parmi celles calculables avec au plus $m$ portes booléennes. Son profil complet comprend $\ell=n-2$ coefficients cubiques. Soit $P_j$ la probabilité qu’exactement $j$ d’entre eux valent 1. Par symétrie des coordonnées, la probabilité $p_s$ d’un **mot donné** de poids $s$ sur les $k=\lfloor\ell/2\rfloor$ premières positions ne dépend que de $s$. Le cycle calcule l’excès de collisions de deux tirages indépendants par $X=2^k\sum_{s=0}^k\binom ks p_s^2-1$. Il demande si $X\le1/16$ à des longueurs arbitrairement grandes sous le budget de portes prescrit. [Bilan et formule hypergéométrique du cycle 17](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0017.md)

**Inférence de transfert.** La somme hypergéométrique du cycle est un coefficient de produit. Posons $Q(z)=\sum_{j=0}^\ell P_j z^j/\binom{\ell}{j}$. Avec les coefficients binomiaux hors domaine pris égaux à zéro, on obtient

$$
[z^{s+\ell-k}]\,Q(z)(1+z)^{\ell-k}
=\sum_{j=0}^{\ell}\frac{P_j}{\binom{\ell}{j}}\binom{\ell-k}{j-s}=p_s .
$$

En effet, une fois le mot projeté fixé, $j-s$ des $\ell-k$ positions non observées doivent être à 1. La symétrie des coefficients binomiaux donne exactement l’indice $s+\ell-k$ dans le produit. Si les $\ell+1$ masses $P_j$ sont fournies, un seul produit du corollaire 1.3 de M1 donne donc toutes les $p_s$. Les rangées de coefficients binomiaux se préparent par récurrence en $O(\ell)$ opérations et le calcul final de $X$ est linéaire. L’ensemble coûte $O(\ell(\log\ell)^{1-10^{-13}})$ opérations exactes dans le modèle de M1, contre un nombre quadratique de termes pour une évaluation directe des sommes à $k=\lfloor\ell/2\rfloor$. À $n=52,m=104$, le laboratoire dispose de minorations par couche. Le calcul demande leurs masses complètes et la complexité binaire requiert une estimation distincte.

**Contrôle exact.** À $n=m=4$, les effectifs des trois poids sont $(5080,6560,1984)$, sur $13\,624$ fonctions. Avec $\ell=2,k=1$, le polynôme $13\,624\,Q(z)=5080+3280z+1984z^2$ multiplié par $1+z$ donne $8360$ et $5264$ aux degrés 1 et 2. On retrouve $X=149769/2900209<1/16$, au point hors calendrier publié. [Contrôle expérimental du cycle 17](../../../laboratoire/07_EXPERIMENTS/RESULTS/CYC-0017-experience.md)

## Cycle 2 · Rejouer la fusion sur un bord de parité

**Fait du laboratoire.** Dans le témoin du contradicteur, les deux feuilles portent $h\lor u$ et $h\lor v$. Elles doivent s’accorder sur $h$ et la case du parent est indexée par $u\oplus v$. La clause $t$, avec $t=1\oplus u\oplus v$, sélectionne la case zéro. Un bit libre double le résultat. [Témoin et espaces de bord du cycle 2](../../../laboratoire/05_PROOFS/CRITICISM/CYC-0002-critique.md)

**Inférence et calcul.** Pour chaque $h$ fixé, cette fusion est une convolution sur les bits avec addition XOR. Sa transformée utilise $H=\begin{pmatrix}1&1\\1&-1\end{pmatrix}$. En posant $D=\operatorname{diag}(1,i)$, on vérifie $DCD=(1+i)H/2$. Sur $k$ bits, $H^{\otimes k}$ s’obtient donc par le noyau du théorème 2.6 de M1 et deux diagonales dont les coefficients sont des puissances de $i$, avec un facteur global. Les phases s’énumèrent récursivement en $O(2^k)$ opérations. Une fusion de la forme $c(z)=\sum_{u\oplus v=z}f(u)g(v)$ sur deux tables explicites requiert deux transformées directes, un produit terme à terme et l’inverse $2^{-k}H^{\otimes k}$. Son coût arithmétique est $O(2^k(k+1)^\theta)$.

Pour $h=0$, chaque feuille a pour table $(0,1)$, et sa convolution avec elle-même vaut $(1,0)$. Pour $h=1$, on obtient $(1,1)$ puis $(2,2)$. L’addition donne le bord parent $(3,2)$ et le total $2\times3=6$. Sur un bord général, le cycle 2 parcourt le dual de la somme de deux espaces puis restreint chaque indice au bord parent. Étendre cette économie à toutes les fusions et la chiffrer en opérations binaires exigerait une traduction de ces restrictions. [Bilan et borne générale du cycle 2](../../../laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0002.md)

## Portée de la vérification

Lecture ciblée des textes paginés de M1 (31 pages) et M2 (49 pages). Comparaison sur images PDF à 200 dpi des pages 2, 3 et 11 de M1 et 3 et 46 de M2. Contre-lecture des quantificateurs, du coût des scalaires et du passage au modèle bilinéaire. Recalcul décimal de $\theta$ à partir de (1.1), vérification dans les entiers de Gauss de l’identité entre $C$ et $H$, et calcul rationnel des deux témoins. La formule du cycle 17 a aussi été comparée à la somme directe sur chaque distribution concentrée en un poids, pour $2\le\ell\le12$ et $0\le k\le\ell$, soit 814 cas. Ces calculs portent sur les identités de transfert. La construction asymptotique complète des manuscrits n’a pas été exécutée.

L’index officiel `formalization.yaml` de la révision fournie répertorie notamment les déclarations Lean `OAI.PowerSaving.transform_main`, `OAI.PowerSaving.convolution_main` et `OAI.ExactFourier.main_theorem`. Il indique une portée partielle et une revue au statut *unchecked*. Cette lecture constate les déclarations répertoriées. Aucun journal de compilation externe n’a été examiné et aucune preuve Lean n’a été recompilée ici. Les contrôles de la fiche ont été effectués par un seul lecteur.

**Verdict.** M1 fournit une opération exacte pour convertir en bloc les masses par poids du cycle 17 et pour expliquer la fusion XOR du témoin du cycle 2. L’obligation de fréquence du premier et la borne binaire générale du second conservent le statut fixé par le laboratoire.

## Liaisons

- précise : [[1 - Fiches de fond/54-loi-du-poids-cubique-dans-la-boule|Quelle loi suit le poids cubique dans toute la boule de circuits ?]] (exprime par une convolution la conversion des effectifs par poids étudiés dans)

## Liens Obsidian

- Concept : [[Concepts/Choisir le modèle de calcul|Choisir le modèle de calcul]]
- Concept : [[Concepts/Passer de tailles finies à un algorithme uniforme|Passer de tailles finies à un algorithme uniforme]]
- Concept : [[Concepts/Distinguer sous-exponentiel et polynomial|Distinguer sous-exponentiel et polynomial]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-130/README.md`](../../../fiches/openai-math-130/README.md)
