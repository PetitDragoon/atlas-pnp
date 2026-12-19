# Seuils et limites de la contraction pour 3-SAT · Détail des tableaux de Majdoddin 2026

Statut — Annexe de la [fiche de résolution](../../fiches/2026-12-07-resolution-seuils-et-limites-de-la-contraction-pour-3-sat.md). Valeurs relues sur les images des pages citées de Majdoddin 2026 (arXiv:2610.41622v1, 30 octobre 2026, non relu par des pairs), par un agent Claude Opus, le 7 décembre 2026. Les nombres sont ceux de l'article ; aucun n'a été recalculé. Les tableaux de l'article sont calculés par des scripts Python de son dépôt, que le carnet n'a pas exécutés.  
Relevé — 2026-12-07

## Questions et réponses

**Que contient ce fichier ?** Les tableaux de seuils et d'exposants de l'article, recopiés avec leurs hypothèses, pour que la fiche reste lisible. Chaque tableau porte sa page.

**Comment lire un seuil ?** Le nombre rapporté est log₂ de la plus petite taille (en clauses m ou en variables n) à partir de laquelle le terme principal de la borne prouvée passe sous l'exposant du meilleur algorithme connu. C'est une borne inférieure sur le vrai point de croisement : les termes omis sont positifs (définition 3.1, p. 19).

## Barres (p. 19 et 28)

- Densité bornée (m = Δn), comptage : barre min{0,5283 m ; 0,711 n}. La borne en clauses vient de Peng 2025 (O*(1,4423^m)), la borne en variables de Kutzkov 2026 (O*(1,637^n), qui améliore Kutzkov 2007). Sur l'exposant de clique, avec le total U < 2km de l'article d'Anthropic : ē(Δ) = min{0,5283 ; 0,711/Δ}/6, soit 0,0881, 0,0592, 0,0395 et 0,0278 pour Δ = 1, 2, 3 et 4,26. Avec le total exact U = 2(km − n) : ē_U(Δ) = min{0,5283 ; 0,711/Δ}/(6 − 2/Δ), soit 0,1321, 0,0711, 0,0444 et 0,0302.
- 3-SAT général : borne de décision déterministe 2^{0,4092 n} de Liu 2018. Contre la barre de comptage 0,7157 ou la barre aléatoire 0,3865 (Jiang 2026), les seuils généraux bougent d'un ou deux niveaux, soit un facteur au plus quatre environ.
- Max-3-SAT : O*(1,2886^m) de Xiao 2022, soit 0,3658 m ; en n, la recherche exhaustive. ē_max(Δ) = min{log₂ 1,2886 ; 1/Δ}/(6 − 2/Δ), soit 0,0915, 0,0732, 0,0625 et 0,0424.

## Tableau 4 · #3-SAT à densité bornée (p. 20)

log₂ m* contre la barre (7), pièces à ρ = 1/√2. Chaque colonne ajoute un changement à la précédente ; toutes sont « prouvées ».

| Δ | (P) article tel quel | (G) taille de groupe | (X) x₀ = 7, c = 30 | (T) base par arbre | (U) total exact | (C) lemme C, base brute | (U+C) tout |
|---|---|---|---|---|---|---|---|
| 1 | 33858 | 28761 | 22264 | 5396 | 1538 | 1685 | 417 |
| 2 | 68364 | 59309 | 46597 | 11684 | 6610 | 6059 | 1551 |
| 3 | 275616 | 122506 | 98247 | 25161 | 23117 | 19775 | 5227 |
| 4,26 | 552042 | 246356 | 197966 | 51204 | 47986 | 41546 | 10766 |

