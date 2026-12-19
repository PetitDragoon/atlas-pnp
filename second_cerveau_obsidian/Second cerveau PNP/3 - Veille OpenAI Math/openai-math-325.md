---
aliases:
  - "Famille 325 · L’inégalité de Crouzeix et les quatre états du cercle"
origine: "veille"
releve: "2026-11-28"
source: "fiches/openai-math-325/README.md"
---

# Famille 325 · L’inégalité de Crouzeix et les quatre états du cercle

Statut — Appui local au contrôle du comptage périodique de CYC-0037  
Relevé — 2026-11-28  
Mots-clés — image numérique, polynômes de matrices, sous-espace invariant, lampes en cercle  
Concepts — borne, compression, comptage, verification, transfert
Repasse — 2026-12-03, GPT (repasse complète, lot 46)

## Questions et réponses

**Jusqu’à quel point un polynôme peut-il amplifier une matrice si l’on connaît seulement ses valeurs sur l’ensemble des moyennes prises sur les vecteurs unitaires ?** Sa norme après évaluation est au plus le double de la plus grande norme de ses valeurs sur cet ensemble. Le facteur reste le même pour des coefficients de toute taille et il est déjà atteint par une matrice de taille deux.

**Quelle constante contrôle l’évaluation d’un polynôme matriciel sur l’image numérique de la matrice ?** Le premier texte obtient la constante deux, quelle que soit la taille des coefficients. Une matrice de taille deux et le polynôme identité atteignent cette borne.

**D’où vient la différence constante entre les traces de la matrice complète du cercle et de sa compression ?** La différence entre les deux coordonnées centrales est conservée. Sur le quotient de dimension un, la matrice agit par l’identité, ce qui ajoute un à chaque trace de puissance.

## En mots simples

À une matrice, on associe la région du plan décrite par ses valeurs moyennes sur les vecteurs de longueur un. On y mesure la plus grande valeur du polynôme, mais on cherche à contrôler ce qu’il fait lorsqu’on l’applique à la matrice elle-même. La difficulté subsiste lorsque les coefficients sont à leur tour des matrices et que l’ordre des produits compte. L’amplification reste bornée par le double de la valeur mesurée sur la région. Un exemple à deux dimensions atteint exactement ce facteur.

## Ce qui a débloqué

- **Familles** — transformation, optimisation
- **Sphère de départ** — analyse
- **Transformation** — Dans M1, comparer les évaluations avec les deux ordres des coefficients. Dans M2, chercher un changement de base de conditionnement minimal rendant l’image conforme contractante.
- **Sphère d’accueil** — analyse
- **Outil** — M2 choisit une métrique optimale et représente toutes les évaluations par une même densité positive sur le bord. — ancrage : « Pour la métrique minimisante choisie, une même densité matricielle positive et continue sur le cercle, d’intégrale $I_n$, représente les évaluations en $SAS^{-1}$ pour **tout** $m\geq1$ et toute fonction à valeurs matricielles holomorphe au voisinage de $\overline\Omega$. »
- **Hypothèse qui rend l’outil applicable** — Dans M2, le domaine utilisé pour la représentation est convexe, borné, entoure l’image numérique et possède un bord analytique régulier. — ancrage : « Pour une matrice de taille finie, on choisit un ouvert convexe borné $\Omega$ contenant $W(A)$, dont le bord est une courbe de Jordan régulière et analytique réelle. »
- **Forme d’obstacle levé** — Obtenir le même contrôle pour des coefficients matriciels de toute taille malgré l’ordre des produits. — ancrage : « Le terme *complète* signifie que la constante vaut aussi pour toute taille des coefficients. La preuve traite un polynôme à la fois et conserve les deux ordres de multiplication des coefficients. »
- **Ce que l’outil ne donne pas** — Dans le transfert au comptage, la récurrence repose sur un sous-espace invariant et sur l’action du quotient pour le bloc périodique étudié.
- **Rapport aux barrières** — relativisation : sans objet ; preuves naturelles : sans objet ; algébrisation : sans objet

## Ce que démontrent les deux manuscrits

**M1.** Jusqu’où une matrice peut-elle amplifier un vecteur lorsqu’on lui applique un polynôme ? Pour une matrice complexe $A$ de taille $n$, son *image numérique* $W(A)$ est l’ensemble des nombres $u^*Au$ obtenus sur les vecteurs unitaires. M1 majore l’amplification à partir des seules valeurs du polynôme sur cet ensemble du plan. Pour tous $n,m\geq1$, tout $d\geq0$ et tous coefficients $B_k$ de taille $m\times m$, si $P(z)=\sum_{k=0}^d B_k z^k$, alors

$$
\left\|\sum_{k=0}^d A^k\otimes B_k\right\|\ \leq\ 2\max_{z\in W(A)}\|P(z)\|.
$$

