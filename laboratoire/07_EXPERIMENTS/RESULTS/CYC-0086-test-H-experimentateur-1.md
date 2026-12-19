<!-- CYC-0086 · test H · expérimentateur 1 · 2026-12-06 · modèle claude-opus-5-5 · code écrit dans le dossier de l'expérimentateur, sans reprendre celui des explorateurs (lus, non modifiés) · dossier de l'expérimentateur 2 non lu · aucune opération git, aucun réseau -->

# CYC-0086 · Test de la conjecture H aux tailles n = 5 à 10 · expérimentateur 1

## Questions et réponses

**Aux tailles n = 7 à 10, une fonction typique de petite complexité est-elle déséquilibrée sur la sphère de rayon 3 ?** Les trois proxys répondent oui partout : p_0,1 reste entre 0,67 et 0,85, alors que l'uniforme donne 0,31 à n = 7 et 0,035 à n = 10. Mais aucun proxy ne passe la calibration. Tous surestiment le déséquilibre de la loi exacte à n = 5 et 6, et l'écart grandit avec k. Ce signal en faveur de H est donc fragile.

**Que disent les règles figées ?** Le verdict est **indécis**. Aucun proxy n'est retenu. L'écart maximal sur p_0,1 vaut 0,142 pour P0, 0,162 pour P1 et 0,1006 ± 0,004 pour P2, pour un seuil de 0,10. Sous aucun proxy p_0,1 ne passe sous ½ : k*(n) n'est jamais atteint, et κ(n) n'est que minoré.

**Que dit la loi exacte ?** À n = 6, elle est calculée jusqu'à k = 6, soit 115 960 560 fonctions de complexité 6. Sous ν⁼ₖ, p_0,1 descend de 0,777 (k = 3) à 0,680 (k = 6), au-dessus de l'uniforme (0,503). Les contrôles à n = 4 et 5 retrouvent le § 4 du cycle à toutes les décimales publiées.

## Ce que le carnet savait déjà

En tant qu'expérimentateur, je n'ai pas interrogé le second cerveau. J'ai lu les pièces désignées par la direction :
- le protocole figé ;
- `01_PROBLEM/cycle-0086/spec.md` ;
- `05_PROOFS/DRAFTS/CYC-0086-v2.md` (théorème 18, ou théorème D de C, corollaires 20, 20′ et 20″, lemme 22, conjecture H et son test préalable) ;
- `07_EXPERIMENTS/RESULTS/CYC-0086-experience.md` (§ 4) et les tables `07_EXPERIMENTS/CYC-0086/sorties/tables*.md`.

Les programmes des explorateurs (`explorateur-c/bias_proxy.py` notamment) ont été lus, mais pas repris. Avant ce test, le carnet n'avait aucune valeur exacte à n = 6, ni aucun proxy calibré.

## 1. Empreinte du protocole et écarts

**Empreinte vérifiée** avant tout calcul : `shasum -a 256 protocole.md` donne `e5b1374e90c14487039e63ebe7a7b4935131cbfaab9755c5edd2a7a566318bbc`, l'empreinte annoncée. Le fichier est en lecture seule (0444).

**Écarts déclarés :**