(P) : schéma de l'article, x₀ = 18, niveau supérieur q = 9. (G) : plus petite taille de groupe admise par la condition d'équilibrage et calendrier de marge optimisé (proposition 3.2). (X) : x₀ optimisé, d'où 7, admissible parce que c = 30 (lemme 3.4). (T) : base par arbre de contraction, e₀ = ω(1, ½, 1)/8 = 0,2554, d'où x₀ = 8 optimal (lemme 3.7). (U) : total exact U = 2(km − n). (C) : colonnes (X) et (U) avec le niveau supérieur du lemme C (q = 2,10 à Δ = 1), base brute ; il faut C₀ ≤ 2^61, et la proposition 3.10 donne C₀ ≤ 810. (U+C) : tous les changements (q = 2,41 à Δ = 1, deux niveaux). La première colonne reproduit la remarque de l'article d'Anthropic : contre la recherche exhaustive (barre 1/6), log₂ m* ≥ 8046 au niveau 4, contre « log m > 8000 ». De (P) à (U+C), le facteur est 81 à densité un et 51 à densité 4,26.

## Tableau 5 · 3-SAT général (p. 21)

log₂ n*, algorithme de comptage contre la barre de décision 0,4092, ρ = 1/√2. Toutes les lignes viennent de la formule de niveau fermée de l'article d'Anthropic, log K_ℓ = (3x₀ + 6)2^ℓ − 6ℓ − 2x₀ − 6 et e_ℓ ≤ 0,85 ρ^ℓ, pas d'un calendrier admissible.

| Ligne | Comptabilité et leviers | log₂ n* | Statut |
|---|---|---|---|
| G0 | inégalités de l'article, x₀ = 18, q = 17 | 2,2·10^12 | prouvé (terme principal) |
| G1 | même construction comptée finement, Δ(ε) de Calabro, x₀ = 18, q = 17 | 3,4·10^10 | estimation |
| G2 | G1 avec la base par arbre | 8,6·10^9 | estimation |
| G3 | G2 avec x₀ = 7 | 3,9·10^9 | estimation, optimiste |
| G4 | G1 avec x₀ = 7, q = 2,2 | 2,0·10^9 | conditionnel : regroupement du réseau des variables |
| G5 | G1 + ε optimisé + taux d'élimination ½, x₀ = 18, q = 17 | 8,6·10^9 | conditionnel : famille de tests |
| G6 | G5 avec la base par arbre | 2,1·10^9 | conditionnel : famille de tests |
| G7 | G5 avec x₀ = 7, q = 2,2 | 5,0·10^8 | conditionnel : les deux |

Réserves de l'auteur (p. 20-21) : à x₀ = 7 la formule fermée n'est pas admissible et sous-estime log K (1728 contre 2474 à densité un, six niveaux), donc G3, G4 et G7 sont optimistes d'un facteur non calculé ; G4 demande un lemme de regroupement pour le réseau des variables, non vérifié ; G5 à G7 demandent une famille de tests de parité de taux proche de ½, constructible par sous-échantillonnage deux à deux indépendant au prix de log₂ µ bits par marque, non recomptés.

## Tableau 6 · Spectre de Max-3-SAT (p. 29)

| Δ | Barre (10) | (P) tel quel | (U) arbre, U exact | (C) lemme C, base brute | (U+C) tout |
|---|---|---|---|---|---|
| 1 | 0,0915 | 68364 | 4107 | 3671 | 1016 |
| 2 | 0,0732 | 68364 | 6344 | 5845 | 1489 |
| 3 | 0,0625 | 137430 | 11308 | 10113 | 2594 |
| 4,26 | 0,0424 | 275616 | 23770 | 20805 | 5371 |

Statut : prouvé. À densité un le seuil dépasse celui de #3-SAT (1016 contre 417, un niveau de plus) parce que le concurrent Max-SAT y est plus rapide ; à partir de la densité deux il est plus petit, le seul concurrent numérique en n étant 2^n. Il faut C₀ ≤ 2^47,8 dans la ligne la plus serrée.

## Tableau 7 · Les leviers, chiffrés (p. 53)

Densité un, valeurs de log₂ m* du modèle de terme principal ; les lignes hypothétiques supposent une constante ou une construction absente. Les lignes du second bloc sont calculées à la barre 0,0867 (un ancien concurrent 2^{0,52n}) : seuls les facteurs comptent.

