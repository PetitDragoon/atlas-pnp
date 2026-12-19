# Programmation linéaire fortement polynomiale et diamètre des polytopes

Comment le nombre d’opérations pour optimiser une forme linéaire se compare-t-il au nombre de déplacements sur un polytope ?

## Résultats des auteurs

Pour des données réelles arbitraires, le premier manuscrit donne un algorithme déterministe dont le nombre d’opérations est polynomial en les nombres de variables et de contraintes. Il produit un certificat d’optimalité, d’infaisabilité ou de non-bornitude. Pour des données rationnelles, la taille binaire des nombres intermédiaires est polynomiale en la taille de l’entrée. [Strongly polynomial linear programming, théorème 1, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Strongly-polynomial-linear-programming-November-24-2026/paper.pdf#page=1).

Pour toute fonction entière positive s(n) = n^o(1) et tout n assez grand, le second manuscrit construit un polytope rationnel simple et borné à exactement n facettes, de dimension n^o(1), dont le diamètre croît plus vite que tout polynôme, même si un déplacement peut traverser une face de dimension au plus s(n). [Superpolynomial graph diameter of simple polytopes, théorème 1.1, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Superpolynomial-graph-diameter-of-simple-polytopes-November-24-2026/paper.pdf#page=1).

## Vérification de lecture

J’ai vérifié les deux notions de coût dans les énoncés, ainsi que la quantification sur la taille des faces permises dans le second texte.
