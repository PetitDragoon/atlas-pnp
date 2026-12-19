# Reconstitution d’un mot binaire après suppressions indépendantes

Combien de copies endommagées faut-il pour retrouver un mot arbitraire et combien coûte le décodage ?

## Résultats des auteurs

Si la longueur et la probabilité rationnelle de rétention sont connues, un décodeur uniforme réussit avec probabilité au moins 2/3 pour chaque mot. Pour une rétention fixée, le nombre de traces et le temps en bits sont quasipolynomiaux. Ils deviennent polynomiaux si la probabilité de suppression est au plus n^(−ε), avec ε > 0 fixé. [Uniform quasipolynomial-time trace reconstruction, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Uniform-quasipolynomial-time-trace-reconstruction-October-5-2026/uniform-trace-reconstruction.pdf#page=1)

Par une induction sur les positions d’ancrage, les auteurs majorent le nombre de traces par exp(O(p⁻¹(log n)³(1 + log log(2n))⁶)), où p est la rétention. Cette estimation porte sur le nombre d’observations. [A latest-anchor induction with spectrally compact masks for worst-case trace reconstruction, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-latest-anchor-induction-with-spectrally-compact-masks-for-worst-case-trace-reconstruction-October-5-2026/paper.pdf#page=1)

Pour toute probabilité de suppression fixée strictement entre 0 et 1, le nombre de traces nécessaires dans le pire cas est au moins n^Ω(log log n), même avec calcul illimité et pour une probabilité de succès constante strictement positive. [Quantitative lower bounds for trace reconstruction, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/quantitative-lower-bounds-for-trace-reconstruction-September-24-2026/paper.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
