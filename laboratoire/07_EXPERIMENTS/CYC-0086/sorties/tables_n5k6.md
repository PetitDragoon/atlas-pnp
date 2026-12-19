# CYC-0086 · tables du rédacteur (calcul exact)

## Loi de r sous ν⁼ₖ (base B₂)

| n | k | \|E⁼ₖ\| | orbites | r min | r max | r moyen | CV | Λ (exact) | Λ | Var ln r | accord B | accord A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 6 | 8430800 | 1988 | 32 | 48384 | 328.10 | 2.308 | 5410404218/10844854195 | 0.4989 | 1.415 | oui | — |

k = 1 (force brute, 16 types et constantes) :


## Tranche de lecture unique (k ≤ n − 1, k + 1 variables essentielles)

| n | k | fonctions de la tranche | part sous ν⁼ₖ | formule r = 2^(k−1)∏(2b−3)!! exacte | Σ r | binom(n,k+1)·10^k·(2k−1)!! |
|---|---|---|---|---|---|---|

## Brassage sous le tirage de référence (F ~ ν⁼ₖ, Γ uniforme dans R(F), v uniforme parmi les portes ET, θ ≠ 0)

Colonnes : P = P(δ ≠ 0) sachant que Γ a une porte ET ; P₀ = même chose en comptant δ = 0 quand Γ n’a pas de porte ET ; Ps = P(δ ≠ 0 | v = sortie) parmi les Γ de sortie ET ; Pi = moyenne sur les portes ET internes ; Ps|réf et Pi|réf = probabilités conditionnelles dans le tirage de référence lui-même.

| n | k | P | P₀ | Ps | Pi | Ps\|réf | Pi\|réf | P(πY=πZ=0 \| sortie ET) | P(sortie ET) | E dim D | P(dim D = p+t) | dim D max | p+t | rejet (réf.) | rejet (chaîne, ρ) | accord B | accord C |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 6 | 0.8724 | 0.8724 | 0.8105 | 0.8964 | 0.8048 | 0.8832 | 0.0001 | 0.5739 | 7.344 | 0.0000 | 13 | 20 | 0.3129 | 0.3980 | oui | — |

Sous ρₖ (Γ uniforme parmi tous les circuits minimaux de niveau k) :

| n | k | P | Ps | Pi | rejet par triplet | acceptation (A) | Ps par fonction (sous ν⁼) | Ps de C |
|---|---|---|---|---|---|---|---|---|
| 5 | 6 | 0.8510 | 0.7725 | 0.8797 | 0.4231 | — | 0.8181 | — |

Loi de dim D(Γ) (tirage de référence, translatées comprises) :

- n = 5, k = 6 (p + t = 20) : 0 : 0.0027 ; 2 : 0.0001 ; 3 : 0.0489 ; 4 : 0.0045 ; 5 : 0.1333 ; 6 : 0.1409 ; 7 : 0.1621 ; 8 : 0.2341 ; 9 : 0.1309 ; 10 : 0.0967 ; 11 : 0.0366 ; 12 : 0.0075 ; 13 : 0.0017

## Test préalable de la conjecture H : densité sur S₃(e), e uniforme

P(|dens_{S₃(e)}(F) − ½| ≥ ε) sous ν⁼ₖ et sous ρₖ, écart ρ − ν, et la même probabilité pour une fonction uniforme (binomiale de paramètre t = binom(n,3)). À n = 3, S₃ a un seul point : le test est trivial.

| n | k | ε | ν⁼ₖ | ρₖ | ρ − ν | uniforme |
|---|---|---|---|---|---|---|
| 5 | 6 | 1/10 | 0.7873 | 0.8148 | +0.0274 | 0.7539 |
| 5 | 6 | 1/5 | 0.4128 | 0.4745 | +0.0617 | 0.3438 |
| 5 | 6 | 1/4 | 0.1632 | 0.2234 | +0.0602 | 0.1094 |
| 5 | 6 | 3/10 | 0.1632 | 0.2234 | +0.0602 | 0.1094 |
| 5 | 6 | 2/5 | 0.0425 | 0.0786 | +0.0360 | 0.0215 |
| 5 | 6 | 1/2 | 0.0056 | 0.0159 | +0.0103 | 0.0020 |

Écart moyen E|dens − ½| :

| n | k | ν⁼ₖ | ρₖ | uniforme |
|---|---|---|---|---|
| 5 | 6 | 0.1412 | 0.1607 | 0.1230 |

Densité globale sur tout le cube (ce que mesurait `density_small.py` de C, seuil 1/4) :

| n | k | ν⁼ₖ | ρₖ | uniforme | C (ν, ρ) |
|---|---|---|---|---|---|
| 5 | 6 | 0.1050 | 0.1979 | 0.0070 | — |

## Λ_RO(N) par séries génératrices (fonctions de lecture unique à N variables)


## Contrôles


Durée mesurée : 66.9 s.