| Levier | Effet | Statut |
|---|---|---|
| cas de base | force brute e₀ = ½ → arbre 0,2554 : 22264 → 5396 (4,1×) | prouvé (lemme 3.7) |
| total exact des bits d'arête | U < 2km → U = 2(km − n), barre 0,0881 → 0,1321 : 5396 → 1538 (3,5× ; 1,07× à Δ = 4,26) | prouvé |
| taille de groupe par niveau | 2^{3ℓ+x₀} → plus petite admissible : 33858 → 28761 (1,2×) | prouvé (prop. 3.2) |
| taille initiale x₀ | 18 → 7 : 28761 → 22264 (1,3×) | prouvé (c = 30) |
| équilibrage du niveau supérieur q | 9 → 2,03 : 22264 → 5037 (4,4×) ; avec base par arbre et U exact : 1538 → 417 | prouvé (lemme C, prop. 3.10) |
| calendrier de marge ζ_ℓ | le 2^{−ℓ−5} de l'article est à 2 % de l'optimum en log K | forme prouvée (rem. 3.3) |
| queues plus fines dans l'équilibrage | 22526 → 18666 (1,2×) | hypothétique, à prouver |
| constantes de surcoût | 3ζ, 3/K → ζ, 1/K : 18666 → 13549 (1,4×) | hypothétique |
| aucune marge d'équilibrage | s = 1 : 22526 → 3168 (7×) | hypothétique |
| facteur par niveau ρ | 1/√2 → ½ : 22264 → 2091 (11×) | hypothétique ; sous 2/3 exclu dans la forme de l'annexe B pour les profils concaves (prop. 4.24), sous ½ pour deux fusions |
| croissance de K par niveau | K_{ℓ+1} = 16 K_ℓ au lieu du carré : 33858 → 378 | hypothétique ; exclu dans la classe réécrire et fusionner |
| densité de la sparsification (général, depuis G7 = 5,0·10^8) | Calabro → Δ = 1/ε : 6,2·10^7 ; → Δ = 2 : 1,6·10^7 (32×) | paramètre (prop. 3.15) |
| élimination par tests de parité | U/n de 1400 environ → 800 : 2,5·10^8 ; 200 : 1,6·10^7 ; 50 : 9,7·10^5 ; 25 : 2,4·10^5 | 800 est le plancher du paradigme ; au-dessous, aucune construction connue |
| ρ (général) | 1/√2 → 2/3 → ½ : 5,0·10^8 → 6,2·10^7 → 2,4·10^5 | hypothétique ; 2/3 est le plancher de la forme de l'annexe B |

## Exposants à quatre nœuds (tableau 2, p. 13)

Exposants de N à K = 4 (bornes supérieures ; plancher d'entrée 3, plancher d'aplatissement et borne de largeur 4, borne de rang de Christandl, Vrana et Zuiddam 4,638).

| Courbe | Statut | Meilleur arbre | Hybride de recouvrement | Annexe B (m → ∞) | Sous N⁴ ? |
|---|---|---|---|---|---|
| ω = 2 | hypothétique | 4 | 23/6 | 3,547 (3,631 à m = 256) | oui |
| actuelle | deux prépublications | 4 | 3,9305 | 3,9142 | oui |
| OpenAI | annoncée, Lean annoncé | 4,0264 | 3,9963 | 3,9720 | oui |
| VXXZ | relue par des pairs | 4,0860 | 4,0790 | 4,0802 (4,140 à m = 256) | non |

À ω = 2 aussi : 23/6 ≈ 3,833 pour la construction simple (théorème 2.7) et 3,8179 pour le regroupement compté par rangs. La colonne « annexe B » est une limite m → ∞ argumentée, sauf aux m indiqués (calculés). La courbe actuelle repose sur Amanov 2026 et Uznański 2026 ; la courbe VXXZ est celle de Vassilevska Williams et coauteurs, 2023.

## Exposant par bit d'arête des dispositions à un niveau (tableau 3, p. 16)

