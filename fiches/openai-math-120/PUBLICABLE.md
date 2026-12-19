# Couplage maximum et sous-graphes à degrés prescrits

Peut-on trouver un couplage de cardinalité maximale en temps presque linéaire dans la taille du graphe ?

## Résultats des auteurs

Sur un graphe simple non orienté à n sommets et m arêtes, les auteurs construisent un algorithme aléatoire qui renvoie un couplage maximum explicite avec une probabilité d’au moins 2/3. Le temps (n + m)^(1 + o(1)) vaut pour chaque exécution sur une machine à mots logarithmiques. Une réduction donne la même garantie pour trouver un sous-graphe couvrant de degrés prescrits, s’il en existe un. [Almost-Linear-Time Maximum-Cardinality Matching in General Graphs, p. 1, 3 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Almost-Linear-Time-Maximum-Cardinality-Matching-in-Sparse-General-Graphs-September-24-2026/main.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
