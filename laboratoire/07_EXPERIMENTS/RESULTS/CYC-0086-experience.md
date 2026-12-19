<!-- CYC-0086 · rédacteur (phase 6) · 2026-12-06 · modèle claude-opus-5-5 · programme écrit sans reprendre le code des explorateurs (lus, non modifiés) · aucune opération git, aucun téléchargement -->

# CYC-0086 · Expérience du rédacteur : multiplicité, brassage, rejet et test préalable de H

## Questions et réponses

**Les tables des trois explorateurs sont-elles justes ?** Oui. Un programme indépendant redonne exactement toutes leurs valeurs communes : nombres de fonctions, loi de r, Λ en fraction exacte, déplacements, taux de rejet, Λ_RO. Les écarts apparents viennent de conventions de mesure différentes, que le programme reproduit toutes.

**Le test préalable de la conjecture H est-il favorable ?** Il n'est ni favorable ni défavorable. Mesurée sur la sphère de rayon 3 (et non sur tout le cube, comme le faisait C), la loi des fonctions de complexité k reste plus déséquilibrée que l'uniforme, mais l'écart diminue quand k croît à n = 5. L'écart entre ρ et ν⁼ ne grandit pas de façon suivie.

**Qu'est-ce qui est extrapolé ?** Rien n'est calculé au-delà de n = 5. Le théorème 18 de la démonstration est vide pour n ≤ 18, donc ces tailles ne décident pas H.

## Ce que le carnet savait déjà

Voir la section du même nom dans `05_PROOFS/DRAFTS/CYC-0086.md` (trois requêtes par le sens ; aucune table antérieure de r(F) ni de densité sur S₃ dans le carnet). Les tables comparées sont celles des explorateurs du cycle : `03_EXPLORATION/CYC-0086-A.md`, `-B.md` (et `07_EXPERIMENTS/CYC-0086/explorateur-b/sorties/tableaux.md`), `-C.md`.

## Commande et durée

```
cd /local/Desktop/PNP
python3 -B laboratoire/07_EXPERIMENTS/CYC-0086/experience.py          # mode complet
python3 -B laboratoire/07_EXPERIMENTS/CYC-0086/experience.py n5k6     # complément n = 5, k = 6
python3 -B laboratoire/07_EXPERIMENTS/CYC-0086/experience.py rapide   # contrôle court
```

| Mode | Durée mesurée (temps réel) | Mémoire maximale |
|---|---|---|
| complet | 90,9 s (deuxième exécution ; la première : 94,3 s) | non mesurée |
| n5k6 | 67,3 s | 680 Mo (`/usr/bin/time -l`) |

Python 3, bibliothèque standard seule, probabilités en fractions exactes. Sorties : `07_EXPERIMENTS/CYC-0086/sorties/` (`tables.md`, `resultats.json`, `journal.txt`, et les suffixes `_n5k6`, `_rapide`).

## Méthode (indépendante des explorateurs)

- **Énumération.** Les fonctions de complexité au plus k−1 sont énumérées par orbites d'ensembles d'états sous le groupe des permutations et des translations des entrées. Pour chaque orbite de fonctions de coût k, le programme collecte **tous** les ensembles de portes de son représentant et les dédoublonne comme ensembles de triplets (fonction, paire de fils, type). Il énumère ensuite explicitement les câblages sans cycle. Les circuits sont des classes normalisées : portes internes normales, un circuit par orbite de polarités (théorème 2).
- **Contrôle de l'énumération.** Une force brute sur les programmes non normalisés (16 types, constantes et fils quelconques pour k ≤ 2 ; 10 types pour k = 3) recompte r(F) et vérifie r = 2^(k−1)·s.
- **Tranche.** Décomposition canonique propre (`s_lecture_unique`) : composantes du graphe d'interaction, atomes de la factorisation la plus fine (lemmes 4 à 6 de la démonstration).
- **Brassage.** Pour chaque triplet (Γ, v, θ), le circuit recâblé est réévalué directement. L'identité de la proposition 10 est assertée, le rejet se lit dans la table des coûts, et les rangs de (π(∂ᵥF·Z), π(∂ᵥF·Y), π(∂ᵥF)) sont moyennés sur les 2ⁿ translatées.
- **Λ_RO(N).** Séries génératrices exactes jusqu'à N = 40, dans les deux bases.
- **Test de H.** P(|dens_{S₃(e)}(F) − ½| ≥ ε), e uniforme, sous ν⁼ₖ et ρₖ, pour ε ∈ {1/10, 1/5, 1/4, 3/10, 2/5, 1/2}, comparée à la binomiale de paramètre t = binom(n, 3). La densité globale sur le cube est calculée à part, pour comparer avec C.

