# Comptage et entropie des couplages parfaits

Comment approcher le nombre de couplages parfaits et quelle entropie permettent des probabilités marginales d’arêtes fixées ?

## Résultats des auteurs

Pour tout graphe fini simple non orienté, les auteurs donnent un schéma aléatoire d’approximation relative en temps polynomial en la taille de l’entrée, 1/ε et log(1/δ). L’erreur dépasse ε avec probabilité au plus δ. En l’absence de couplage parfait, la réponse zéro est certaine. [A Fully Polynomial Randomized Approximation Scheme for Perfect Matchings in General Graphs, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fully-Polynomial-Randomized-Approximation-Scheme-for-Perfect-Matchings-in-General-Graphs-September-23-2026/main.pdf#page=1)

Sur un multigraphe sans boucle à 2m sommets et possédant un couplage parfait, fixons des marginales réalisables x. Si F = −Σₑ xₑ log xₑ et B = −Σₑ (1 − xₑ) log(1 − xₑ), les auteurs encadrent l’entropie maximale des lois compatibles entre F − (2 − 2/m)B et F, y compris au bord du polytope. [Entropy and Face Dimension of the Perfect-Matching Polytope, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Entropy-and-Face-Dimension-of-the-Perfect-Matching-Polytope-September-23-2026/main.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