La norme est celle des opérateurs pour la norme euclidienne. Le terme *complète* signifie que la constante vaut aussi pour toute taille des coefficients. La preuve traite un polynôme à la fois et conserve les deux ordres de multiplication des coefficients. Le facteur 2 est optimal dès $n=2$, $m=d=1$. Pour $P(z)=z$ et $A$ dont l’unique entrée non nulle est $A_{12}=2$, la norme vaut 2, tandis que $|u^*Au|=2|u_1u_2|\leq1$ atteint 1. [M1, p. 1, théorème 1.1 et p. 10, témoin d’optimalité](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/paper.pdf)

**M2.** Pour une matrice de taille finie, on choisit un ouvert convexe borné $\Omega$ contenant $W(A)$, dont le bord est une courbe de Jordan régulière et analytique réelle. Si $f$ envoie conformément cet ouvert sur le disque unité, il existe un changement de base positif $S$ de conditionnement optimal $\kappa\leq2$ qui rend $Sf(A)S^{-1}$ contractant. Pour la métrique minimisante choisie, une même densité matricielle positive et continue sur le cercle, d’intégrale $I_n$, représente les évaluations en $SAS^{-1}$ pour **tout** $m\geq1$ et toute fonction à valeurs matricielles holomorphe au voisinage de $\overline\Omega$. M2 étend ensuite l’inégalité aux opérateurs bornés sur un espace de Hilbert complexe, même non séparable. Une étape de sa preuve se transpose au cercle de lampes. Pour conserver les puissances de $A$ appliquées à un vecteur jusqu’au degré $d$, on peut comprimer $A$ sur l’espace engendré par les itérés de ce vecteur jusqu’à $d$. Chaque multiplication utile conserve ainsi sa valeur. [M2, p. 2, théorèmes 1.2 et 1.3, et p. 16–17, corollaire 6.3 et preuve](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf)

## Ce que compte le laboratoire

Dans le témoin périodique à $6t$ lampes, chacune des $t$ clauses positives porte sur trois ports successifs. Le cycle compte les mots autorisés par $\operatorname{tr}(B^t)$, où $B$ raccorde les quatre états $00,01,10,11$ des deux lampes de bord. Il trouve 19 mots à $t=1$ et 5 123 696 419 à $t=8$. La question ouverte porte sur le comptage exact pour des câblages disjoints arbitraires. [Démonstration de CYC-0037, §1 et §4](../../../laboratoire/05_PROOFS/DRAFTS/CYC-0037.md)

## Transfert vérifié sur le bloc périodique

**Inférence.** L’idée de compression de M2 invite à chercher les itérés qui restent dans un même sous-espace. Ici, la différence des lignes $01$ et $10$ de $B$ est $(0,1,-1,0)$. La différence entre ces deux coordonnées se conserve donc à chaque multiplication. Le sous-espace des vecteurs $(a,b,b,c)$ est invariant et, sur le quotient de dimension un qui mémorise cette différence, $B$ agit par l’identité. Sur le sous-espace lui-même, les trois coordonnées $(a,b,c)$ évoluent suivant

$$
C=\begin{pmatrix}3&8&2\\3&12&4\\1&7&3\end{pmatrix}.
$$

Dans une base adaptée, les deux blocs diagonaux de $B^t$ sont donc $C^t$ et $1$. Le terme du quotient est indispensable pour retrouver le compte entier. Le polynôme caractéristique de $C$ est $X^3-18X^2+27X-2$. En posant $s_t=\operatorname{tr}(C^t)$, les trois valeurs initiales $3,18,270$ et la récurrence $s_{t+3}=18s_{t+2}-27s_{t+1}+2s_t$ donnent le compte $1+s_t$.

**Contrôles.** En arithmétique entière, la différence des deux traces vaut 1 à chaque puissance de 0 à 8. À $t=8$, la récurrence donne $s_8=5\,123\,696\,418$. À $t=4096$, son résultat augmenté de 1 coïncide exactement avec celui de douze élévations au carré de $B$ et comporte les 16 515 bits annoncés. Les énoncés ont été relus sur les pages originales de M1 p. 1 et de M2 p. 2 et 17, avec contrôle du sens de la borne et de la condition sur $\overline\Omega$. L’index Lean répertorie notamment les déclarations DirectCrouzeix et StructuralCrouzeix. La lecture de cet index ne vérifie ni leur compilation ni la récurrence locale. Contrôle par un seul lecteur, sans audit indépendant. [Mesures du cycle](../../../laboratoire/07_EXPERIMENTS/CYC-0037/mesures.json) · [Index des formalisations](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/lean/formalization.yaml)

**Verdict.** La compression utilisée dans la preuve de M2 fournit un second calcul exact du compte périodique de CYC-0037, moyennant la vérification du quotient propre à son bloc. L’inégalité de norme seule donne un majorant. L’extension de la récurrence aux câblages arbitraires et un gain de temps mesuré restent à établir.

## Travaux antérieurs employés