## Ce qui est calculé et ce qui est extrapolé

- **Calculé exactement :**
  - n = 3 (k = 1 à 4), n = 4 (k = 1 à 7), n = 5 (k = 1 à 6) ;
  - force brute à k ≤ 3 (n = 3, 4) ;
  - Λ_RO(N) pour N ≤ 40, dans les bases B₂ et ET.
- **Rien n'est extrapolé** dans ce compte rendu. Les tendances en k (Λ, rejet, dim D, densité) sont décrites sur les niveaux calculés seulement. À n ≤ 5, Λ décroît près de la saturation (Λ = 0,2407 à (4, 7)) : un effet de bord, et non une tendance.

## Résultats

### 1. Loi de r sous ν⁼ₖ

| n | k | \|E⁼ₖ\| | r min | r max | r moyen | CV | Λ exact | Λ | Var ln r |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 2 | 114 | 2 | 6 | 2,63 | 0,554 | 96/475 | 0,2021 | 0,160 |
| 3 | 3 | 80 | 12 | 24 | 18,00 | 0,228 | 1/10 | 0,1000 | 0,049 |
| 3 | 4 | 24 | 336 | 408 | 360,00 | 0,094 | 2/45 | 0,0444 | 0,008 |
| 4 | 3 | 2 474 | 4 | 60 | 8,39 | 0,967 | 70616/214001 | 0,3300 | 0,436 |
| 4 | 4 | 10 624 | 8 | 408 | 31,27 | 1,281 | 21867/57436 | 0,3807 | 0,748 |
| 4 | 5 | 24 184 | 16 | 1 728 | 237,32 | 1,243 | 2953548/7530293 | 0,3922 | 1,396 |
| 4 | 6 | 25 008 | 64 | 48 384 | 2 881,60 | 1,210 | 7485884/18332427 | 0,4083 | 1,498 |
| 4 | 7 | 2 720 | 24 320 | 473 664 | 57 981,74 | 1,039 | 15002/62339 | 0,2407 | 0,258 |
| 5 | 3 | 11 570 | 4 | 60 | 7,73 | 1,022 | 4312/13261 | 0,3252 | 0,388 |
| 5 | 4 | 109 826 | 8 | 840 | 23,90 | 1,441 | 217616192/600473655 | 0,3624 | 0,640 |
| 5 | 5 | 995 240 | 16 | 1 728 | 80,64 | 1,736 | 479877652/1040050681 | 0,4614 | 1,024 |
| 5 | 6 | 8 430 800 | 32 | 48 384 | 328,10 | 2,308 | 5410404218/10844854195 | 0,4989 | 1,415 |

Les lignes k = 2 sont identiques pour n = 3, 4, 5 (théorème 8, point 1). À k = 1 (force brute), la fonction ¬xᵢ, qui a des circuits dégénérés, donne r max = n + 10 :

| n | \|E⁼₁\| | r | Λ |
|---|---|---|---|
| 3 | 33 | de 1 à 13 | 0,4743 |
| 4 | 64 | de 1 à 14 | 0,4203 |
| 5 | 105 | de 1 à 15 | 0,3810 |

**Divisibilité par 2^(k−1).** La force brute donne 194 fonctions en accord à n = 3 et 2 930 à n = 4 (k = 2, 3), sans aucun désaccord.

### 2. Tranche de lecture unique

| n | k | fonctions de la tranche | part sous ν⁼ₖ | formule exacte | Σ r = binom(n,k+1)·10^k·(2k−1)!! |
|---|---|---|---|---|---|
| 3 | 2 | 114 | 1 | oui | 300 |
| 4 | 2 | 456 | 1 | oui | 1 200 |
| 4 | 3 | 2 154 | 0,8707 | oui | 15 000 |
| 5 | 2 | 1 140 | 1 | oui | 3 000 |
| 5 | 3 | 10 770 | 0,9309 | oui | 75 000 |
| 5 | 4 | 56 946 | 0,5185 | oui | 1 050 000 |

