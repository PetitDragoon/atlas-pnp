# Détection d’un calcul dans des écoulements de Navier–Stokes forcés

Quelles contraintes sur une force lisse permettent encore de lire l’arrêt d’une machine dans le mouvement d’un fluide initialement au repos ?

## Résultats des auteurs

À viscosité calculable positive fixée sur le tore plat de dimension trois, une force lisse, de divergence et de moyenne nulles, périodique après initialisation, fait entrer une particule dans une bande ouverte fixée exactement quand une machine donnée s’arrête sur son entrée. [Finite Instructions and Solenoidal Shear Flows, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/manuscript.pdf#page=2).

Sur le même tore, les dérivées mixtes de la force et de la vitesse peuvent toutes être bornées et de carré intégrable en temps pour la norme spatiale uniforme. L’observation porte sur une particule fixée. [A Fixed Particle Test for Computation in a Forced Viscous Flow, théorème 1, p. 3 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/A-Fixed-Particle-Test-for-Computation-in-a-Forced-Viscous-Flow-September-27-2026/manuscript.pdf#page=3).

Une autre réalisation sur le tore rend la force indépendante du temps après l’instant un, en conservant le même type de détection de l’arrêt. [Universal Computation with Eventually Stationary Navier–Stokes Forcing, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Universal-Computation-with-Eventually-Stationary-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf#page=2).

Une force solénoïdale de moyenne nulle peut aussi être périodique dès l’instant initial. La pression est nulle et le détecteur est une bande ouverte fixe. [Geometric Programs for Solenoidal Forcing, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Geometric-Programs-for-Solenoidal-Forcing-September-27-2026/manuscript.pdf#page=2).

Un codage par instructions sur préfixes donne sur le tore une force générale lisse de moyenne nulle, de période un après chargement. Toutes ses dérivées mixtes sont bornées. [Prefix Instructions and Incompressible Flows, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Prefix-Instructions-and-Incompressible-Flows-September-27-2026/manuscript.pdf#page=2).

Une réalisation à support spatial compact dans ℝ³ permet à la force, à la vitesse et à chacune de leurs dérivées de décroître plus vite que toute puissance inverse du temps. Le corollaire donne une réalisation solénoïdale sur le tore. [Computation under Rapidly Vanishing Navier–Stokes Forcing, p. 4 du PDF (théorème 3.1, corollaire 3.2 p. 8)](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Computation-under-Rapidly-Vanishing-Navier-Stokes-Forcing-September-27-2026/manuscript.pdf#page=4).

Le champ de vitesse lui-même peut signaler l’arrêt, par un test ponctuel sur le tore ou par un test intégral sur ℝ² × 𝕋, pour une viscosité calculable positive. [Velocity-Field Detection of Computation in Forced Navier–Stokes Flows, théorème 1.1, p. 2 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Velocity-Field-Detection-of-Computation-in-Forced-Navier-Stokes-Flows-September-27-2026/manuscript.pdf#page=2).

Dans ℝ³, à support spatial de la force fixé et compact, l’entrée de la particule issue de l’origine dans un demi-espace détecte l’arrêt. Les dérivées d’ordre temporel j de la force et de la vitesse sont en O((1+t)^(−1−j)). [Scalar Potentials and Slow Clocks for Forced Fluid Computation, théorème 1.1, p. 1 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Scalar-Potentials-and-Slow-Clocks-for-Forced-Fluid-Computation-September-27-2026/manuscript.pdf#page=1).

Le transport incompressible de boîtes et un enregistreur à trois piles donnent sur ℝ³ une force à support spatial compact, périodique après chargement. Une particule entre dans un cube ouvert fixé exactement en cas d’arrêt. [Incompressible Box Transport and Finite Computation, théorème 4.1, p. 12 du PDF](https://raw.githubusercontent.com/openai/math/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Incompressible-Box-Transport-and-Finite-Computation-October-6-2026/manuscript.pdf#page=12).

## Vérification de lecture

J’ai relevé pour chaque construction le domaine, l’observable et la contrainte propre à la force. La stationnarité, la périodicité et la décroissance correspondent à des constructions distinctes.
