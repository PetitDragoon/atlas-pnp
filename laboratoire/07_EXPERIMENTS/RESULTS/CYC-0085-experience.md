# CYC-0085 · Expérience du rédacteur

**Version 2 · 4 décembre 2026 · après la critique du contradicteur.** Le programme calcule en plus : la distance sur le quotient affine TV(Φ₊ν, Φ₊η) (objection 7) ; 1 − η₃(Eⱼ) et Δⱼ⁽³⁾, pour la forme par degré du corollaire 5 (objection 4) ; λ_H (objection 3) ; l'injection à une porte sous l'hypothèse affaiblie (objection 6) ; les familles T₁ et T₂ de la proposition 7′ (objection 1). Les bornes de la section 6 sont imprimées comme écart à 1. Aucune valeur de la version 1 ne change. 154 valeurs comparées, 0 désaccord, 0 échec de contrôle.

Rédacteur de la démonstration et de l'expérience du cycle 85 (phase 6), 4 décembre 2026, session Claude (Opus 5.5), contexte distinct des explorateurs et de la direction. Programme : [`07_EXPERIMENTS/CYC-0085/experience.py`](../CYC-0085/experience.py) (version 2, SHA-256 `1aea1bd01182c108b6394cb36d43cc368df06210f6d6460431c11b3cdbd431d4` ; version 1 : `1f0dd310…`). Démonstrations contrôlées : [`05_PROOFS/DRAFTS/CYC-0085-v2.md`](../../05_PROOFS/DRAFTS/CYC-0085-v2.md) (version 2) et [`CYC-0085.md`](../../05_PROOFS/DRAFTS/CYC-0085.md) (version 1). Version 2 : critique du contradicteur lue en entier. Pièces lues : énoncé, carte, confrontation, explorations A, B et C, dossier du bibliothécaire, seconde recherche, programmes des trois explorateurs (lus, non exécutés, non modifiés). Non lus : notes de la direction, `memoire/evaluation/`.

## Questions et réponses