**Λ_RO(N), base B₂ :**

| N | 3 | 4 | 5 | 6 | 10 | 16 | 20 | 28 | 40 |
|---|---|---|---|---|---|---|---|---|---|
| Λ_RO | 96/475 | 0,3082 | 0,3519 | 0,3654 | 0,5471 | 0,7024 | 0,7646 | 0,8494 | 0,9193 |

Var ln s vaut 5,8545 à N = 40, avec des accroissements stabilisés à 0,1536. L'écart ln s̄ − E ln s vaut 4,8284 à N = 40, avec des accroissements de 0,1279 environ.

**Λ_RO(N), base ET :**

| N | 3 | 4 | 10 | 16 | 24 | 28 | 40 |
|---|---|---|---|---|---|---|---|
| Λ_RO | 1/4 | 17/52 | 0,6487 | 0,7921 | 0,8921 | 0,9206 | 0,9673 |

Les accroissements de Var ln s se stabilisent à 0,2276.

### 3. Brassage et rejet (tirage de référence)

| n | k | P(δ≠0) | P(δ≠0 \| sortie) | P(δ≠0 \| interne) | E dim D | dim D max / p+t | P(dim D = p+t) | rejet (réf.) | rejet (chaîne stationnaire) |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 3 | 0,6445 | 0,5750 | 0,7567 | 3,275 | 6 / 10 | 0 | 0,0629 | 0,1382 |
| 4 | 4 | 0,7526 | 0,7317 | 0,7996 | 4,373 | 7 / 10 | 0 | 0,2861 | 0,3527 |
| 4 | 5 | 0,8184 | 0,7967 | 0,8474 | 5,231 | 9 / 10 | 0 | 0,4588 | 0,4834 |
| 4 | 6 | 0,8409 | 0,8307 | 0,8601 | 5,772 | 10 / 10 | 0,0061 | 0,5923 | 0,6133 |
| 4 | 7 | 0,8054 | 0,8532 | 0,8131 | 5,646 | 10 / 10 | 0,0044 | 0,7544 | 0,7607 |
| 5 | 3 | 0,6536 | 0,5777 | 0,7655 | 3,349 | 6 / 20 | 0 | 0,0336 | 0,0803 |
| 5 | 4 | 0,7648 | 0,6693 | 0,8277 | 4,683 | 8 / 20 | 0 | 0,1371 | 0,2033 |
| 5 | 5 | 0,8297 | 0,7463 | 0,8683 | 6,093 | 11 / 20 | 0 | 0,2209 | 0,3206 |
| 5 | 6 | 0,8724 | 0,8105 | 0,8964 | 7,344 | 13 / 20 | 0 | 0,3129 | 0,3980 |

L'identité de la proposition 10 est assertée sur chaque triplet : zéro échec. À n = 5, dim D n'atteint jamais p + t = 20 (maximum 13), comme le veut la proposition 12 pour k ≤ 3 et au-delà dans les faits. P(π(Y) = π(Z) = 0 | sortie « ET ») vaut 0,2727 à k = 2, puis tend vers 0.

### 4. Test préalable de la conjecture H (densité sur S₃(e), e uniforme)

À n = 5, t = 10. Seuil ε = 1/4 :

| k | ν⁼ₖ | ρₖ | ρ − ν | uniforme | E\|dens − ½\| sous ν⁼ₖ | E\|dens − ½\| sous ρₖ |
|---|---|---|---|---|---|---|
| 2 | 0,3509 | 0,4800 | +0,129 | 0,1094 | 0,170 | 0,212 |
| 3 | 0,2861 | 0,3745 | +0,088 | 0,1094 | 0,179 | 0,207 |
| 4 | 0,2334 | 0,2903 | +0,057 | 0,1094 | 0,165 | 0,185 |
| 5 | 0,2011 | 0,2423 | +0,041 | 0,1094 | 0,152 | 0,165 |
| 6 | 0,1632 | 0,2234 | +0,060 | 0,1094 | 0,141 | 0,161 |

