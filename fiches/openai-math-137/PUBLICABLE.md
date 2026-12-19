# Simulation d’une machine à une bande en espace réduit

Combien de bits de travail faut-il pour retrouver l’état d’une machine déterministe après au plus T étapes ?

## Résultats des auteurs

Pour une machine fixée à une bande inscriptible et une tête sur cette bande, les auteurs bornent l’espace de simulation par O(T^(2/5) polylog(T + 2)). Le plafond T est fourni en binaire et les symboles initiaux accessibles doivent être calculables en espace polylogarithmique. L’énoncé autorise un nombre fixé de têtes en lecture seule et laisse libre le temps du simulateur. [Simulating One-Tape Time in Two-Fifths-Power Space, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