**Le recalcul indépendant confirme-t-il les tables des explorateurs et du contradicteur ?** Oui. Les 145 valeurs publiées par A, B et C qui ont été comparées (cardinaux, distances, constantes κ, ρ, part des variables inessentielles, biais, images de l'injection à une porte) concordent toutes, exactement pour les fractions et à l'arrondi publié pour les décimales. Les 9 valeurs du contradicteur (distance sur le quotient, sommes de l'injection affaiblie) concordent aussi.

**Qu'est-ce qui est calculé, et qu'est-ce qui est extrapolé ?** Tout ce qui est tabulé est calculé en arithmétique exacte, à n = 2, 3, 4 pour tout j et à n = 5 pour j ≤ 5. Rien n'est extrapolé vers le régime m/n³ → ∞. Deux nombres à n = 103 et 200 sont des valeurs exactes de bornes démontrées. Une heuristique y est seulement évaluée, et marquée [Inférence].

**Un contrôle a-t-il échoué ?** Un seul, dans une première version du programme, et l'erreur venait du programme. J'y avais testé l'invariance de la loi du profil **complet** par la translation d'une direction. Le calcul l'a réfutée à n = 4, j = 3 à 6. La raison est que les cubiques qui évitent k bougent avec les quartiques. L'énoncé de C (proposition 3), qui restreint les caractères cubiques à Θ_k, est le bon. Ce contre-exemple est conservé comme contrôle négatif et donne le point 4 de la proposition 3 de la démonstration. Dans la version déposée, aucun contrôle n'échoue.

## Ce que le carnet savait déjà

La [démonstration](../../05_PROOFS/DRAFTS/CYC-0085.md#ce-que-le-carnet-savait-déjà) donne les requêtes au carnet et ce qu'elles ont rendu. Pour le calcul, le carnet avait :
- les coûts exacts à n ≤ 4 du cycle 84 (programme `couts.py` de B, réutilisé par A et B dans ce cycle) ;
- les tables de B à n = 4 et 5 (n = 5 jusqu'à j = 6, par `ej5.py`) ;
- les contrôles de A (`analyse_a.py`, `verif_lemmes.py`) et de C (`enum2.py`, `analyse.py`).

Le présent programme n'importe ni ne recopie aucun de ces codes.

## Commande et durée

Machine du carnet, Python 3.14.8, bibliothèque standard seule.

| Commande | Durée mesurée | Sorties |
|---|---:|---|
| `cd laboratoire/07_EXPERIMENTS/CYC-0085 && python3 -I experience.py` | 98 s en version 2 (temps réel 97,9 s ; version 1 : 97,3 s) | `sorties/experience_sortie.txt` (journal complet), `sorties/tables.csv` (une ligne par (n, j), fractions exactes) |
| même commande avec `--sans-n5` | 63 s (version 1 ; non relancée en version 2) | mêmes fichiers, sans n = 5 |

La durée se répartit ainsi : 52 s pour certifier les fonctions de coût 7 à n = 4, 16 s pour les coûts à n = 5, et le reste pour les contrôles.

## Méthode

**Coûts exacts (implantation propre).**
- *Normalisation.* On ne garde que les fonctions normales (F(0) = 0). Une porte utile entre deux nœuds normaux distincts calcule u∧v, u∧¬v, ¬u∧v, u∨v ou u⊕v.
- *États.* Un état est l'ensemble des fonctions des portes. On en garde un représentant par orbite de 𝒢 = {x ↦ σ(x) ⊕ a}. La forme canonique est calculée par force brute : plus petite liste triée des images sur les |𝒢| éléments.
- *Taille des états stockés.* On stocke les états jusqu'à 4 portes à n = 4 (2 396 représentants), et jusqu'à 3 portes à n = 5 (174 représentants).
- *Niveaux.* Les niveaux suivants s'obtiennent par un pas, puis par deux pas depuis la dernière taille stockée. On ferme ensuite sous 𝒢 par ses générateurs.
- *Coût 7 à n = 4.* Les 1 360 fonctions normales qui restent forment 12 orbites. Chacune est certifiée par un circuit explicite à 7 portes, rejoué porte par porte, ce qui donne E₇ = toutes les fonctions.
- *Contrôle brut.* À n = 2 (tous les coûts) et à n = 3 (coûts ≤ 3), une énumération brute (16 types, couples ordonnés, constantes, sans normalisation ni symétrie) redonne exactement les mêmes coûts.
- *Comparaison externe, de mémoire et non vérifiée.* La répartition des coûts à n = 4 (6, 64, 456, 2 474, 10 624, 24 184, 25 008, 2 720 fonctions nouvelles par niveau) coïncide avec celle que je retiens de Knuth 2011 (*The Art of Computer Programming*, vol. 4A, § 7.1.2 ; déjà au carnet, BIB-07298). Ce rapprochement ne sert à aucune conclusion.

**Quantités, toutes exactes.**
- Le profil est calculé par la transformée de Möbius de la table, puis lu par tables d'octets.
- Δⱼ, Δ quadratique, κⱼ et κ quadratique sont calculés en entiers.
- TV(ν, η₂₃) se calcule **classe par classe avec des valeurs absolues**, indépendamment de la formule 1 − Σ|S_c|²/(|E|Q), puis on compare les deux. De même en degré deux.
- ρⱼ est mesuré directement (part des fonctions qui ignorent x_{n−1}), puis comparé à |Eⱼ(n−1)|/|Eⱼ(n)|.
- ν(∃ i inessentielle), ν(Deg) et ν(Deg′) sont mesurés directement, et l'on contrôle l'inclusion-exclusion du lemme 11.

**Contrôles de la démonstration** (numéros de `CYC-0085.md`).

| Énoncé | Où | Résultat |
|---|---|---|
| Prop. 1 (stabilité par 𝒢, m ≥ 1 ; échec à m = 0) | n = 3, 4, tout j | conforme (stable pour j ≥ 1, non stable pour j = 0) |
| Prop. 2 (vue locale) | n = 3, 4, tout j | égalité exacte des lois |
| Prop. 3, points 1 à 3 | n = 3, 4 (tout j ≥ 1) ; n = 5 (j ≤ 5) | conforme ; 2 048 couples de caractères à n = 4 |
| Prop. 3, point 4 (contrôle négatif) | n = 4 | loi complète non invariante pour j = 3 à 6 |
| Th. 4, points 2, 3, 6 (degrés 2 et 3, et degré 2) | n = 2 à 5 | égalités et inégalités exactes à toutes les lignes |
| Prop. 6, point 1 (mintermes) | n = 2 à 5 | conforme ; décision exacte par 2^Σ ≤ \|E\|^\|E\| |
| Prop. 7 (orbites) | n = 3, 4, toutes les orbites | conforme ; plus petite TV d'orbite 0,8125 à n = 4 |
| Prop. 8 (θ_k ≤ (log₂\|Eⱼ\|/N)^⌊k/n⌋) et C-488 prop. 3 | n = 2, 3, 4, tous j ≥ k ≥ n ; n = 5, j = 5 | conforme |
| Prop. 9 (θ ≤ 2^s·γ/\|E\| ≤ κ, un ou deux monômes) | n = 3, 4 | conforme ; profil complet non testable (d > j) |
| Lemme 11 (ρ, encadrement, inclusion-exclusion) | n = 2 à 5 | conforme |
| Prop. 12 (Ign ⊆ Deg ⊆ Deg′ ⊆ Z′, en masses) | n = 3 à 5 | conforme |
| Prop. 14 (injection à une porte) | n = 3, 4, 5, tout j | injective, à valeurs dans Eⱼ, dépendance en x₀, inégalité de ρ |
| Prop. 14, hypothèse affaiblie E″ (v2) | n = 3, 4, 5, tout j | mêmes contrôles ; Σ ess ≥ celle de E′ ; n = 4 : 3, 54, 318, 558, 630 pour j = 1 à 5 |
| Th. 4, point 6 sur le quotient (v2) : Δ⁽²⁾ ≤ TV(Φ₊ν, Φ₊η) ≤ 1 − η(E) | n = 2 à 5, tout j | conforme |
| Th. 4, point 6 en degré trois (v2) : Δ⁽³⁾ ≤ 1 − η₃(E) | n = 2 à 5, tout j | conforme |
| Th. 4, point 7 (v2) : 1 − η₂₃ ≤ 1 − λ_H | n = 2 à 5, tout j | conforme ; λ_H = 0 à n = 4 pour j ≤ 6 |
| Prop. 7′ (v2) : R = RM(3, n) et J stables par 𝒢 ; chaque profil 2^(n+1) fois par classe modulo R ; profils de J dans ∪Zᵢ | n = 3, 4, toutes les fonctions | conforme ; TV(profil de J, U) = 3/4 (n = 3), 969/1024 (n = 4) |
| Prop. 16 (descriptions) | lois exactes de B, n = 3 et 4, j ≤ 2 | μ(constante) ≥ 1/8, support dans Eⱼ |
| Constantes de A à (1, 1/4) | n = 103 et 200 | log₂(Lₙ/N) ≤ −78,54 et (Lₙ/N)^(1/n) ≤ 2^(−0,7625) à n = 103 ; 2^(−0,7559) à n = 200 |

## Valeurs calculées

**n = 4** (p + t = 10)

| j | \|Eⱼ\| | profils | Δⱼ | κⱼ | TV(ν, η₂₃) = 1 − η₂₃ | Δ quad. | TV(ν, η) | ρⱼ | ν(∃) | ν(Deg′) |
|---|---:|---:|---|---|---:|---:|---:|---|---:|---:|
| 0 | 6 | 1 | 1023/1024 | 0 | 0,99902 | 0,9844 | 0,98438 | 5/6 | 1 | 1 |
| 1 | 70 | 7 | 1017/1024 | 0 | 0,99618 | 0,8906 | 0,93884 | 19/35 | 1 | 1 |
| 2 | 526 | 51 | 973/1024 | 0 | 0,97720 | 0,6423 | 0,88421 | 76/263 | 1 | 1 |
| 3 | 3 000 | 307 | 45467/64000 | 0 | 0,93314 | 0,4084 | 0,83538 | 29/375 | 0,2820 | 0,5947 |
| 4 | 13 624 | 761 | 14749/33536 | 0 | 0,76801 | 0,2100 | 0,67095 | 32/1703 | 0,0691 | 0,3729 |
| 5 | 37 808 | 1 022 | 3583/18904 | 0 | 0,41560 | 0,0807 | 0,37101 | 16/2363 | 0,0249 | 0,2260 |
| 6 | 62 816 | 1 024 | 38851/2010112 | 1600/1963 | 0,04110 | 0,0070 | 0,03837 | 8/1963 | 0,0150 | 0,1630 |
| 7 | 65 536 | 1 024 | 0 | 1 | 0 | 0 | 0 | 1/256 | 0,0144 | 0,1562 |

**n = 5** (p + t = 20 ; κⱼ = 0 pour j ≤ 5)

| j | \|Eⱼ\| | profils | Δⱼ | TV(ν, η₂₃) | Δ quad. | κ quad. | ρⱼ | ν(∃) | ν(Deg′) |
|---|---:|---:|---:|---:|---:|---|---|---:|---:|
| 2 | 1 252 | 121 | 0,999885 | 0,999957 | 0,9502 | 0 | 263/626 | 1 | 1 |
| 3 | 12 822 | 1 391 | 0,998673 | 0,999842 | 0,7746 | 0 | 500/2137 | 1 | 1 |
| 4 | 122 648 | 10 147 | 0,990323 | 0,999428 | 0,6417 | 0 | 1703/15331 | 0,5357 | 0,7177 |
| 5 | 1 117 888 | 75 787 | 0,927724 | 0,998037 | 0,4979 | 320/17467 | 2363/69868 | 0,1669 | 0,3743 |

**n = 3** : |Eⱼ| = 5, 38, 152, 232, 256 ; Δⱼ = 15/16, 3/4, 13/76, 21/464, 0 ; κ₃ = 16/29.

Valeurs exactes complètes : `sorties/tables.csv` (colonnes `TV_quotient`, `un_moins_eta3`, `Delta_cub` et `lambda_H` ajoutées en version 2).

**Version 2 : quotient affine, degré trois et corollaire 5 (section 2 bis du journal).**

| n | j | Δ⁽²⁾ | TV(Φ₊ν, Φ₊η) | 1 − η(Eⱼ) | Δ⁽³⁾ | 1 − η₃(Eⱼ) | Δ⁽²⁾ + Δ⁽³⁾ | 1 − λ_H |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 3 | 2 | 0,1316 | 0,1316 (5/38) | 0,3421 | 0,0789 | 0,2105 | 0,2105 | 1 |
| 3 | 3 | 0,0302 | 0,0302 (7/232) | 0,0776 | 0,0172 | 0,0431 | 0,0474 | 17/29 |
| 4 | 3 | 0,4084 | 0,6583 | 0,8354 | 0,3688 | 0,7961 | 0,7772 | 1 |
| 4 | 4 | 0,2100 | 0,4591 | 0,6709 | 0,1852 | 0,6433 | 0,3952 | 1 |
| 4 | 5 | 0,0807 | 0,2102 | 0,3710 | 0,0707 | 0,3509 | 0,1514 | 1 |
| 4 | 6 | 0,0070 | 0,0206 (81/3926) | 0,0384 | 0,0068 | 0,0366 | 0,0138 | 1 |
| 5 | 4 | 0,6417 | 0,9334 | 0,9757 | 0,7844 | 0,9930 | 1,4260 | 1 |
| 5 | 5 | 0,4979 | 0,9053 | 0,9635 | 0,5916 | 0,9884 | 1,0895 | 1 |

La condition nécessaire du corollaire 5, Δ⁽²⁾ + Δ⁽³⁾ > 1/4, échoue à n = 4 pour j ≥ 5 ; à ces longueurs, les règles acceptent de toute façon tout (remarque 13).

## Ce qui est calculé et ce qui ne l'est pas

- **Calculé** : tout ce qui précède, à n ≤ 4 pour tout j et à n = 5 pour j ≤ 5.
- **Non calculé** : n = 5, j ≥ 6 (B donne j = 6 avec une seule implantation ; il faudrait environ 4,8 millions de fonctions normales en mémoire et trois pas depuis 174 états) ; r_Q et r_K, qui sont identiquement nuls pour n ≤ 5 (remarque 13), puisque les règles acceptent tout.
- **Évalué seulement, [Inférence]** : n·((n+1)/(m+n+1))² ≈ 3,71·10⁻⁶ à n = 103 et 2,55·10⁻¹⁹ à n = 200, pour (1, 1/4). C'est la valeur numérique de l'heuristique de A, pas une borne.
- **Lecture des petites longueurs.** À n = 4, κ ≠ 0 n'apparaît qu'à la saturation (j = 6, |E₆| = 0,958·2¹⁶). À n = 5, Δⱼ décroît (0,990, puis 0,928 à j = 4, 5), mais 1 − η₂₃(Eⱼ) reste ≥ 0,998. Ces longueurs sont loin du régime m ≫ n³. Elles ne confirment ni n'infirment aucune conjecture sur Δₙ.

## Lois de descriptions (R3, simulation)

Aucune simulation aléatoire n'est employée ici. La loi exacte des descriptions de B (16 types, couples ordonnés parmi les sources et les portes précédentes, sortie sur la dernière porte) est calculée pour j ≤ 2 à n = 3 et 4.
- μ(constante) vaut 0,43 à 0,50, contre 2/|Eⱼ| sous ν. À n = 3, j = 2 : μ(∃) = 0,9948 contre ν(∃) = 0,25 ; TV(μ_π, U) = 0,81 contre Δ = 0,17.
- Le minimum de μ̂(χ) sur les caractères non triviaux vaut 0,66 à 0,76. Cela ne démontre pas la minoration μ̂ ≥ 1/8 de C, que la démonstration retire (§ 6).

Ces lois diffèrent de ν parce qu'elles comptent les descriptions avec multiplicité, et que le type de sortie uniforme place au moins 1/8 de la masse sur les constantes (proposition 16).

## Accords et désaccords avec les explorateurs

| Source | Valeurs comparées | Désaccords |
|---|---|---:|
| B, table n = 4 (|E|, profils, Δ, κ, Δ quad., κ quad., A_j, ρ ; j = 0 à 7) | 64 | 0 |
| B, table n = 5 (|E|, profils, Δ, Δ quad., κ quad., A_j, ρ ; j = 2 à 5) | 28 | 0 |
| A, n = 4 : TV(ν, η₂₃), ν(∃), images de la prop. 5, biais de u₁₂ et de t₁₂₃ | 33 | 0 |
| C : TV à n = 3 et 4, κ à n = 3, biais de u₁₂, part qui ignore une variable | 20 | 0 |
| Contradicteur (v2) : TV(Φ₊ν, Φ₊η) à (4, 3), (4, 4), (4, 5), (3, 2) ; Σ ess sous l'hypothèse affaiblie à n = 4, j = 1, 4, 5, 6, 7 | 9 | 0 |
| **Total** | **154** | **0** |

Les contrôles de B sur les cas que je n'ai pas recalculés (n = 5, j = 6 ; règles Q et K à n = 6 et 7) ne sont ni confirmés ni infirmés ici.

## Limites

- La forme canonique des états et la certification du coût 7 reposent sur le même argument de normalisation que les explorateurs (B l'énonce aussi). L'indépendance porte sur le code et sur la vérification, pas sur l'argument. Le contrôle brut à n ≤ 3 teste l'argument sans le supposer.
- À n = 5, la clôture de Eⱼ sous 𝒢 est construite par le programme. Le contrôle de stabilité y est donc tautologique, et il n'est fait directement qu'à n ≤ 4.
