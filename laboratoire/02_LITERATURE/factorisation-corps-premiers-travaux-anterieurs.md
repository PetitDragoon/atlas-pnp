# Factorisation sur les corps premiers · Travaux antérieurs employés

Liste établie d’après la bibliographie du manuscrit et les passages qui citent ces travaux. [M1, p. 47–48](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Deterministic-Polynomial-Factorization-over-Prime-Fields-October-4-2026/Deterministic-Polynomial-Factorization-over-Prime-Fields.pdf#page=47). Les 22 entrées ci-dessous suivent la numérotation de M1. La [fiche de la famille 142](../../fiches/openai-math-142/README.md) présente la réduction et sa limite de coût.

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| E. R. Berlekamp, *Factoring polynomials over finite fields* | 1967 | M1 [2], §9.1, p. 38. Les éléments fixés par le Frobenius séparent les facteurs irréductibles par calcul de noyau. | à verser |
| E. R. Berlekamp, *Factoring polynomials over large finite fields* | 1970 | M1 [3], p. 3. Avec le travail de 1967, donne le cadre de l’algèbre quotient où un élément séparateur livre un facteur par un PGCD. | à verser |
| J. Della Dora, C. Dicrescenzo et D. Duval, *About a new method for computing in algebraic number fields* | 1985 | M1 [5], p. 4 et lemme 2.1, p. 7. Un test de zéro divergent scinde le calcul simultané dans l’algèbre quotient. | à verser |
| D. Duval, *Algebraic numbers: an example of dynamic evaluation* | 1994 | M1 [6], p. 4. Donne le cadre d’évaluation dynamique des calculs aux racines inconnues. | à verser |
| S. D. Galbraith, S. M. Paulus et N. P. Smart, *Arithmetic on superelliptic curves* | 2002 | M1 [8], p. 4 et §5. Antécédent de la représentation des diviseurs par des idéaux pour l’arithmétique sur les courbes. | à verser |
| P. Gille et T. Szamuely, *Central Simple Algebras and Galois Cohomology* | 2006 | M1 [9], p. 16, équation (4.9). Le théorème 90 pour l’extension cyclique fournit le quotient nécessaire au calcul sur les diviseurs. | à verser |
| A. Grothendieck, *Sur la classification des fibrés holomorphes sur la sphère de Riemann* | 1957 | M1 [10], p. 4 et §6. La décomposition des fibrés sur la droite projective explique la structure des ordres employés. | à verser |
| E. Hasanalizade, Q. Shen et P.-J. Wong, *Counting zeros of Dedekind zeta functions* | 2022 | M1 [11], p. 45. Le comptage uniforme des zéros par tranche de hauteur contrôle l’erreur de la formule explicite. | à verser |
| M. Hazewinkel et C. F. Martin, *A short elementary proof of Grothendieck’s theorem on algebraic vectorbundles over the projective line* | 1982 | M1 [12], lemme 6.3, p. 28. Justifie la décomposition du fibré sur le corps de départ, dont le manuscrit redonne la preuve. | à verser |
| F. Hess, *Computing Riemann–Roch spaces in algebraic function fields and related topics* | 2002 | M1 [13], §5, p. 19–22. Antécédent du calcul des espaces de fonctions sous contraintes de diviseur par algèbre linéaire. | à verser |
| G. Ivanyos, P. Kutas et L. Rónyai, *Computing explicit isomorphisms with full matrix algebras over $\mathbf{F}_q(x)$* | 2018 | M1 [14], p. 4 et 25. Le calcul par intersection d’ordres maximaux est repris dans une présentation cyclique qui évite l’oracle de factorisation. | à verser |
| G. Ivanyos, L. Rónyai et J. Schicho, *Splitting full matrix algebras over algebraic number fields* | 2012 | M1 [15], p. 4. Antécédent du passage par les ordres maximaux et les idéaux à gauche minimaux pour résoudre une équation de norme. | à verser |
| K. Khuri-Makdisi, *Linear algebra algorithms for divisors on an algebraic curve* | 2004 | M1 [16], p. 4 et 19. Fournit le modèle d’arithmétique des classes de diviseurs par algèbre linéaire adapté au genre variable. | à verser |
| R. Lidl et H. Niederreiter, *Finite Fields* | 1997 | M1 [17], p. 10, §3. La structure des corps finis sert à construire les extensions auxiliaires. | à verser |
| J. S. Milne, *Abelian varieties* | 1986 | M1 [18], p. 14. La multiplication par un entier premier à la caractéristique est une isogénie surjective. | à verser |
| J. S. Milne, *Jacobian varieties* | 1986 | M1 [19], p. 14. Identifie les classes de diviseurs de degré zéro avec les points géométriques de la jacobienne. | à verser |
| J. Neukirch, *Algebraic Number Theory* | 1999 | M1 [20], p. 46. La factorisation abélienne de la fonction zêta en fonctions de caractères transporte la bande sans zéros. | à verser |
| OpenAI, *Primitive roots for every admissible integer base* | 2026 | M1 [21], théorème 11.1 et proposition 11.3, p. 44–46. Le théorème 1.2 du compagnon fournit la bande sans zéros qui borne les premiers auxiliaires. | [Famille 029](../../fiches/openai-math-029/README.md) |
| S. C. Pohlig et M. E. Hellman, *An improved algorithm for computing logarithms over GF(p) and its cryptographic significance* | 1978 | M1 [23], §2.2, p. 7. Calcule le logarithme dans un sous-groupe primaire un chiffre à la fois. | à verser |
| B. Poonen et E. F. Schaefer, *Explicit descent for Jacobians of cyclic covers of the projective line* | 1997 | M1 [24], §4.2, p. 14. Les diviseurs de ramification et l’action du revêtement fournissent le modèle de descente enrichi par le diviseur à l’infini. | à verser |
| L. Rónyai, *Factoring polynomials over finite fields* | 1988 | M1 [25], §2.4, p. 9. La séparation en degré pair sous non-résidu fourni est redémontrée en orientant les paires. | à verser |
| The Stacks Project Authors, *The Stacks Project* | 2026 | M1 [29], p. 14 et 22. La formule de ramification donne le genre et l’inégalité de Riemann–Roch assure l’existence d’une fonction pour réduire le diviseur. | à verser |
