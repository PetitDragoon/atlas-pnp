# Mémoire et précision de la régression gaussienne sans bruit

Combien de mesures linéaires gaussiennes exactes faut-il pour estimer la direction d’un vecteur si la mémoire conservée entre observations est limitée ?

## Résultats des auteurs

Pour tout A > 0 fixé, avec au plus Ad² bits persistants, les auteurs minorent le nombre d’observations par Ω_A(d log(1/ε)). Le signal est uniforme sur la sphère unité et l’erreur angulaire doit être au plus ε ≤ 1/10 avec probabilité au moins 2/3. [Memory and precision in noiseless Gaussian regression, p. 1, 3 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Memory-and-precision-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf#page=1)

Une borne sur l’information contenue dans un message fini après révélation d’une projection indépendante donne le même ordre pour une mémoire o(d²) et un horizon déterministe. L’inégalité d’information accepte aussi un signal de densité bornée par rapport à la loi uniforme sphérique. [Posterior replicas and conditional information in Gaussian regression, p. 1, 3 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Posterior-replicas-and-conditional-information-in-Gaussian-regression-September-27-2026/paper.pdf#page=1)

Pour une loi obtenue en envoyant un cube uniforme sur une portion de sphère, t blocs de Θ(d) mesures ne révèlent que O_A(dt) d’information lorsque chaque message a au plus exp(Ad²) valeurs. Les auteurs traitent aussi des messages accompagnés d’une cellule emboîtée. [Localization costs and information growth for exact Gaussian observations, p. 1, 10 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Localization-costs-and-information-growth-for-exact-Gaussian-observations-September-27-2026/paper.pdf#page=1)

Trois arguments fondés sur des moments de projections de mesures donnent la borne Ω(d log(1/ε)) pour o(d²) bits, sous une réussite moyenne sphérique d’au moins 2/3. Les hypothèses de concentration sur les boules interviennent dans les estimations de projection. [Projection moments, positive cap domination, and Riesz estimates on the sphere, p. 1, 7 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Projection-moments-positive-cap-domination-and-Riesz-estimates-on-the-sphere-September-27-2026/paper.pdf#page=1)

Ce manuscrit compare les projections réutilisant les lignes de mesure et celles fondées sur des lignes indépendantes. Sous les dimensions de blocs précisées, le surcroît d’information conditionnelle est au plus Cd. L’application à horizon fixé donne la borne Ω(d log(1/ε)) pour o(d²) bits et un succès d’au moins 3/5. [Replacing Gaussian observations in memory-constrained inference, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Replacing-Gaussian-observations-in-memory-constrained-inference-September-27-2026/paper.pdf#page=1)

Un conditionnement sur la projection observée dans chaque lot donne, pour une mémoire o(d²), au moins 2⁻¹⁶ d log₂(1/ε) échantillons en dimension assez grande. La borne vaut uniformément pour 0 < ε ≤ 1/10 et une probabilité de succès d’au moins 2/3. [Subsphere methods for memory-sample lower bounds in noiseless Gaussian regression, p. 1–2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Subsphere-methods-for-memory-sample-lower-bounds-in-noiseless-Gaussian-regression-September-27-2026/paper.pdf#page=1)

## Portée de la lecture

Les hypothèses et les conclusions rapportées ici ont été vérifiées dans les passages cités. Cette lecture ne constitue pas une vérification indépendante des démonstrations.
