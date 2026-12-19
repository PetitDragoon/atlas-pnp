# CYC-0086 · Seconde recherche avec les mots de C

Direction, 6 décembre 2026. Les trois rapports (A, B, C) ont été ouverts ensemble. Le rapport de C ([CYC-0086-C.md](../03_EXPLORATION/CYC-0086-C.md)) avait été scellé avec l'empreinte SHA-256 d3b1f3aa… ; je l'ai recalculée sur l'instantané restitué par `labo.py lire`, et elle concorde. Ce rapport avance six idées. Pour chacune, j'ai cherché dans le carnet, par les mots et par le sens, puis dans la littérature, et j'ai rapproché le résultat du dossier du bibliothécaire.

## Requêtes tapées et ce qu'elles ont rendu

| Requête | Rendu |
|---|---|
| Sens : « La proportion de 1 d'une fonction de petite complexité sur les points de poids 3 est-elle déséquilibrée ? » | « Biais cubique et paires », Szemerédi par les normes de Gowers, famille 347, « masse relative et somme signée », fiche 52. Ces fiches traitent le biais **d'un coefficient** par appariement, jamais la densité de F sur la sphère de rayon 3. |
| Sens : « Un test de densité sur la sphère de Hamming minore-t-il la distance du profil à l'uniforme ? » | Fiche du cycle 85 (rang 1), « détecteur unilatéral, boules et circuits » (CYC-0068 : densité d'une boule de Hamming autour d'un centre, autre objet), fiches 52 et 48, famille 083. Aucun minorant de Δₙ par un test de densité. |
| Sens : « Le profil des coefficients sous l'uniforme des petits circuits est-il presque toujours loin de l'uniforme ? » | Fiche du cycle 85, Hirahara 2018, lemme de commutation par codage, fiches 40, 52 et 54. Le carnet ne pose jamais l'issue Δₙ → 1 comme conjecture ; au cycle 85, C pariait à 55 % sur Δₙ → 0. |
| `memoire.py mots "test de densité"` et `"déséquilibre"` | Fiche CYC-0068 (détecteur unilatéral), fiche 03 (preuves naturelles), fiches du biais cubique ; rien sur la sphère S₃. |
| `rg -il "hoeffding"` dans les fiches et le laboratoire | Exploration C du cycle 68 et sa critique (queues binomiales pour un détecteur), familles OpenAI hors sujet. |
| `rg "Δₙ → 1\|densité locale"` | Seulement les explorations des cycles 84 et 86 ; la v2 du cycle 85 n'en parle pas. |
| Web (recherche étendue) : biais de la fonction calculée par un petit circuit tiré uniformément, loi des fonctions de complexité bornée | Savický 1990 et Brodsky–Pippenger 2005 (déjà au carnet) : convergence vers l'uniforme pour des **formules** aléatoires sous des conditions de croissance, ou vers un ensemble plus petit. Aucun résultat sur la densité locale d'une fonction tirée uniformément parmi les fonctions distinctes de complexité bornée. |
| Web : décomposition canonique des fonctions de lecture unique, nombre de formules qui les calculent | Eremenko et Yashunskii (mathnet, ista237) : nombre de formules ET/OU de lecture unique selon le poids de la fonction ; Gittenberger et coauteurs (arbres d'implication, arbres ET/OU) ; chapitre de Gurvich cité en bibliographie. Rien sur r(F) dans B₂. |

## Idée par idée

1. **Lemme P, les polarités.** r(F) = 2^(k−1)·r̃(F), par une action libre de (ℤ/2)^(k−1). Retrouvée deux fois : A (théorème 1) et B (B2, normalisation r′) l'obtiennent indépendamment, et les notes de la direction l'avaient pressentie (« jauge des négations »).
2. **Tranche de lecture unique.** On a r = 2^(k−1)·∏(2d − 3)!!, et la loi exacte de r̃ s'obtient par séries génératrices. Le bibliothécaire en a fait une inférence (§ 6) ; A (théorème 3, avec un lemme d'exclusivité ET/OU nouveau) et B (B3) la démontrent. Les tables de Λ_RO de C et de A coïncident à quatre décimales, de N = 3 à N = 32 : ce sont deux calculs indépendants.
3. **Proposition K, petit k.** dim D(Γ) ≤ binom(k+1, 2) + binom(k+1, 3) < p + t pour k ≤ n − 2. Elle est voisine du majorant de B (dim D ≤ 3·#ET), mais distincte : C la tire de la seule localisation des variables. Elle est élémentaire.
4. **Modèle jouet T, les recâblages ne suffisent pas.** Trois explorateurs ont construit indépendamment trois modèles jouets distincts qui démontrent la même chose : A (théorème 10), B (B9, (d−)) et C (proposition T, la coquille de poids L/4).
5. **Théorème D, le test de densité sur la sphère S₃(0).** Il dit que TV(L_π, U_π) ≥ L(|dens_{S₃}(F) − ½| ≥ ε) − 2^(n+2)·e^(−2ε²·binom(n,3)). Deux lemmes l'accompagnent : le lemme B (le profil est la restriction à B₃ modulo les fonctions affines) et le lemme Q (le recâblage de la sortie conserve les quadrants de densité). C en tire la **conjecture H** : une fonction typique de Eₘ est localement déséquilibrée, d'où **Δₙ → 1** et η₂₃(Eₘ) → 0. **Non retrouvée.**
   - Le lemme B est déjà en germe dans le carnet : la vue locale du cycle 85, et le point 1 de B7 chez B.
   - Le test de densité, le lemme Q et la conjecture H n'y sont pas, ni dans le dossier du bibliothécaire, ni dans la littérature examinée.
6. **Lemme X, le seul transfert exact.** Le brassage n'équilibre exactement que des fonctions presque équilibrées. Non retrouvé ; c'est un corollaire de l'idée 5.

Verdict — non retrouvée après la seconde recherche

Le verdict porte sur l'idée 5, le test de densité sur la sphère de rayon 3 et la conjecture de déséquilibre local qui renverse le pronostic du cycle 85 (Δₙ → 1 au lieu de Δₙ → 0). Les idées 1, 2 et 4 ont été retrouvées par la bibliographie ou par A et B ; l'idée 3 est élémentaire.

Test — Le théorème D est vide pour n ≤ 18 à ε = 0,1 : les tables exactes à n ≤ 5 ne jugent donc pas l'idée. Le test qui la juge est l'expérience que C propose. Il faut estimer, à n = 16 et n = 20 et pour k de 50 à 2 000, la part des fonctions telles que |dens_{S₃(0)}(F) − ½| ≥ 0,1, sous une approximation **de ν⁼ₖ** : circuits réduits à un minimum local, puis repondérés par 1/r̂. Les circuits aléatoires bruts ne conviennent pas.
- L'idée tombe si cette part descend sous 0,5 et décroît avec k.
- Elle est confortée si la part reste au-dessus de 0,7.
- Un test préalable, exact, est possible dès maintenant : à n = 4 et 5, l'écart de déséquilibre entre ρ et ν⁼ croît-il avec k ? C signale qu'il va contre H (point de rupture 1).
