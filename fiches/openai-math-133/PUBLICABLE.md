# Complexité du raffinement de Weisfeiler et Leman

Quel est le coût de comparer ou d’identifier des graphes par raffinement de tuples de dimension k ?

## Résultats des auteurs

Pour k ≥ 4, les auteurs codent un problème de choix compatibles dans deux graphes sans couleurs. Un choix est détecté en deux tours de raffinement conjoint ou en un tour par coordonnées séparées. Sous une hypothèse exponentielle quantitative pour la satisfaisabilité, ils en tirent des restrictions de temps même pour ces premiers tours. [Parity lifts and bounded-treewidth witnesses for Weisfeiler–Leman equivalence, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Parity-lifts-and-bounded-treewidth-witnesses-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf#page=1)

Décider si un graphe donné est identifié parmi tous les graphes par le raffinement est EXPTIME-complet lorsque la dimension positive est fournie en binaire et le graphe simple sans couleurs sous forme de matrice d’adjacence. [The complexity of identifying a graph by Weisfeiler–Leman refinement, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-complexity-of-identifying-a-graph-by-Weisfeiler-Leman-refinement-September-25-2026/paper.pdf#page=2)

Pour toute dimension fixe assez grande, le pire cas de la décision d’équivalence exige un temps séquentiel déterministe n^Ω(k), même sur des graphes simples connexes sans couleurs, de diamètre au plus deux. L’énoncé couvre les deux conventions de remplacement des coordonnées. [Unconditional time lower bounds for Weisfeiler–Leman equivalence, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Unconditional-time-lower-bounds-for-Weisfeiler-Leman-equivalence-September-25-2026/paper.pdf#page=1)

Lorsque k ≥ 2 fait partie de l’entrée en binaire, l’équivalence de deux graphes pour le raffinement conjoint est EXPTIME-complète. La restriction aux graphes connexes de même ordre et de degré maximal trois conserve cette difficulté. [Variable-dimension Weisfeiler–Leman equivalence on general and subcubic graphs, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Variable-dimension-Weisfeiler-Leman-equivalence-on-general-and-subcubic-graphs-September-25-2026/paper.pdf#page=2)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
