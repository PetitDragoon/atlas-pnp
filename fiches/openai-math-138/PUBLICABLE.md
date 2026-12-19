# Temps et mémoire pour le problème de la somme de sous-ensemble

Peut-on améliorer l’exposant temporel ou limiter la mémoire nécessaire pour décider si un sous-ensemble atteint une somme donnée ?

## Résultats des auteurs

Pour n entiers dont les longueurs binaires sont polynomialement bornées, les auteurs donnent un algorithme classique aléatoire à erreur bornée de temps O(2^(0,49n)) sur une machine à mots. La borne de temps vaut à chaque exécution. [Subset Sum in Time $O(2^{0.49n})$ , p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subset-Sum-in-Time-2-power-0-49n-October-4-2026/subset-sum.pdf#page=1)

Un autre algorithme utilise un temps poly(n)·2^(n/2) et O(2^(n/5)) mots inscriptibles de O(n + b) bits, où b est la longueur maximale des entiers. Le rejet est certain quand il n’y a pas de solution. Sinon la réponse est correcte avec probabilité au moins 2/3. [A Low-Space Algorithm for Worst-Case Subset Sum, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Low-Space-Algorithm-for-Worst-Case-Subset-Sum-September-26-2026/paper.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
