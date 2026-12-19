# Transformée de Fourier discrète exacte sous n log n

Peut-on descendre sous le coût n log n lorsque les coefficients complexes sont sans restriction ?

## Résultats des auteurs

Les auteurs donnent pour toute longueur n un algorithme déterministe exact de coût O(n(log n)^(1 − 10⁻¹³)). Le modèle autorise l’arithmétique complexe exacte à coût unitaire et fournit les racines de l’unité spécifiées. L’organisation des tableaux et la préparation des scalaires entrent dans le coût. [An explicit power saving for the exact discrete Fourier transform, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026/main.pdf#page=1)

Le second manuscrit construit, sur une suite non bornée de longueurs, des circuits linéaires non uniformes de taille o(n log n). Le compte comprend additions, soustractions et multiplications scalaires à coefficients complexes sans restriction. [Finite tensor savings and exact Fourier circuits, p. 1, 3 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026/main.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
