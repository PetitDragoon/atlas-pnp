# Comptage exact sous-exponentiel des solutions de k-SAT

Pour une largeur de clause fixée, le nombre exact d’affectations satisfaisantes peut-il se calculer en temps sous-exponentiel ?

## Résultats des auteurs

Pour chaque k ≥ 2 fixé, le manuscrit présente un algorithme déterministe qui compte les solutions d’une k-CNF à n ≥ 20 variables déclarées et m clauses en espace polynomial et en temps polynomial en n+m multiplié par 2 élevé à Oₖ(n log log n / √log n). Appliqué à k = 3, l’algorithme annoncé contredit l’hypothèse du temps exponentiel. [The Exponential Time Hypothesis is False, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-Exponential-Time-Hypothesis-is-False-October-25-2026/paper.pdf#page=2).

## Vérification de lecture

J’ai contrôlé les quantificateurs sur k et la distinction entre le comptage exact déterministe du théorème et l’approximation randomisée du corollaire. Ma vérification porte sur la formulation et la borne annoncée.
