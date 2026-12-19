# Géométrie métrique et circuits arithmétiques · Travaux antérieurs employés

La [fiche de résolution](../../fiches/2026-11-29-resolution-vp-vnp-par-la-geometrie-metrique.md) rapporte deux résultats annoncés. Les renvois ci-dessous proviennent des passages de preuve et des bibliographies du [manuscrit d’Anthropic](https://github.com/anthropics/formal-math/blob/main/vp-vnp/paper.pdf) et du manuscrit d’OpenAI du 23 novembre 2026 à la révision 3344da59 ([texte](veille-vp-vnp/sources-openai/Paper.tex), [références](veille-vp-vnp/sources-openai/references.tex)). Chaque ligne précise si les auteurs appliquent un résultat, reprennent une construction ou redémontrent une variante. Les notices des travaux antérieurs ont été relevées dans ces bibliographies.

## Travaux cités dans les deux démarches

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. G. Valiant, *Completeness classes in algebra* | 1979 | Anthropic, annexes E.1 et M.4. La complétude motive la projection explicite, et le cycle hamiltonien appartient à la classe des sommes sur témoins. OpenAI, corollaire 1.2, utilise la complétude pour transporter la borne. | à verser |
| L. G. Valiant, *Reducibility by algebraic projections* | 1982 | Anthropic, § 1.3, et OpenAI, corollaire 1.2. Les projections algébriques précisent comment transporter la difficulté aux familles complètes. | à verser |
| P. Bürgisser, *Completeness and Reduction in Algebraic Complexity Theory* | 2000 | Anthropic, annexe E.1, cite les constructions classiques. OpenAI cite cet ouvrage pour le transfert par complétude au corollaire 1.2. | à verser |
| P. Bürgisser, *Completeness classes in algebraic complexity theory* | 2024 | Le § 2.7 donne les constructions auxquelles renvoie l’annexe E.1 d’Anthropic. OpenAI cite la synthèse au corollaire 1.2. | [lecture de la proposition 2.2](../../fiches/2026-11-29-blocage-partie-multilineaire.md) |
| L. G. Valiant, S. Skyum, S. Berkowitz et C. Rackoff, *Fast parallel computation of polynomials using few processors* | 1983 | Annexe E, lemme E.4. Autre source de la décomposition équilibrée. OpenAI rapproche aussi sa décomposition du § 2.1 de ce travail. | à verser |

## Manuscrit d’Anthropic

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| V. Strassen, *Relative bilinear complexity and matrix multiplication* | 1987 | Annexe A. Les restrictions et les produits de tenseurs servent à définir les quantités monotones mesurées par les points spectraux. | à verser |
| V. Strassen, *The asymptotic spectrum of tensors* | 1988 | Annexe A.5. Le théorème A.6 adapte la dualité spectrale à la classe de points du manuscrit. L’annexe G en tire des identités de réacheminement. | à verser |
| R. Koekoek, P. A. Lesky et R. F. Swarttouw, *Hypergeometric Orthogonal Polynomials and Their q-Analogues* | 2010 | Annexe B.3. La congruence employée pour croiser deux fils est une troncature de la relation d’orthogonalité des polynômes du § 9.10. | à verser |
| F. Bruhat et J. Tits, *Groupes réductifs sur un corps local. I. Données radicielles valuées* | 1972 | Annexe C. L’identité de croisement sert à établir, pour les distances construites, leur inégalité de milieu. | à verser |
| M. R. Bridson et A. Haefliger, *Metric Spaces of Non-Positive Curvature* | 1999 | Annexes C.5 et O. L’équivalence avec la comparaison des triangles et les projections sur les convexes fournissent des propriétés des espaces métriques employés en D et F. | à verser |
| K.-T. Sturm, *Probability measures on metric spaces of nonpositive curvature* | 2003 | Annexe C.5. La définition par les milieux et l’inégalité du barycentre servent dans l’étude des déplacements en F. | à verser |
| I. D. Berg et I. G. Nikolaev, *Quasilinearization and curvature of Aleksandrov spaces* | 2008 | Annexes C.5 et O. La comparaison des quadrilatères, sous la forme de leur cosinus, intervient dans le cas d’égalité du lemme C.4(f). | à verser |
| Yu. G. Reshetnyak, *Inextensible mappings in a space of curvature no greater than K* | 1968 | Annexe C.5, lemme C.4(b). La comparaison des quadrilatères fournit l’inégalité à quatre points redémontrée en O et employée en D. | à verser |
| N. J. Korevaar et R. M. Schoen, *Sobolev spaces and harmonic maps for metric space targets* | 1993 | Annexe C.5, lemme C.4(b). Seconde référence du manuscrit pour la comparaison des quadrilatères. | à verser |
| P. Enflo, *On the nonexistence of uniform homeomorphisms between Lₚ-spaces* | 1969 | Annexe C.5, lemme C.4(b). La forme faible de la comparaison majore la somme des carrés des diagonales par celle des carrés des côtés. | non versé : cas faible de l’inégalité du lemme C.4(b) |
| T. Sato, *An alternative proof of Berg and Nikolaev’s characterization of CAT(0)-spaces via quadrilateral inequality* | 2009 | Annexe C.5, lemme C.4(b). Autre source citée pour la forme faible de la comparaison des quadrilatères. | non versé : autre preuve du cas faible |
| L. Hyafil, *On the parallel evaluation of multivariate polynomials* | 1979 | Annexe E. Le lemme E.4 reprend l’argument de réduction de profondeur pour isoler des produits de part et d’autre d’une coupure équilibrée. | à verser |
| C. P. Schnorr, *Satisfiability is quasilinear complete in NQL* | 1978 | Annexe I.2, proposition I.1. Une des sources de la simulation quasi linéaire qui traduit les exécutions en calculs sur bande vérifiables. | à verser |
| A. Schönhage, *Storage modification machines* | 1980 | Annexe I.2. Le modèle de machine à pointeurs intervient dans l’évaluation du programme avant sa simulation sur bande. | à verser |
| M. Blum, W. Evans, P. Gemmell, S. Kannan et M. Naor, *Checking the correctness of memories* | 1994 | Annexe I.2. La simulation devine les lectures, puis contrôle la cohérence des accès à chaque adresse. | à verser |
| J. M. Robson, *An O(T log T) reduction from RAM computations to satisfiability* | 1991 | Annexe I.2. Autre source explicitement rattachée à la conversion des accès aléatoires en un calcul vérifiable avec un surcoût quasi linéaire. | à verser |
| Y. Gurevich et S. Shelah, *Nearly linear time* | 1989 | Annexe I.2. La vérification séquentielle des accès triés clôt la simulation de la machine à pointeurs. | à verser |
| J. Hopcroft, W. Paul et L. Valiant, *On time versus space* | 1977 | Annexe I.3. Découper le temps en blocs et relever lequel lit ce qu’un autre a écrit donne les connexions du réseau. | à verser |
| M. Jerrum et M. Snir, *Some exact complexity results for straight-line computations over semirings* | 1982 | Annexe K, lemme K.2. Les arbres d’analyse donnent les exécutions dont les poids s’additionnent pour restituer la sortie. | à verser |
| G. Malod et N. Portier, *Characterizing Valiant’s algebraic complexity classes* | 2008 | Annexe K, lemme K.2. Autre source pour l’interprétation du circuit comme une somme sur ses arbres d’analyse. | à verser |
| D. Eisenbud, *Commutative Algebra with a View Toward Algebraic Geometry* | 1995 | Annexe K. Le théorème 4.19 garantit que le corps résiduel est fini puisqu’il est de type fini comme anneau. | à verser |
| H. J. Ryser, *Combinatorial Mathematics* | 1963 | Corollaire L.3. Une formule de sommation pour le permanent l’écrit avec un terme de degré et de taille polynomiaux pour chaque témoin. | à verser |
| D. G. Glynn, *The permanent of a square matrix* | 2010 | Corollaire L.3. Le manuscrit renvoie aussi à cette expression du permanent lors de la mise en somme sur les signes. | à verser |
| G. Malod, *Polynômes et coefficients* | 2003 | Annexe M.2. Le manuscrit situe sa construction de la projection vers le cycle hamiltonien dans la lignée de cette thèse. | à verser |
| H. Fournier, S. Perifel et R. de Joannis de Verclos, *On fixed-polynomial size circuit lower bounds for uniform polynomials in the sense of Valiant* | 2015 | Annexe M.2. Le manuscrit signale une preuve antérieure de complétude du cycle hamiltonien suivant cette construction. | à verser |
| S. J. Berkowitz, *On computing the determinant in small parallel time using a small number of processors* | 1984 | Remarque N.6. Le circuit polynomial du déterminant transporte la borne annoncée vers les représentations par déterminants. | à verser |

## Vérification formelle du manuscrit d’Anthropic

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| L. de Moura et S. Ullrich, *The Lean 4 theorem prover and programming language* | 2021 | § 3 et annexe Q. Outil de vérification des preuves formelles, dont quatre démonstrations ne sont données intégralement qu’en Lean. | non versé : référence du vérificateur de preuves |
| The mathlib Community, *The Lean mathematical library* | 2020 | § 3 et annexe Q. Bibliothèque importée par les énoncés Lean. La version utilisée est précisée en Q. | non versé : référence de la bibliothèque de formalisation |

## Manuscrit d’OpenAI

| Travail | Année | Rôle dans la preuve | Dans le carnet |
|---|---|---|---|
| Stephen A. Cook, *The complexity of theorem-proving procedures* | 1971 | § 1, après le théorème 1.1. Le tableau d’une exécution acceptante donne un produit de contraintes locales et un choix unique des variables auxiliaires une fois l’exécution fixée. | [vérification locale du calcul](../../fiches/2026-12-01-methode-verification-locale.md) |
| Leonid A. Levin, *Universal sequential search problems* | 1973 | § 1. Seconde référence du tableau de calcul utilisé pour placer le polynôme témoin dans la classe des sommes sur témoins. | [vérification locale du calcul](../../fiches/2026-12-01-methode-verification-locale.md) |
| Meena Mahajan et V. Vinay, *Determinant: combinatorics, algorithms, and complexity* | 1997 | Corollaire 1.2. Le déterminant a des circuits de taille polynomiale sur tout corps. Une petite représentation par un déterminant fournirait donc un petit circuit. | à verser |
| Shlomo Hoory, Nathan Linial et Avi Wigderson, *Expander graphs and their applications* | 2006 | § 2.1. Un graphe de degré borné dont toute coupure équilibrée traverse un nombre linéaire d’arêtes fournit le réseau du cas sans raccourcissement. | à verser |
| Robin Hartshorne, *Algebraic Geometry* | 1977 | § 4.1. Les bornes de degré des images et des intersections, référées au chapitre I, § 7, limitent le degré des équations qui séparent un point de l’image fermée. | à verser |
| Joos Heintz, *Definability and fast quantifier elimination in algebraically closed fields* | 1983 | § 4.1. Le lemme 2 et la proposition 3 sont les références pour les bornes de degré qui permettent la réduction modulo un premier. | à verser |
| T. Lehmkuhl et T. Lickteig, *On the order of approximation in approximative triadic decompositions of tensors* | 1989 | § 4.2. Antécédent de l’usage du degré du graphe pour contrôler un passage à la limite. La proposition 4.2 construit en outre un paramètre séparable. | à verser |
| Peter Bürgisser, *The complexity of factors of multivariate polynomials* | 2004 | § 4.2. L’argument par le degré du graphe avait été utilisé pour les circuits. Le manuscrit donne sa construction avec des équations à évaluation courte. | à verser |
| Zeyu Guo, Nitin Saxena et Amit Sinhababu, *Algebraic dependencies and PSPACE algorithms in approximative complexity over any field* | 2019 | § 4.2. Leur théorème 4.2 fournit le précédent des approximations de degré borné sur tout corps. Le manuscrit établit la version séparable dont il a besoin. | à verser |
| Pierre Cartier, *Une nouvelle opération sur les formes différentielles* | 1957 | § 5.1. L’opération sur les différentielles commute avec le plongement de corps du calcul des résidus. | à verser |
| Nicholas M. Katz, *Nilpotent connections and the monodromy theorem: Applications of a result of Turrittin* | 1970 | § 5.1. Autre référence pour la compatibilité de l’opération sur les différentielles avec le changement de corps. | à verser |
| Karl-Otto Stöhr et José Felipe Voloch, *A formula for the Cartier operator on plane algebraic curves* | 1987 | § 5.1. En une variable de paramètres, le changement de coordonnées redonne la formule de leur théorème 1.1. | à verser |
| Eli Ben-Sasson, Alessandro Chiesa, Daniel Genkin, Eran Tromer et Madars Virza, *SNARKs for C: Verifying program executions succinctly and in zero knowledge* | 2013 | § 6. Le vérificateur de la mémoire à accès aléatoire trie les enregistrements pour comparer lectures et écritures successives. | à verser |
| K. E. Batcher, *Sorting networks and their applications* | 1968 | § 6. Le tri bitonique ordonne les enregistrements par adresse et par date dans un réseau à partenaires fixés. | à verser |
| Prabhakar Raghavan, *Probabilistic construction of deterministic algorithms: approximating packing integer programs* | 1988 | § 7. Les espérances conditionnelles permettent de fixer les déplacements successifs tout en contrôlant leur coût. | à verser |
| Claude (Anthropic), *A 2^{o(n)} Time Algorithm for 3-SAT* | 2026 | § 8. Le manuscrit adapte le croisement entre deux dispositions, l’équilibrage sur grille et l’économie de fil de 11/12 du § 2 de ce travail. | [notice du carnet et dépôt Anthropic](../../fiches/11-sat-sous-exponentiel.md) |