Liste établie d’après les bibliographies des deux manuscrits et les passages qui emploient ces travaux dans [M1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-direct-proof-of-the-complete-Crouzeix-inequality-September-26-2026/paper.pdf) et [M2](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-complete-Crouzeix-theorem-September-23-2026/paper.pdf). Les repères entre crochets reprennent les entrées des bibliographies de chaque manuscrit.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. V. Ahlfors, *Complex Analysis* | 1979 | M1 [2] et M2 [2] · Les deux preuves utilisent l’uniformisation conforme et la réflexion analytique pour les coordonnées de bord. | à verser |
| B. Beckermann, *Image numérique, GMRES et polynômes de Faber* | 2005 | M1 [4] et M2 [5] · La normalisation des polynômes associés à la coordonnée extérieure sert au calcul des coefficients dans les deux textes. | à verser |
| B. Beckermann et M. Crouzeix, *Faber polynomials of matrices for non-convex sets* | 2014 | M1 [5] et M2 [6] · Les deux textes identifient les parties polynomiales dans la coordonnée extérieure avec les polynômes de cette construction. | à verser |
| B. Beckermann et N. Stylianopoulos, *Bergman Orthogonal Polynomials and the Grunsky Matrix* | 2018 | M1 [6] et M2 [7] · Les équations (1.1)–(1.3) donnent la normalisation classique des coefficients mixtes. Les manuscrits établissent leur propre estimation sans poids. | à verser |
| M. Crouzeix et C. Palencia, *The numerical range is a (1 + √2)-spectral set* | 2017 | M1 [10] et M2 [11] · Les deux textes reprennent le noyau positif de double couche, puis établissent la positivité et les estimations nécessaires à la constante deux. | à verser |
| B. Delyon et F. Delyon, *Generalization of von Neumann’s spectral sets and integral representation of operators* | 1999 | M1 [11] et M2 [12] · Le noyau de double couche intervient dans les deux preuves. L’équation (7) du §2 donne à M2 la représentation positive par la résolvante du disque. | à verser |
| F. Hausdorff, *Der Wertvorrat einer Bilinearform* | 1919 | M1 [12] et M2 [13] · Les deux preuves redémontrent la convexité de l’image numérique par compression en dimension deux. | à verser |
| O. Toeplitz, *Das algebraische Analogon zu einem Satze von Fejér* | 1918 | M1 [18] et M2 [26] · Les deux manuscrits attribuent aussi à ce travail le théorème de convexité utilisé pour entourer l’image numérique. | à verser |
| M. S. Brodskiĭ, *Unitary operator colligations and their characteristic functions* | 1978 | M2 [8] · Au §2 de M2, l’identité de norme de la fonction de transfert découle de la réalisation unitaire. | à verser |
| V. E. Katsnelson, A. Ya. Kheifets, P. M. Yuditskii, *An abstract interpolation problem and the extension theory of isometric operators* | 1997 | M2 [15] · M2 reprend le passage d’une identité de bilan à une isométrie pour réaliser les données extrémales. | à verser |
| R. T. Rockafellar, *Convex Analysis* | 1970 | M2 [22] · Au §2, la séparation convexe fournit les formes qui distinguent les données extrémales de l’ensemble strictement admissible. | à verser |
| C. Runge, *Zur Theorie der eindeutigen analytischen Functionen* | 1885 | M2 [23] · Le §6 de M2 approche les fonctions par des polynômes sur le compact de complémentaire connexe pour étendre l’inégalité. | à verser |
| P. Stein, *Some General Theorems on Iterants* | 1952 | M2 [24] · Le §2 de M2 reprend le critère de métrique positive et construit un témoin strictement admissible. | à verser |
| B. Sz.-Nagy, *Sur les contractions de l’espace de Hilbert* | 1953 | M2 [25] · M2 rattache au théorème I la compression commune de sa représentation positive et en construit explicitement la densité. | à verser |

Pour M2 [15], le titre ci-dessus est celui de la bibliographie et de la page de titre du PDF cité. La notice arXiv de cette même version affiche « Hermitian Operators ».

## Liaisons

- précise : [[2 - Constatations du laboratoire/2026-11-28-blocs-disjoints-trouver-et-compter|Les 256 combinaisons du cercle : trouver un réglage et les compter tous]] (exprime par une récurrence à trois termes le compteur périodique de)

## Liens Obsidian

- Concept : [[Concepts/Borner les ressources nécessaires|Borner les ressources nécessaires]]
- Concept : [[Concepts/Réduire la taille d'une représentation|Réduire la taille d’une représentation]]
- Concept : [[Concepts/Compter les solutions|Compter les solutions]]
- Concept : [[Concepts/Contrôler un témoin ou une preuve|Contrôler un témoin ou une preuve]]
- Concept : [[Concepts/Transporter un résultat entre deux problèmes|Transporter un résultat entre deux problèmes]]
- Fiche d'origine, qui fait foi : [`fiches/openai-math-325/README.md`](../../../fiches/openai-math-325/README.md)