1. **ŝ(n) n'est pas observable sous P1.** La taille réduite moyenne de P1 croît linéairement avec la taille initiale k, sans plateau, jusqu'à k = 6·2ⁿ/n à tous les n (§ 6, tableau D). Je la remplace par **ŝ(n) = 2ⁿ/n**, l'ordre de grandeur de la saturation que donne le protocole. Seuls les rapports κ(10)/κ(7) entrent dans les règles, si bien qu'une constante devant 2ⁿ/n est sans effet.
2. **La borne de la grille a été fixée après un essai pilote.** Ce pilote (400 tirages par k, jusqu'à k = 1 000 à n = 10) a montré l'absence de plateau. J'ai alors fixé la grille à k = 2, 3, …, K(n) = ⌈6·2ⁿ/n⌉, au pas 1, avec 20 000 tirages par k : K = 39, 64, 110, 192, 342 et 615 pour n = 5 à 10.
3. **Deux lectures de k*.** La lecture littérale (« plus petit k où p ≤ ½ ») est dégénérée pour p_z : aux petits k, la fonction ne dépend que de quelques variables et p_z est déjà sous ½ (à k = 2 sous P0, n = 7, p_z vaut 0,41). Je donne donc aussi un **k* de transition** : le premier niveau à partir duquel p ≤ ½ à tous les niveaux examinés au-delà, après un niveau où p > ½. Pour p_0,1, les deux lectures coïncident : le seuil n'est jamais atteint.
4. **Niveaux de P2.** Un niveau de P2 n'est pris en compte que si sa taille effective (Σw)²/Σw² est au moins 500. P0 et P1 demandent au moins 2 000 tirages par niveau. La variance des poids croît avec k′, si bien que P2 ne dépasse pas k′ = 39 à 41 à n = 7 à 10, c'est-à-dire 2,1·ŝ à n = 7 et 0,40·ŝ à n = 10. Chaque proportion a son intervalle de confiance.
5. **Moyenne sur les centres.** Les observables sont moyennées sur les 2ⁿ centres e, avec D_e = |dens_{S₃(e)}(F) − ½|, au lieu du seul centre 0. Les trois lois sont invariantes par translation des entrées :
   - la translation par e revient à nier certaines entrées des portes, ce qui permute les huit types « ET » entre eux et les deux types XOR entre eux ;
   - les critères de réduction ne dépendent que des fonctions à négation près ;
   - r̂ ne lit que des paramètres internes.

   L'espérance est donc la même et la variance est plus faible. Pour la loi exacte, la statistique est prise en 0 sur toutes les fonctions de E⁼ₖ, qui forme un ensemble invariant.
6. **Rétention.** La règle est appliquée à l'estimation ponctuelle. P2 la manque de 0,0006 à (n, k) = (6, 6), avec un IC de ± 0,0036 : il est déclaré **non retenu, à la limite** (§ 4).
7. **Gros fichiers binaires hors du projet.** Les tables exactes par niveau (jusqu'à 101 Mo) et les enregistrements par tirage de n = 5 et 6 (36 et 60 Mo) ont été écrits hors du projet, dans le dossier temporaire de la session. Ils se régénèrent à l'identique par `lancer.sh` (§ 8). Le projet garde les sorties textuelles : tables exactes, cellules des proxys et diagnostics.
8. **k = 1.** L'énumération exacte ne compte pas ¬xᵢ, dont les circuits sont dégénérés. |E⁼₁| est donc sous-estimé de n. Les niveaux k ≥ 2 n'en dépendent pas : la remarque de la spécification garantit que tout circuit minimal n'y emploie que les dix types, sur deux fils distincts et non constants.

## 2. Contrôle à n = 4 et 5

Programme `exact.c` : énumération exacte, en C sur 12 fils, des classes de circuits minimaux.
- **Normalisation.** Les portes internes sont normalisées (c = 0), d'où le facteur 2^(k−1). La sortie est normalisée par la clé min(F, ¬F). La paire de fils est non ordonnée.
- **Ordre canonique.** Un ordre topologique canonique (glouton sur la clé des portes) compte chaque classe une seule fois.
- **Élagages,** valides pour un circuit minimal : porte non constante, ni ±littéral, ni ± une porte antérieure ; toutes les portes servent.
- **Critère.** Un circuit de taille k est minimal si et seulement si F ∉ E_{k−1}, et r(F) = 2^(k−1)·(nombre de circuits normalisés de clé min(F, ¬F)).

Résultat : **accord à toutes les lignes, sans exception.**

| n | k | \|E⁼ₖ\| | Λ | ν p_0,25 | ρ p_0,25 | ν E[D] | ρ E[D] | ν p_0,1 |
|---|---|---|---|---|---|---|---|---|
| 4 | 2 à 7 | 456 ; 2 474 ; 10 624 ; 24 184 ; 25 008 ; 2 720 | 0,2021 … 0,2407 | 0,6842 … 0,6515 | 0,7600 … 0,6573 | 0,2149 … 0,2007 | 0,2500 … 0,2177 | (= p_0,25 à t = 4) |
| 5 | 2 | 1 140 | 0,2021 | 0,3509 | 0,4800 | 0,1702 | 0,2120 | 0,7368 |
| 5 | 3 | 11 570 | 0,3252 | 0,2861 | 0,3745 | 0,1790 | 0,2071 | 0,8704 |
| 5 | 4 | 109 826 | 0,3624 | 0,2334 | 0,2903 | 0,1648 | 0,1852 | 0,8181 |
| 5 | 5 | 995 240 | 0,4614 | 0,2011 | 0,2423 | 0,1522 | 0,1648 | 0,8003 |
| 5 | 6 | 8 430 800 | 0,4989 | 0,1632 | 0,2234 | 0,1412 | 0,1607 | 0,7873 |

Toutes ces valeurs égalent celles du § 4 et des tables du rédacteur, à 5·10⁻⁵ près, c'est-à-dire à l'arrondi de la quatrième décimale publiée. Les |E⁼ₖ| sont égaux. Il en va de même pour r min, r max, r moyen, CV et Var ln r. Le détail ligne à ligne figure dans `sorties/tables.md`, § A.

## 3. Loi exacte à n = 6 (et n = 5, k = 7)

**Calculé exactement.**
- n = 6 : tous les niveaux k ≤ 6. Le niveau 6 est réparti en 16 passes (filtre par empreinte) pour tenir en mémoire.
- n = 5, k = 7 : en 2 passes, 7 min 23 s. |E⁼₇| = 63 401 728 ; r moyen 1 571,1 ; Λ = 0,5491 ; Var ln r = 2,084. Sous ν⁼₇ : p_0,1 = 0,7734, p_0,25 = 0,1384, p_z = 0,0036, E[D] = 0,1331. Sous ρ₇ : 0,8043 ; 0,2008 ; 0,0108 ; 0,1530. Part « ET » sous ν : 0,524 ; D des entrées : 0,179. À n = 5, p_0,1 vaut donc 0,870, 0,818, 0,800, 0,787 puis 0,773 de k = 3 à 7 (uniforme : 0,754).

À n = 6, t = 20. Uniforme : p_0,1 = 0,5034, p_0,25 = 0,0414, p_z = 0,0026, E[D] = 0,0881.

| k | \|E⁼ₖ\| | r moyen | Λ = TV(ν⁼, ρ) | Var ln r | ν p_0,1 | ν p_0,25 | ν p_z | ν E[D] | ρ p_0,1 | ρ p_0,25 | ρ p_z | ρ E[D] |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 2 280 | 2,63 | 0,2021 | 0,161 | 0,7719 | 0,2456 | 0,1404 | 0,1684 | 0,8000 | 0,4000 | 0,3200 | 0,2080 |
| 3 | 33 910 | 7,48 | 0,3213 | 0,368 | 0,7771 | 0,3613 | 0,1003 | 0,1731 | 0,7598 | 0,4553 | 0,2288 | 0,2039 |
| 4 | 500 076 | 21,87 | 0,3583 | 0,590 | 0,7310 | 0,2662 | 0,0828 | 0,1590 | 0,7294 | 0,3631 | 0,1849 | 0,1853 |
| 5 | 7 543 890 | 64,95 | 0,4364 | 0,858 | 0,7058 | 0,2446 | 0,0710 | 0,1500 | 0,7245 | 0,3136 | 0,1383 | 0,1710 |
| 6 | 115 960 560 | 211,61 | 0,4924 | 1,180 | 0,6796 | 0,2130 | 0,0544 | 0,1404 | 0,7031 | 0,2770 | 0,1016 | 0,1575 |

**Mécanisme sous ν⁼ₖ** (n = 6, k = 2 à 6) :
- la part des circuits minimaux à sortie « ET », moyennée par fonction, décroît : 0,772 ; 0,756 ; 0,713 ; 0,670 ; 0,630 ;
- l'écart moyen D de leurs deux entrées croît : 0,105 ; 0,107 ; 0,124 ; 0,134 ; 0,145 (uniforme : 0,088).

**Lecture (calculé).** À n = 6 fixé, ν⁼ₖ reste plus déséquilibrée que l'uniforme à tous les niveaux. Mais p_0,1, p_z et E[D] décroissent avec k à partir de k = 3. Λ croît, comme à n = 4 et 5. Cette dérive vers l'équilibre à n fixé est attendue d'après le protocole, et ne compte ni pour ni contre H.

**Limite.** k = 7 à n = 6 demanderait environ 1,4·10⁹ fonctions `[Inférence]`, au rapport |E⁼₆|/|E⁼₅| ≈ 15. Il faudrait environ 120 passes de 6 minutes : c'est hors budget.

## 4. Calibration des proxys

**Les trois proxys** (`proxy.c`) :
- **P0.** Circuit de taille k ; la porte i lit une paire non ordonnée de fils distincts parmi les n + i fils antérieurs, de type uniforme parmi les dix types non dégénérés. La loi des paires est l'uniforme **conditionnée exactement** par « toutes les portes servent », par une programmation dynamique arrière sur le nombre de portes non lues.
- **P1.** P0 réduit à un minimum local, puis classé par sa taille réduite k′. La réduction comporte trois étapes :
  - fusion : constante, ±littéral, ± fil antérieur conservé ;
  - suppression des portes qui n'atteignent pas la sortie ;
  - simplification à deux portes : une porte h qui lit une porte de sortance 1 est recâblée sur deux fils pris parmi ses entrées et celles de ses lectures de sortance 1, dès que h se calcule ainsi et qu'une porte devient inutile. On itère jusqu'à stabilité.

  Les tailles initiales k = 2 à K(n) sont mélangées à effectifs égaux.
- **P2 (estimateur choisi).** P1 repondéré par **1/r̂, avec r̂ = ∏_blocs (2d − 3)!!**. Les blocs sont les blocs associatifs maximaux du circuit réduit : composantes de portes reliées par des arêtes de sortance 1, toutes XOR, ou toutes « ET » composables, c'est-à-dire telles que c_enfant ⊕ a_parent = 0. Pour chaque bloc, d est son nombre de feuilles.

  *Justification.* (2d − 3)!! est le nombre exact de réassociations d'un bloc de d feuilles. C'est la formule exacte de r sur la tranche de lecture unique, r = 2^(k−1)∏(2b − 3)!! (théorème 7 du cycle), et le mécanisme M1 de la v2 (§ 8). Le facteur 2^(k−1) est constant à k′ fixé et se simplifie. Si P1 ≈ ρ, repondérer par 1/r vise ν.

  *Épreuve là où la loi exacte est connue* (`diagnostic_r.py`, n = 5 et 6). On retrouve C(F) et r(F) exacts de chaque tirage dans les tables exactes.
  - Sur les tirages minimaux (C(F) = k′), la corrélation entre log r̂ et log r vaut :
    - n = 6 : 0,91 ; 0,91 ; 0,86 (k′ = 3, 4, 5) ;
    - n = 5 : 0,89 ; 0,86 ; 0,46 ; 0,51 (k′ = 3 à 6).
  - r̂ sous-estime r : E[log r − log r̂] vaut de 0,14 à 2,4 et croît avec k′.
  - **Le défaut principal de P1 et P2 n'est pas la multiplicité, mais le classement par k′.** La part des tirages vraiment minimaux tombe vite :
    - n = 5 : 1,00 ; 0,76 ; 0,42 ; 0,18 ; 0,086 (k′ = 2 à 6) ;
    - n = 6 : 1,00 ; 0,82 ; 0,55 ; 0,29 (k′ = 2 à 5).

    Un estimateur « oracle », restreint aux tirages minimaux et repondéré par le r exact, ne s'écarte de ν⁼ₖ que de 0,000 à 0,02 à k ≥ 3 : 0,800 contre 0,787 à (5, 6), 0,723 contre 0,706 à (6, 5). Mais cet oracle n'existe pas pour n ≥ 7.

**Calibration sur p_0,1** (estimé ± IC à 95 % ; Δ = proxy − exact) :

| n | k | exact ν⁼ₖ | ρₖ | P0 | Δ P0 | P1 | Δ P1 | P2 | Δ P2 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | 2 | 0,7368 | 0,8000 | 0,879 ± 0,003 | +0,142 | 0,879 ± 0,002 | +0,142 | 0,803 ± 0,002 | +0,066 |
| 5 | 3 | 0,8704 | 0,8685 | 0,908 ± 0,003 | +0,038 | 0,903 ± 0,001 | +0,033 | 0,869 ± 0,002 | −0,001 |
| 5 | 4 | 0,8181 | 0,8348 | 0,912 ± 0,002 | +0,094 | 0,892 ± 0,001 | +0,073 | 0,845 ± 0,002 | +0,027 |
| 5 | 5 | 0,8003 | 0,8173 | 0,914 ± 0,002 | +0,113 | 0,889 ± 0,001 | +0,089 | 0,848 ± 0,002 | +0,047 |
| 5 | 6 | 0,7873 | 0,8148 | 0,914 ± 0,002 | +0,127 | 0,887 ± 0,001 | +0,100 | 0,854 ± 0,002 | +0,067 |
| 6 | 2 | 0,7719 | 0,8000 | 0,797 ± 0,004 | +0,025 | 0,880 ± 0,001 | +0,108 | 0,823 ± 0,001 | +0,051 |
| 6 | 3 | 0,7771 | 0,7598 | 0,803 ± 0,004 | +0,026 | 0,851 ± 0,002 | +0,074 | 0,772 ± 0,003 | −0,005 |
| 6 | 4 | 0,7310 | 0,7294 | 0,809 ± 0,004 | +0,078 | 0,844 ± 0,002 | +0,113 | 0,768 ± 0,003 | +0,037 |
| 6 | 5 | 0,7058 | 0,7245 | 0,818 ± 0,004 | +0,112 | 0,847 ± 0,002 | +0,142 | 0,782 ± 0,003 | +0,076 |
| 6 | 6 | 0,6796 | 0,7031 | 0,822 ± 0,004 | +0,142 | 0,842 ± 0,002 | +0,162 | 0,780 ± 0,004 | **+0,1006** |
| 5 | 7 | 0,7734 | 0,8043 | 0,915 ± 0,002 | +0,142 | 0,883 ± 0,002 | +0,109 | 0,854 ± 0,002 | +0,081 |

Sur les autres observables, exact contre P0, P1 et P2 :
- à (6, 6) : p_0,25 vaut 0,213 contre 0,530, 0,554 et 0,378 ; p_z vaut 0,054 contre 0,364, 0,370 et 0,178 ; E[D] vaut 0,140 contre 0,253, 0,254 et 0,192 ;
- à (5, 7) : p_0,25 vaut 0,138 contre 0,509, 0,446 et 0,334.

Sur ces trois quantités, les trois proxys sont bien plus loin que sur p_0,1, et dans le même sens. Tableau complet : `sorties/tables.md`, § C.

| proxy | écart maximal sur p_0,1 | niveaux au-delà de 0,10 | sens du biais | retenu ? |
|---|---|---|---|---|
| P0 | 0,142 | (5,2), (5,5), (5,6), (5,7), (6,5), (6,6) | vers le déséquilibre, 11 sur 11 | non |
| P1 | 0,162 | (5,2), (5,7), (6,2), (6,4), (6,5), (6,6) | vers le déséquilibre, 11 sur 11 | non |
| P2 | 0,1006 ± 0,0036 | (6,6) | vers le déséquilibre, 9 sur 11 (les deux autres : −0,001 et −0,005) | **non, à la limite** |

**Proxy retenu : aucun.** P2 est le meilleur et le seul proche du seuil. Son écart grandit avec k dès k = 3 :
- à n = 6 : −0,005 ; +0,037 ; +0,076 ; +0,101 ;
- à n = 5 : −0,001 ; +0,027 ; +0,047 ; +0,067 ; +0,081.

La loi exacte dérive vers l'équilibre ; P2 reste plat, entre 0,77 et 0,78 à n = 6 et à 0,85 à n = 5. `[Inférence]` À n = 6 et k ≥ 7, l'écart dépasserait 0,10 de plus en plus nettement.

## 5. Tables par n = 7 à 10 (estimées, IC à 95 %)

Tables complètes, niveau par niveau : `sorties/tables.md`, § E. Extrait du § I, avec ŝ = 2ⁿ/n. Pour P2, la colonne « tirages » donne la taille effective. « k′ moyen » est la taille réduite moyenne de P0 à la taille initiale k.

| n | loi | niveau | niveau/ŝ | tirages | k′ moyen | p_0,1 | p_0,25 | p_z | E[D] | part ET | D des entrées ET |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 7 | P0 | 9 | 0,49 | 20 000 | 4,7 | 0,807 ± 0,004 | 0,499 ± 0,006 | 0,499 ± 0,006 | 0,263 ± 0,002 | 0,80 ± 0,01 | 0,231 ± 0,002 |
| 7 | P0 | 37 | 2,02 | 20 000 | 13,3 | 0,841 ± 0,004 | 0,566 ± 0,006 | 0,566 ± 0,006 | 0,290 ± 0,002 | 0,80 ± 0,01 | 0,277 ± 0,002 |
| 7 | P0 | 110 | 6,02 | 20 000 | 30,3 | 0,849 ± 0,004 | 0,591 ± 0,006 | 0,591 ± 0,006 | 0,300 ± 0,002 | 0,80 ± 0,01 | 0,294 ± 0,002 |
| 7 | P1 | 9 | 0,49 | 53 853 | — | 0,824 ± 0,002 | 0,518 ± 0,004 | 0,518 ± 0,004 | 0,263 ± 0,001 | 0,79 | 0,219 ± 0,001 |
| 7 | P1 | 18 | 0,98 | 42 507 | — | 0,809 ± 0,003 | 0,482 ± 0,004 | 0,482 ± 0,004 | 0,250 ± 0,001 | 0,77 | 0,223 ± 0,001 |
| 7 | P1 | 66 | 3,61 | 2 271 | — | 0,790 ± 0,012 | 0,428 ± 0,018 | 0,428 ± 0,018 | 0,230 ± 0,006 | 0,74 ± 0,02 | 0,211 ± 0,004 |
| 7 | P2 | 9 | 0,49 | 16 388 | — | 0,754 ± 0,005 | 0,332 ± 0,006 | 0,332 ± 0,006 | 0,198 ± 0,002 | 0,76 ± 0,01 | 0,179 ± 0,001 |
| 7 | P2 | 18 | 0,98 | 5 775 | — | 0,760 ± 0,008 | 0,343 ± 0,010 | 0,343 ± 0,010 | 0,203 ± 0,003 | 0,76 ± 0,01 | 0,191 ± 0,003 |
| 7 | P2 | 39 | 2,13 | 589 | — | 0,756 ± 0,024 | 0,319 ± 0,030 | 0,319 ± 0,030 | 0,195 ± 0,009 | 0,77 ± 0,03 | 0,186 ± 0,007 |
| 8 | P0 | 32 | 1,00 | 20 000 | 13,8 | 0,817 ± 0,004 | 0,580 ± 0,006 | 0,640 ± 0,006 | 0,286 ± 0,002 | 0,80 ± 0,01 | 0,273 ± 0,002 |
| 8 | P0 | 192 | 6,00 | 20 000 | 56,8 | 0,827 ± 0,004 | 0,618 ± 0,006 | 0,667 ± 0,006 | 0,302 ± 0,002 | 0,80 ± 0,01 | 0,300 ± 0,002 |
| 8 | P1 | 32 | 1,00 | 42 850 | — | 0,793 ± 0,003 | 0,536 ± 0,004 | 0,598 ± 0,004 | 0,261 ± 0,001 | 0,78 | 0,239 ± 0,001 |
| 8 | P1 | 117 | 3,66 | 2 010 | — | 0,760 ± 0,014 | 0,480 ± 0,019 | 0,544 ± 0,019 | 0,238 ± 0,006 | 0,77 ± 0,02 | 0,223 ± 0,005 |
| 8 | P2 | 16 | 0,50 | 7 004 | — | 0,723 ± 0,007 | 0,385 ± 0,009 | 0,463 ± 0,009 | 0,205 ± 0,003 | 0,75 ± 0,01 | 0,194 ± 0,002 |
| 8 | P2 | 40 | 1,25 | 708 | — | 0,706 ± 0,022 | 0,369 ± 0,030 | 0,440 ± 0,030 | 0,198 ± 0,008 | 0,72 ± 0,04 | 0,207 ± 0,008 |
| 9 | P0 | 57 | 1,00 | 20 000 | 24,6 | 0,816 ± 0,004 | 0,598 ± 0,006 | 0,722 ± 0,005 | 0,294 ± 0,002 | 0,80 ± 0,01 | 0,284 ± 0,002 |
| 9 | P0 | 342 | 6,01 | 20 000 | 109,5 | 0,825 ± 0,004 | 0,622 ± 0,006 | 0,737 ± 0,005 | 0,306 ± 0,002 | 0,80 ± 0,01 | 0,302 ± 0,002 |
| 9 | P1 | 57 | 1,00 | 43 869 | — | 0,793 ± 0,003 | 0,550 ± 0,004 | 0,688 ± 0,004 | 0,270 ± 0,001 | 0,78 | 0,252 ± 0,001 |
| 9 | P1 | 209 | 3,67 | 2 021 | — | 0,755 ± 0,015 | 0,498 ± 0,019 | 0,640 ± 0,018 | 0,246 ± 0,006 | 0,77 ± 0,02 | 0,238 ± 0,005 |
| 9 | P2 | 28 | 0,49 | 1 926 | — | 0,721 ± 0,013 | 0,400 ± 0,016 | 0,579 ± 0,016 | 0,212 ± 0,005 | 0,77 ± 0,02 | 0,204 ± 0,004 |
| 9 | P2 | 40 | 0,70 | 532 | — | 0,730 ± 0,025 | 0,396 ± 0,036 | 0,585 ± 0,031 | 0,212 ± 0,012 | 0,80 ± 0,03 | 0,204 ± 0,007 |
| 10 | P0 | 102 | 1,00 | 20 000 | 44,5 | 0,827 ± 0,004 | 0,604 ± 0,006 | 0,763 ± 0,004 | 0,299 ± 0,002 | 0,80 ± 0,01 | 0,294 ± 0,002 |
| 10 | P0 | 615 | 6,01 | 20 000 | 208,9 | 0,832 ± 0,004 | 0,625 ± 0,006 | 0,770 ± 0,005 | 0,308 ± 0,002 | 0,80 ± 0,01 | 0,306 ± 0,002 |
| 10 | P1 | 102 | 1,00 | 44 102 | — | 0,808 ± 0,003 | 0,564 ± 0,004 | 0,736 ± 0,003 | 0,278 ± 0,001 | 0,79 | 0,263 ± 0,001 |
| 10 | P1 | 375 | 3,66 | 2 014 | — | 0,784 ± 0,014 | 0,516 ± 0,019 | 0,705 ± 0,016 | 0,256 ± 0,006 | 0,78 ± 0,02 | 0,245 ± 0,005 |
| 10 | P2 | 6 | 0,06 | 18 555 | — | 0,737 ± 0,003 | 0,392 ± 0,004 | 0,638 ± 0,004 | 0,208 ± 0,001 | 0,78 ± 0,01 | 0,198 ± 0,001 |
| 10 | P2 | 41 | 0,40 | 787 | — | 0,748 ± 0,020 | 0,413 ± 0,026 | 0,647 ± 0,025 | 0,218 ± 0,008 | 0,76 ± 0,03 | 0,213 ± 0,006 |

Les références uniformes sont :

| n | p_0,1 | E[D] |
|---|---|---|
| 7 | 0,3105 | 0,068 |
| 8 | 0,1409 | 0,053 |
| 9 | 0,0630 | 0,043 |
| 10 | 0,0353 | 0,036 |

**Plages sur tous les niveaux examinés :**

| n | P0 | P1 | P2 |
|---|---|---|---|
| 7 | 0,769 à 0,853 | 0,775 à 0,854 | 0,739 à 0,785 |
| 8 | 0,756 à 0,834 | 0,752 à 0,832 | 0,672 à 0,739 |
| 9 | 0,747 à 0,828 | 0,752 à 0,836 | 0,704 à 0,740 |
| 10 | 0,746 à 0,837 | 0,767 à 0,839 | 0,714 à 0,757 |

**Mécanisme sous les proxys.**
- Sous P0, la sortie est « ET » dans 80 % des cas, par construction (8 types sur 10). Ses entrées sont elles-mêmes déséquilibrées : D vaut de 0,14 à 0,31, et croît avec k.
- Sous P1 et P2, la part « ET » vaut de 0,72 à 0,90.
- Le déséquilibre ne décroît pas avec n. C'est l'effet du lemme 19 dans la loi des descriptions.

## 6. ŝ(n), k*(n), κ(n), k*_z(n), κ_z(n)

**Saturation.** La taille réduite moyenne de P1 ne cesse pas de croître :

| n | 2ⁿ/n | k′ moyen à k = 2ⁿ/n | à 6·2ⁿ/n | pente dk′/dk sur la seconde moitié de la grille | plateau ? |
|---|---|---|---|---|---|
| 5 | 6,4 | 2,8 | 8,0 | 0,141 ± 0,005 | non |
| 6 | 10,7 | 4,7 | 15,8 | 0,184 ± 0,004 | non |
| 7 | 18,3 | 7,7 | 30,3 | 0,223 ± 0,002 | non |
| 8 | 32,0 | 13,8 | 56,8 | 0,252 ± 0,002 | non |
| 9 | 56,9 | 24,6 | 109,1 | 0,280 ± 0,001 | non |
| 10 | 102,4 | 44,5 | 208,9 | 0,305 ± 0,001 | non |

Le pilote va jusqu'à k = 1 000 à n = 10 (k′ ≈ 320) sans plateau. `[Inférence]` Les circuits réduits de P1 deviennent de moins en moins minimaux quand k croît. Leur taille dépasse l'ordre 2ⁿ/n de la complexité maximale. Les réductions locales à deux portes ne saturent pas. D'où la substitution ŝ(n) = 2ⁿ/n (écart 1).

**Seuils de p_0,1.**

| n | proxy | niveaux examinés (jusqu'à … ŝ) | k* (p_0,1 ≤ ½) | κ(n) |
|---|---|---|---|---|
| 7 | P0 / P1 / P2 | 6,02 / 3,61 / 2,13 | non atteint | > 6,0 / > 3,6 / > 2,1 |
| 8 | P0 / P1 / P2 | 6,00 / 3,66 / 1,25 | non atteint | > 6,0 / > 3,7 / > 1,25 |
| 9 | P0 / P1 / P2 | 6,01 / 3,67 / 0,70 | non atteint | > 6,0 / > 3,7 / > 0,70 |
| 10 | P0 / P1 / P2 | 6,01 / 3,66 / 0,40 | non atteint | > 6,0 / > 3,7 / > 0,40 |

À n = 5 et 6 non plus, k* n'est atteint sous aucun proxy.

**k*_z et κ_z.** La lecture littérale donne k*_z = 2 partout où p_z < ½ à k = 2, ce qui est dégénéré (écart 3) :
- P0 à n = 5, 6, 7 ;
- P1 à n = 5 ;
- P2 à n = 5, 6, 7.

Transitions trouvées :
- P1 : k*_z = 3 à n = 6 (κ_z = 0,28) et 12 à n = 7 (κ_z = 0,66) ;
- P2 : k*_z = 3 à n = 8 (κ_z = 0,09), où p_z oscille entre 0,44 et 0,48 juste sous ½.

**Aucune transition à n = 9 et 10, sous aucun proxy** : p_z reste au-dessus de ½ à tous les niveaux. P0 et P1 donnent de 0,64 à 0,79, P2 de 0,56 à 0,71. Le seuil de p_z en D est 3/(2√t) : il décroît de 0,25 (n = 7) à 0,14 (n = 10), si bien que p_z monte avec n sous ces proxys.

**Ajustement log-log de k*(n).** Il est impossible : aucun k* n'est défini, sous aucun proxy.

## 7. Verdict selon les règles figées

**Proxy retenu : aucun** (§ 4). Selon le protocole, les nombres des proxys sont donc donnés « avec le sens de leur biais seulement ». Ce biais va vers le déséquilibre, à 31 niveaux sur 33. Il « rend robuste un signal contre H et fragile un signal pour H ».

- **Indication contre H** (κ décroît d'au moins 30 % de n = 7 à 10, et k* croît au plus en n³) : **non observée.** k* n'est jamais atteint, et aucun proxy ne montre de transition vers l'équilibre. Comme le biais va vers le déséquilibre, ce non-signal ne vaut pas preuve du contraire.
- **Indication pour H** (κ ne décroît pas, ou p_0,1 ne passe jamais sous ½ avant ŝ à n = 9 et 10) : le second membre est **réalisé sous P0 et P1**, jusqu'à 6·ŝ et 3,7·ŝ. Sous P2, il est **non évaluable** : P2 ne dépasse pas 0,70·ŝ à n = 9 ni 0,40·ŝ à n = 10. Mais aucun de ces proxys n'est retenu, et leur biais vers le déséquilibre rend ce signal fragile.

Deux raisons de ne pas lui donner de poids :
1. Les proxys ne suivent pas la dérive exacte. À n = 6, entre k = 3 et 6, la loi exacte perd 0,097 (de 0,777 à 0,680). Dans le même intervalle, P0 gagne 0,019 (de 0,803 à 0,822), P1 perd 0,009 (de 0,851 à 0,842) et P2 gagne 0,008 (de 0,772 à 0,780). L'écart grandit avec k, et de même à n = 5 jusqu'à k = 7.
2. `[Inférence]` Au-delà de la complexité maximale, Eₖ contient toutes les fonctions et ν devient l'uniforme. Or P0, à k = 6·2ⁿ/n, donne encore p_0,1 ≈ 0,83 à n = 10, contre 0,035 pour l'uniforme. La loi des descriptions ne converge pas vers ν, quelle que soit la taille.

**Verdict : indécis.**

**Ce qui manque :**
1. Un proxy calibré à 0,10 près à n = 5 et 6, à tous les niveaux. Il doit surtout suivre la baisse de p_0,1 avec k, ce qui demande un classement par la complexité vraie et non par k′. L'oracle du § 4 montre qu'avec C(F) et r(F) exacts, l'écart tombe sous 0,02 à k ≥ 3.
2. Une saturation observable : une réduction qui sature, comme la resynthèse exacte de fenêtres de 4 entrées, ou une autre définition de ŝ.
3. Des valeurs exactes plus loin : n = 6 à k ≥ 7, ou n = 7. Le programme actuel les met hors de portée, en mémoire comme en temps.
4. Pour P2, un estimateur de poids à variance bornée. La taille effective s'effondre au-delà de k′ ≈ 40 : elle vaut 57 à k′ = 50 à n = 10, sur près de 49 000 tirages.

**Critère secondaire de C** (rapporté, non décisif). Sous les proxys, non retenus :
- p_0,1 reste au-dessus de 0,7 partout sous P0 et P1, ce qui conforterait H au sens de C ;
- sous P2, il reste entre 0,67 et 0,79, donc ni au-dessus de 0,7 partout, ni sous 0,5.

Sous la loi exacte à n = 6, en revanche, p_0,1 passe sous 0,7 à k = 6 (0,680) et décroît avec k. À n fixé, cette baisse est attendue ; elle n'est pas un signal.

**Point de rupture 1 de C** (écart ρ − ν sur p_0,25, loi exacte) :

| n | k = 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|
| 4 | +0,076 | +0,019 | +0,013 | +0,042 | +0,040 | +0,006 |
| 5 | +0,129 | +0,088 | +0,057 | +0,041 | +0,060 | +0,062 |
| 6 | +0,154 | +0,094 | +0,097 | +0,069 | +0,064 | — |

L'écart **ne croît pas de façon suivie avec k** :
- à n = 4, il fluctue sans tendance ;
- à n = 6, il décroît de 0,154 à 0,064 (avec un cran de +0,003 à k = 4) ;
- à n = 5, il décroît jusqu'à k = 5 (0,041), puis remonte sur les trois derniers niveaux : 0,041 ; 0,060 ; 0,062. Le niveau k = 7 est nouveau.

**Le point de rupture 1 ne se réalise pas** aux tailles calculées, mais la remontée à n = 5 sur k = 5 à 7 reste à surveiller. ρ est toujours plus déséquilibrée que ν.

## 8. Limites, temps de calcul, commandes

**Limites.**
- Le régime de H est vide pour n ≤ 10 : rien ici ne confirme ni ne réfute H. Le niveau maximal d'une conclusion est une indication. Faute de proxy retenu, il n'y en a aucune.
- Valeurs exactes : n ≤ 6 et k ≤ 6, plus n = 5, k = 7. Aucune valeur exacte à n ≥ 7.
- P1 dépend du mélange des tailles initiales. Restreindre ce mélange à k ≤ K/2 baisse p_0,1 de 0,002 à 0,017 sous P1, et de 0,001 à 0,009 sous P2 (`sorties/tables.md`, § H). Cela ne change aucune conclusion.
- La famille « ET » ou XOR d'une sortie réduite se lit sur les tables. Une case (Y, Z) absente est complétée par 0 ; ce cas est rare.
- Le calcul a partagé la machine (12 cœurs, 16 Go) avec l'expérimentateur 2. Une première tentative à n = 6, k = 6 en une passe (4 Go de tables) a saturé la mémoire. Elle a été arrêtée et refaite en 16 passes.

**Temps de calcul mesuré** (temps réel, 12 fils) :

| Calcul | Temps réel |
|---|---|
| Loi exacte, n = 4 | 29,5 s |
| Loi exacte, n = 5, k ≤ 6 | 4,4 s |
| Loi exacte, n = 6, k ≤ 5 | 11,1 s |
| Loi exacte, n = 6, k ≤ 6 (16 passes) | 2 min 29 s |
| Loi exacte, n = 5, k = 7 (2 passes) | 7 min 23 s |
| Proxys, n = 5 à 8 | 0,2 s ; 0,9 s ; 1,8 s ; 6,8 s |
| Proxys, n = 9 | 33 s |
| Proxys, n = 10 | 3 min 8 s |
| Pilote | environ 50 s |
| Diagnostics Python | environ 1 min |

Total : **environ 25 minutes de calcul**, tentative avortée comprise, loin du plafond de trois heures. Le temps non utilisé ne permettait pas, à méthode égale, d'atteindre n = 6, k = 7 (§ 3).

**Graines.** Graine maîtresse 20261206 ; le tirage i à la taille k et au n donné utilise la graine 20261206 ⊕ (n ≪ 56) ⊕ (k ≪ 32) ⊕ i (xoshiro256** initialisé par splitmix64). Les tirages ne dépendent pas de l'ordonnancement des fils. Seul l'ordre de fusion des sommes en virgule flottante peut en dépendre, ce qui ne touche que les derniers chiffres. Le pilote a utilisé la graine 7.

**Rejouer.**
```
cd laboratoire/07_EXPERIMENTS/CYC-0086/test-H/experimentateur-1
sh lancer.sh /chemin/vers/un/dossier/brut   # compile, recalcule tout, écrit sorties/
```
Programmes : `exact.c` (loi exacte), `proxy.c` (P0, P1, P2), `commun.py`, `diagnostic_r.py`, `analyse.py` (tables, calibration, k*, κ ; écrit `sorties/tables.md`). Python 3 et bibliothèque standard ; C avec `cc -O3`.

**Fichiers produits** (dossier `test-H/experimentateur-1/`) :
- `exact.c`, `proxy.c`, `commun.py`, `diagnostic_r.py`, `analyse.py`, `lancer.sh` ;
- `sorties/exact_n4.txt`, `exact_n5.txt`, `exact_n6_k5.txt`, `exact_n6_k6.txt` (et `.err`), `exact_n5_k7.txt` (et `.err`) ;
- `sorties/cellules_n5.txt.gz` à `cellules_n10.txt.gz` (sommes par cellule (k, k′), qui suffisent à tous les estimateurs et IC ; 83 Mo compressés au total, dont 57 Mo pour n = 10) ;
- `sorties/diagnostic_r_n5.txt`, `diagnostic_r_n6.txt`, `sorties/tables.md`, `sorties/journal_proxys.txt`, `sorties/journal.txt` ;
- `sorties/niveau_n4_k1.bin` à `niveau_n4_k7.bin` (tables exactes à n = 4). Les tables exactes de n = 5 et 6 et les enregistrements par tirage sont régénérés par `lancer.sh` dans le dossier brut (écart 7).

Le message « ensemble trop plein » à la fin de `exact_n6_k6.err` et de `exact_n5_k7.err` venait d'un contrôle de capacité appliqué à tort au dernier niveau, qui n'est pas inséré dans l'ensemble. Il était sans effet sur les résultats, et il est corrigé dans `exact.c`.
