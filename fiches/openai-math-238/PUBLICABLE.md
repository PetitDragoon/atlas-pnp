# Temps de mélange du battage de Thorp

Combien de battages faut-il pour rendre la permutation de N = 2ᵈ cartes proche de la loi uniforme, quel que soit l’ordre initial ?

## Résultats des manuscrits

Après 1600d battages, la distance en variation totale tend vers zéro. Un comptage des permutations accessibles donne une minoration de 2d−O(1) pour le temps de mélange. [Optimal-order mixing of the Thorp shuffle, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Optimal-order-mixing-of-the-Thorp-shuffle-September-26-2026/paper.pdf#page=1).

Des estimations sur des listes de cartes observées dans des repères aléatoires donnent 32800d battages, puis 512d en combinant le résultat avec le transfert de Fourier associé. [Random coordinate frames and partial permutation laws, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-coordinate-frames-and-partial-permutation-laws-September-26-2026/main.pdf#page=1).

Pour n multiple de huit, un contrôle moyen des images de 7n/8 étiquettes et de la moyenne du signe entraîne que le produit de deux permutations indépendantes de cette loi approche l’uniformité. [From partial permutation information to Fourier bounds, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/From-partial-permutation-information-to-Fourier-bounds-September-26-2026/main.pdf#page=1).

Après avoir observé les trajectoires d’une liste, les auteurs contrôlent les positions d’une seconde liste lorsqu’une fraction positive des étiquettes reste hors des deux listes. Le transfert de Fourier donne une borne de 2048d battages. [Conditional information under deterministic coordinate sweeps, p. 4 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-information-under-deterministic-coordinate-sweeps-September-26-2026/main.pdf#page=4).

En révélant complètement les trajectoires de la moitié des cartes, la permutation conditionnelle des autres se rapproche de l’uniformité en variation totale moyenne après un nombre absolu de balayages des coordonnées. [Conditional permutations in a revealed switching environment, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-permutations-in-a-revealed-switching-environment-September-26-2026/paper.pdf#page=1).

Une contraction au niveau des représentations et un contrôle des densités de routage donnent une borne supérieure d’ordre log N pour la permutation complète. [Routing densities and representation contraction for Thorp sweeps, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Routing-densities-and-representation-contraction-for-Thorp-sweeps-September-26-2026/paper.pdf#page=1).

La symétrie entre lignes et colonnes permet de contrôler les moments d’un balayage et donne le même ordre logarithmique pour le paquet entier. [Row–column symmetry and contraction of coordinate sweeps, p. 1–3 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Row-column-symmetry-and-contraction-of-coordinate-sweeps-September-26-2026/paper.pdf#page=1).

Une estimation de trace par sous-espaces aléatoires montre qu’après un nombre constant de balayages, la distance à la loi uniforme est d’ordre au plus n⁻⁵, uniformément sur le paquet initial. [Random-subspace tests and trace smoothing for coordinate sweeps, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Random-subspace-tests-and-trace-smoothing-for-coordinate-sweeps-September-26-2026/paper.pdf#page=2).

Des estimations d’entropie de compatibilité contrôlent un moment spectral d’ordre fixé du balayage. Elles donnent une distance à l’uniformité tendant vers zéro après un nombre constant de balayages. [Compatibility entropy and the spectrum of a Thorp sweep, p. 4 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Compatibility-entropy-and-the-spectrum-of-a-Thorp-sweep-September-26-2026/paper.pdf#page=4).

Une borne de moments pour les densités tensorielles signées donne la convergence en distance L² de la densité de permutation du paquet entier après un nombre fixé de balayages. [Signed tensor densities and diagram budgets for the Thorp shuffle, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Signed-tensor-densities-and-diagram-budgets-for-coordinate-sweeps-September-26-2026/paper.pdf#page=2).

Une estimation de moments de Schatten après conditionnement sur les trajectoires prescrites passe aux balayages binaires par transfert analytique et donne O(d) battages. [Conditional coordinate sweeps and analytic transfer, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Conditional-coordinate-sweeps-and-analytic-transfer-September-26-2026/main.pdf#page=2).

Une inégalité de permanent à quatre lignes d’exposant strictement inférieur à deux, pour des lois proches de l’uniforme à marginales uniformes, fournit une autre majoration logarithmique. [A strict four-row permanent inequality and permutation moments, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-strict-four-row-permanent-inequality-and-permutation-moments-September-26-2026/main.pdf#page=2).

**Lecture des sources.** Les pages citées ont été consultées pour distinguer les hypothèses et les conclusions propres à chaque manuscrit.