| K | Entrée 2/K | Pièces idéales | Annexe B, ω = 2 | Arbre, ω = 2 | Annexe B, courbe actuelle | Arbre, courbe actuelle |
|---|---|---|---|---|---|---|
| 4 | 0,5 | 0,5 (exact) | 0,591 (lim) | 0,667 | 0,652 (lim) | 0,667 |
| 6 | 0,333 | 0,444-0,449 (c) | 0,4904-0,4907 (c) | 0,533 | 0,5342-0,5345 (c) | 0,6 |
| 9 | 0,222 | ≥ 0,386 (s) | 0,434-0,437 (c, lim) | 0,5 | ≤ 0,490 (c, lim) | 0,5625 |
| 16 | 0,125 | non calculé | [0,416 ; 0,483] (c, lim) ; ≥ 0,390 (s, K₄ au sommet) | 0,5 | ≤ 0,4996 (c, lim) ; ≥ 0,407 (s, K₄ au sommet) | 0,533 |

(c) borne certifiée sur tous les profils ; (s) recherche numérique, estimation basse ; (lim) limite des blocs longs, convergence argumentée.

## Jeu des tailles (tableau 8, p. 53)

| K (disposition) | Plancher d'entrée | Pièces idéales | Pièces de l'annexe B | Arbre (brut) |
|---|---|---|---|---|
| 4 (2 × 2) | 3 | 3 | 3,414 | 4 |
| 6 (2 × 3) | 5 | [6,667 ; 6,725] | 6,988 | 8 |
| 9 (3 × 3) | 8 | ≥ 13,90 | ≥ 14,69 | 18 |

Exposants de N ; diviser par C(K, 2) pour l'exposant par bit d'arête. Les valeurs à K = 6 et 9 avec pièces non triviales sont des estimations basses par recherche. Parmi 280 dispositions aléatoires d'une à sept croisées à K = 6 avec pièces idéales, aucune ne passe sous la grille 2 × 3 (meilleure valeur 7,0 ; tableau 12, p. 56, lu en texte seulement).

## Calendriers admissibles (tableau 10, p. 55, lu en texte seulement)

Densité un, base brute, x₀ = 7 : log₂ K_ℓ = 7 ; 38,5 ; 111 ; 263 ; 575 ; 1205 ; 2474 et e_ℓ = 0,500 ; 0,443 ; 0,334 ; 0,244 ; 0,175 ; 0,124 ; 0,0880. Densité un, base par arbre, x₀ = 8 : log₂ K_ℓ = 8 ; 40,7 ; 116 ; 274 ; 600 et e_ℓ = 0,255 ; 0,226 ; 0,171 ; 0,123 ; 0,0880. Le dernier niveau de chaque bloc est la clique du sommet, log₂ m* = 9 log₂ K_L.

## Voie d'OpenAI (section 3.9, p. 30, et introduction, p. 4)

| Route | Ce que l'article en dit | Valeur |
|---|---|---|
| Texte principal (interpolation rationnelle) | recherche exhaustive en dessous de ce seuil, à toute densité, d'après Szeider 2026 | log₂ n* ≥ 1,09·10^10 |
| Annexe D (contraction de tenseurs booléens), constantes lues dans le texte | terme principal log₂ T ≈ (s/√λ)(C_w M₀/s + 1), λ = ⌈log₂ s⌉, s = n + m, d'où log₂ s* = ((C_w M₀/s + 1)/ē)² ; C_w = 18535 bits par fil racine, dominé par 1/√ε = 362 | log₂ s* ≈ 4,4·10^10 (densité un), 1,4·10^12 (densité 4,26) |
| Annexe D avec des améliorations justifiables mais non prouvées | C_w tombe à 106-134 | log₂ s* ≈ 3,7·10^5 à 5,9·10^5 (densité un), 3,7·10^6 à 5,8·10^6 (densité 4,26), encore 17 à 26 fois la colonne (X) du tableau 4 |