L'uniforme donne E|dens − ½| = 0,1230. Au seuil ε = 1/10, ν⁼ₖ vaut 0,737, 0,870, 0,818, 0,800 puis 0,787, contre 0,754 pour l'uniforme. ρ − ν y est négatif une seule fois (k = 3 : −0,002).

À n = 4, t = 4 : E|dens − ½| sous ν⁼ₖ vaut de 0,176 à 0,224 selon k, contre 0,1875 pour l'uniforme. Le test y est peu informatif.

**Lecture.**
1. ν⁼ₖ reste plus déséquilibrée que l'uniforme à tous les niveaux calculés, mais l'écart diminue quand k croît, de k = 3 à k = 6.
2. L'écart ρ − ν décroît de k = 2 à 5, puis remonte à k = 6. Il ne grandit pas de façon suivie, et le point de rupture 1 de C ne se réalise pas.
3. À n fixé, la dérive vers l'équilibre est attendue quand k approche la saturation. Ces tailles ne décident pas H, d'autant que le théorème 18 est vide pour n ≤ 18 (à ε = 0,1).

## Comparaison avec les tables des explorateurs

**Accords exacts :**
- **B** : toutes les lignes communes (n = 4, k = 2 à 7 ; n = 5, k = 2 à 6) pour |E⁼ₖ|, r min et max, moyenne, CV, Λ en fraction exacte, Var ln r, P(δ ≠ 0) et ses variantes, E dim D, dim max et rejet de référence.
- **A** : n = 3 (k = 2 à 4), (4, 3), (4, 4) et (5, 3) pour la loi de r. La loi de dim D en nombre de classes à (4, 4) est identique : {0 : 31 872 ; 3 : 121 344 ; 4 : 16 128 ; 5 : 94 848 ; 6 : 45 696 ; 7 : 22 272}.
- **C** : P(δ ≠ 0 | sortie) moyenné par fonction (0,416 ; 0,584 ; 0,746 ; 0,810 à n = 4 ; 0,583 ; 0,682 à n = 5).
- **Λ_RO** : accord avec A, B et C à la précision publiée, dans les deux bases. La valeur de C en base ET à N = 28 (0,921, à trois décimales) correspond à 0,9206. Le premier passage du programme l'avait marquée comme désaccord, par une comparaison à quatre décimales. La comparaison se fait désormais à la précision publiée, et la seconde exécution n'affiche plus aucun désaccord.

**Différences de convention (ce ne sont pas des désaccords) :**
1. **A** compte δ = 0 quand Γ n'a pas de porte « ET », et conditionne sur v dans le tirage de référence. Le programme reproduit ses valeurs à (4, 2) : 0,401 (colonne P₀), 0,327 et 0,490.
2. **C** fait d'abord une moyenne par fonction pour la sortie. Le programme la reproduit dans une colonne à part.
3. **A** donne des acceptations moyennées par triplet sous ρ : 0,865, 0,617 et 0,338, soit des rejets de 0,135, 0,383 et 0,662. Le rejet stationnaire de la chaîne (Γ uniforme dans 𝓜ⱼ, v uniforme parmi ses portes « ET ») en diffère : 0,138 à (4, 3) et 0,353 à (4, 4).

**Correction pour C.** Le « test préalable » de C (seuil 1/4 : 0,320 contre 0,375 à (4, 3) ; 0,335 contre 0,424 à (5, 3) ; 0,351 et 0,137) mesurait la densité de F sur **tout le cube** (`density_small.py`), et non sur S₃. Le programme retrouve exactement ces nombres avec la densité globale, ce qui confirme le diagnostic. Les valeurs sur S₃ sont celles du § 4.

**Désaccord numérique : aucun.**

## Limites

- Rien n'est calculé au-delà de n = 5, et rien ne s'approche du niveau m ni du régime où le théorème 18 mord (n ≥ 19).
- La mémoire du mode n5k6 (680 Mo) rend n = 5, k = 7 et n = 6 hors de portée de ce programme en Python sans changer de méthode.
- Le test de H porte sur ν⁼ₖ à n fixé. Le test qui jugerait H est celui que propose C : n = 16 à 20, k de 50 à 2 000, sur une approximation de ν⁼ₖ repondérée par 1/r̂. Il n'est pas fait ici.
