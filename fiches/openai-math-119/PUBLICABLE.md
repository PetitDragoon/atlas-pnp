# Information mutuelle et bruit sur le cube booléen

Quelle fonction d’une entrée uniforme conserve le plus d’information lorsque chaque bit traverse un bruit symétrique indépendant ?

## Résultats des auteurs

À information initiale fixée, les auteurs bornent l’information que conserve un canal binaire appliqué au cube. Une coordonnée avec bruit approprié atteint la borne. Dans le cas d’une fonction booléenne, une coordonnée maximise l’information mutuelle avec le cube bruité. [Sharp binary-information contraction on the discrete cube, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Sharp-binary-information-contraction-on-the-discrete-cube-September-24-2026/main.pdf#page=1)

Pour une fonction booléenne f de moyenne m, l’inégalité de Hellinger donne H(m) − 𝔼H(Tρf) ≤ 1 − H(ρ), où H(t) = √(1 − t²) et Tρ est l’opérateur de bruit. Elle vaut pour tout biais de sortie et toute corrélation ρ entre −1 et 1. Chaque coordonnée, au signe près, atteint l’égalité. [Hellinger contraction with arbitrary Boolean output bias, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Hellinger-contraction-with-arbitrary-Boolean-output-bias-September-24-2026/main.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