La condition u ≥ λ^{4/5} sur chaque appel actif, lue littéralement, ne tient que pour λ ≥ 2^85 ; Tulsyan 2026 la prend pour une hypothèse de la preuve, ce qui place le point de croisement au-delà de 2^{2^85}. L'auteur l'écarte, parce qu'elle ne sert qu'à absorber des puissances fixes de λ ; ses valeurs pour l'annexe D sont donc des estimations en ce sens.

## Lecture détaillée des sections 2 à 4

Texte de lecture repris de la première rédaction de la fiche, qui le résume. Pages relues sur l'image sauf mention.

### Le modèle à nombre de nœuds fixé (section 2, p. 6-16)

La somme de clique (K, λ) porte une chaîne de λ bits sur chaque arête du graphe complet et une table arbitraire en chaque nœud ; sa valeur est la contraction du réseau de tenseurs du graphe complet de dimension de lien N = 2^λ. Le temps s'écrit 2^{eS} avec S = C(K, 2)λ bits d'arête ; e est l'exposant par bit d'arête, et la force brute a e = 1 (p. 7). Trois modèles : les arbres de contraction (Austrin 2017) ; les méthodes de rang un, qui écrivent la somme comme une décomposition en rang du tenseur du graphe et incluent les algorithmes par rang de bord ou rang asymptotique, dont le coût est au moins ce rang (définition 2.2) ; et les Signed Network Sums, sommes signées de réseaux calculés à partir des tables, chacun contracté dans son propre ordre, dont le coût est au moins le nombre total d'entrées matérialisées (définition 2.3, p. 8).

