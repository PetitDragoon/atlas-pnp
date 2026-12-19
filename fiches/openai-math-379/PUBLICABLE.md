# Coûts spectraux des tenseurs et bornes de complexité algébrique

Comment une géométrie des tenseurs permet-elle de borner la taille de circuits et la complexité de calculs arithmétiques ?

## Résultats des auteurs

Pour tout corps et tout placement des indices dans un espace de Hilbert réel, le texte construit des coûts compatibles pour lesquels un bit partagé entre deux sites coûte leur distance. Pour plusieurs sites son coût est la largeur moyenne normalisée de leur enveloppe convexe. [Euclidean geometry in the asymptotic spectrum of tensors, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf#page=2).

Sur tout corps, les sommes d’états associées à des chemins, des arbres et des grilles donnent, selon le manuscrit, les inclusions strictes entre formules, programmes de branchement algébriques, circuits de VP et famille VNP. Les minorations valent pour la complexité de bord des composantes homogènes. [Paths, trees and grids separate Valiant’s hierarchy, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Paths-trees-and-grids-separate-Valiants-hierarchy-November-24-2026/paper.pdf#page=2).

Le polynôme du cycle hamiltonien orienté d’ordre N demande, d’après les auteurs, au moins exp(c(log N)²/(log log N)²) portes sur tout corps lorsque N est assez grand. La borne annoncée pour le permanent exclut la caractéristique deux. [Circuit lower bounds for Hamiltonian cycle and the permanent, théorème 1.1, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026/paper.pdf#page=1).

Pour un groupe abélien fini d’ordre N sur un corps où N est inversible et où existent les racines primitives requises, la transformée de Fourier demande N(log N)^(1/2+o(1)) portes linéaires binaires. Le coût par transformée subsiste pour des entrées indépendantes traitées ensemble. [The logarithmic exponent of finite Fourier transforms, théorème 1.1, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/paper.pdf#page=1).

Une machine de Turing déterministe à plusieurs rubans multiplie deux entiers de n bits en temps n(1+log n)^(1/2+o(1)) et espace O(n). La minoration Ω(n√log n) est conditionnelle à la version faible de l’hypothèse du temps exponentiel énoncée pour 3-SAT. [The logarithmic exponent of integer multiplication on tapes, théorèmes 1.1 et 1.2, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-logarithmic-exponent-of-integer-multiplication-on-tapes-November-24-2026/paper.pdf#page=1).

Le manuscrit conclut que l’exposant de multiplication des matrices carrées est 9/4 sur tout corps. Dans le modèle formel spécifié, il minore aussi par ⌈n^(9/4)/2⌉ le nombre de multiplications ou divisions non scalaires pour deux matrices de taille n. [The matrix multiplication exponent is nine fourths, p. 1 du PDF (théorème 1.1 et corollaire 1.2 p. 2)](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/paper.pdf#page=1).

Pour tout entier r ≥ 3, il existe une constante Bᵣ telle qu’une famille de plus de Bᵣᵏ ensembles distincts, chacun de taille au plus k, contient r ensembles ayant toutes leurs intersections deux à deux égales. [An exponential bound for sunflowers, théorème 1.1, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-exponential-bound-for-sunflowers-November-24-2026/paper.pdf#page=1).

## Vérification de lecture

J’ai vérifié dans les énoncés les modèles de calcul, l’exception de caractéristique pour le permanent et l’hypothèse propre à la minoration sur rubans. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