L'échelle des planchers (proposition 2.4, p. 8) : tout algorithme a e ≥ 2/K (plancher d'entrée) ; toute méthode de rang un a e ≥ ⌊K²/4⌋/C(K, 2), qui tend vers ½, pour le rang, le rang de bord et le rang asymptotique (plancher d'aplatissement) ; tout arbre a e ≥ c(K − c)/C(K, 2) avec c = ⌈K/3⌉, qui tend vers 4/9. Aucune borne au-dessus du plancher d'entrée n'est connue pour les Signed Network Sums à K fixé.

- **Trois nœuds** (théorème 2.5, p. 9) : toute somme signée de réseaux à trois nœuds dont la première contraction est bilinéaire est une méthode de rang un ; pour K = 3 le coût est au moins N^ω, soit e ≥ ω/3, atteint par un seul arbre.
- **Quatre nœuds** (théorème 2.7 et corollaire 2.8, p. 11-14) : par l'identité des huit carrés sur des blocs de trois bits, si ω = 2 la somme se calcule en N^{23/6}, soit e(4) ≤ 23/36, contre N⁴ pour toute méthode de rang un et tout arbre ; sur la courbe actuelle (Amanov 2026 ; Uznański 2026, non relues), N^{3,9305}. Sur la courbe relue par des pairs (Vassilevska Williams et coauteurs, 2023), aucune construction ne passe sous N⁴. Entre N³ et N^{3,547}, rien n'est connu dans un sens ni dans l'autre (remarque 2.9).
- **Six, neuf et seize nœuds** (p. 14-16) : à ω = 2, les constructions à un niveau battent la borne de largeur, donc tout arbre ; à K = 6, 7,360 contre 8. Sur la courbe actuelle, à K = 6, elles battent le meilleur arbre trouvé (8,017 contre 9) mais pas la borne de largeur 8.
- **L'exposant par bit en fonction de K** (tableau 3, p. 16) : les constructions restent à une fraction à peu près constante sous l'arbre (0,89, 0,92 et 0,87 à K = 4, 6 et 9), tandis que leur rapport au plancher d'entrée grandit (1,00, 1,33 et au moins 1,74 avec des pièces idéales).

### La récursion et ses leviers (section 3)

Un niveau place g² nœuds en grille g × g, récrit la croisée de chaque rectangle en pièces, fusionne les lignes ou les colonnes, regroupe les g nœuds obtenus en K groupes et recommence (p. 18) : K_{ℓ+1} = (s_ℓ K_ℓ)² et e_{ℓ+1} = (ρ + 3ζ_ℓ) e_ℓ + 3/K_ℓ, avec ρ = 1/√2 pour les pièces de l'annexe B, d'où e_ℓ de l'ordre de (log K_ℓ)^{−1/2}. Les leviers prouvés : la plus petite taille de groupe admissible (proposition 3.2), la constante des pièces c = 30 (lemme 3.4), une base par arbre de contraction, e₀ = 0,2554 au lieu de ½ (lemme 3.7), le total exact des bits d'arête, un lemme de regroupement pour le niveau supérieur qui fait tomber l'exposant d'équilibrage q de 9 vers 2 (lemme 3.8), et C₀ ≤ 810 (proposition 3.10). Aucun ne change l'échelle : log₂ m* ≈ q(3x₀ + 6)(c′/ē)^{1/α′} avec α′ = log₂(1/ρ), car log K double à chaque niveau tandis que e ne baisse que du facteur ρ (p. 29). La proposition 3.12 en tire un plancher structurel : la récursion n'agit qu'au-delà de 2^56 clauses, pour tout problème.

Avec des tables entières, la même récursion calcule le spectre de Max-3-SAT, le nombre d'affectations qui satisfont exactement j clauses, en 2^{O(km/√log m)} (proposition 3.11, p. 27), donc en temps sous-exponentiel en n seulement à densité bornée. L'auteur observe que cela réfute l'hypothèse Sparse Max-3-SAT d'Alman 2020, ce qui suivait déjà de l'une ou l'autre réfutation d'ETH par la réduction d'Impagliazzo 2001 (p. 28). Pour 3-SAT général, le facteur log log n de la borne générale est log Δ, la densité de la sparsification évaluée à l'exposant cible (proposition 3.15, p. 32) ; il disparaîtrait avec une sparsification de densité indépendante de ε, ou avec une élimination des affectations très violantes en O(n) bits partagés.

### Les limites (section 4, p. 33-49)

**La dichotomie** (proposition 4.1, p. 34). Si e(K) ≥ C(log₂ K)^{−α′}, alors log₂ m* ≥ q(C/barre)^{1/α′} ; si e(K) ≤ CK^{−β}, alors log₂ m* ≤ (q/β) log₂(C/barre) + q. Pour 3-SAT général, la barre vaut environ 3,2·10^{−4} par bit d'arête (estimation tirée du tableau 5). Une récursion où K croît d'un facteur constant par niveau donnerait une décroissance polynomiale ; l'élévation au carré de l'article d'Anthropic ne donne qu'une décroissance polylogarithmique.

**La classe « réécrire et fusionner »** (définition 4.2, p. 35). Un niveau partitionne les arêtes en configurations ; chaque configuration est récrite bloc par bloc par une identité exacte en au plus 2^{o(m)} pièces, et chaque choix d'une pièce par paire (configuration, bloc) est un terme. Une fusion n'est utilisable que si chaque configuration touche au plus deux de ses groupes, et construire une table coûte au moins son nombre d'entrées. Une pièce à cheval sur deux groupes coûte le log₂ de son rang à travers eux. Les classes RM_p ont au plus p fusions par niveau ; RM₂^bh exige des fusions équilibrées (groupes de même taille, entre 2 et K/2 groupes) et homogènes. Le niveau d'Anthropic est dans RM₂^bh, et la classe ne lui fait pas payer plus que lui-même ne se fait payer (remarque 4.3) ; l'annexe D d'OpenAI n'y est pas. L'équilibre est indispensable (remarque 4.4). Les pièces de grande arité sont dans la classe ; les hyperarêtes n'y sont pas (remarque 4.5).

**Conséquences et échanges** (p. 36-39). Toute identité a une pièce de log₂-rang au moins rm − log₂|I_C| à travers une coupure traversée par r arêtes (plancher des tiroirs, proposition 4.6) ; partager le calcul entre termes ne descend pas sous la taille des tables (proposition 4.7) ; une configuration peut au mieux partager son coût moitié-moitié entre deux fusions, ρ ≥ ½ (proposition 4.8) ; au plus K(c₁c₂ + c₁ + c₂)/2 arêtes sont dans des configurations à quatre cellules non vides (proposition 4.9). Les fonctionnelles quantiques de Christandl, Vrana et Zuiddam montrent qu'une configuration posée sur au plus trois des quatre cellules découpées par deux fusions ne peut pas échanger de coût entre elles (lemme 4.11, p. 39). Les seules inégalités d'aplatissement n'y suffisent pas : un triangle porte le tenseur de multiplication matricielle et admet des familles qui les respectent toutes (exemple 4.10).

**Les théorèmes de décroissance** (p. 39-45). Théorème 4.12 : tout algorithme de RM₂^bh dont les méthodes de base ont un exposant au moins (log₂ n)^{−3} a un exposant au moins (log₂ K)^{−3} sur les instances uniformes à K nœuds. L'exposant 3 est un artefact de la preuve ; le vrai est entre 1 et 3 si des pièces idéales existent. Théorème 4.13 : tout algorithme en grille, base comprise, a un exposant au moins 1/log₂ K, borne atteinte par des pièces idéales si elles existent (remarque 4.14). Corollaire 4.15 : log₂ m* ≥ q/barre, soit au moins 6,2·10³ pour 3-SAT général. Le théorème 4.18 et le corollaire 4.19 couvrent la récursion telle qu'écrite, un bloc par chaîne, à un facteur 1 − δ près, δ < 8,5·10^{−22}. Corollaire 4.21 : dans RM₂^bh, aucun temps 2^{n^{1−c′}} ; mais la borne sur le seuil n'est alors que log₂ m* ≥ 29.

**Arguments de taille** (section 4.6, p. 45-46). À K = 6, la grille 2 × 3 avec pièces idéales vaut entre 6,667 et 6,725, contre 8 pour l'arbre et 5 pour l'entrée ; les constructions restent à 3,7 %, 5,0 % et 6,2-6,6 % de leur plancher de taille à K = 4, 6 et 9, un écart borné. L'auteur argumente que la question de taille, à tout K fixé, se ramène aux familles de pièces à quatre pattes, donc à la fenêtre de K = 4. L'inégalité de Song 2021 (proposition 4.22) rend inconditionnel le plancher à trois coupures à K = 4, calculé sur une grille de paramètres.

**Trois échappatoires bloquées** (section 4.7, p. 47-48). Chacune laisse une coupure à travers laquelle la configuration est de rang plein. La recherche d'identités sur une configuration du plan affine à neuf points qui touche trois groupes de chaque fusion donne ρ = 1 pour les pièces locales (proposition 4.23). Les tables fusionnées structurées ne font pas avancer la récursion (argumenté). Dans la forme des pièces de l'annexe B, tout profil concave donne ρ ≥ 2/3 (proposition 4.24) ; l'espace de Fock fermionique donne ρ → 1 (argumenté).

**Ce qui reste ouvert** (section 4.8, p. 48-49) : le cas général à quatre cellules, dont le plus petit cas ouvert est K₄ moins une diagonale ; les niveaux équilibrés non homogènes, qui demandent un lemme de robustesse ; trois fusions ou plus ; et la porte ouverte, les configurations hyperarêtes. Pour celles-ci l'auteur énonce une condition nécessaire, non suffisante : elles devraient aussi être réalisables (les inégalités de rang à six parties ou plus sont incomplètes), constructibles près de leur taille, peu nombreuses par bloc, avec des constantes modérées.

## Sources

- Majdoddin 2026, pages 1, 3-5, 7-9, 11, 13-21, 23-50 et 53 lues sur l'image ; pages 2, 6, 10, 12, 22, 51, 52 et 54-56 en texte extrait seulement. `[lu]`
- Les travaux cités ici le sont d'après l'article ; voir la [liste des travaux antérieurs](seuils-contraction-3sat-travaux-anterieurs.md). `[non lus]`
