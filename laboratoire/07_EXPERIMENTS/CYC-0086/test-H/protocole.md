# Test de la conjecture H aux tailles accessibles · protocole figé

Direction, 6 décembre 2026. Ce protocole est figé avant tout calcul. Son empreinte SHA-256 est notée dans le compte rendu. Les règles de décision ci-dessous ne changent pas après coup ; un écart se déclare comme tel.

## La conjecture testée

Conjecture H ([C-493](../../../04_HYPOTHESES/CLAIM_LEDGER.md#c-493)) : sous ν, uniforme sur les fonctions distinctes de complexité ≤ m (base B₂, constantes et sortie sur fil gratuites), une fonction typique est déséquilibrée sur la sphère S₃(0) = {x : |x| = 3}, dans le régime n³ ≪ m ≪ 2ⁿ/n. Par le théorème D de CYC-0086 (C-491, point 5), elle entraîne η₂₃(Eₘ) → 0 et Δₙ → 1.

## Ce que des tailles n ≤ 10 peuvent dire, et ce qu'elles ne peuvent pas dire

- Le régime de H est **vide** pour n ≤ 10 : n³ dépasse la complexité maximale (de l'ordre de 2ⁿ/n). Aucun calcul à ces tailles ne confirme ni ne réfute H.
- Ce que l'on peut observer : la **position de la transition** entre fonctions déséquilibrées et fonctions équilibrées, en fonction de n. H demande, en extrapolant, que la transition se fasse à une fraction **fixe** de la saturation. Le contraire de H la place à une taille **polynomiale** en n, donc à une fraction de la saturation qui tend vers zéro.
- À n fixé, une baisse du déséquilibre quand k approche la saturation est **attendue** (la loi tend vers l'uniforme sur toutes les fonctions). Elle ne compte ni pour ni contre H.
- Le niveau maximal d'une conclusion est donc une **indication** (niveau 1 à 2), pas un résultat.

## Observables

Pour une fonction F à n variables, t = binom(n, 3), D(F) = |dens_{S₃(0)}(F) − ½|.
- p_ε(n, k) = P(D ≥ ε) pour ε ∈ {0,1 ; 0,25} ;
- p_z(n, k) = P(2√t · D ≥ 3), un déséquilibre d'au moins trois écarts-types du bruit uniforme ;
- E[D] ;
- mécanisme : la part des sorties de type « ET » (8 types (y⊕a)(z⊕b)⊕c) et, pour elles, les densités sur S₃ de leurs deux entrées.

Références de l'uniforme sur toutes les fonctions (calculées par la direction, binomiale exacte) :

| n | t | P(D ≥ 0,1) | P(D ≥ 0,25) | P(z ≥ 3) | β_t(0,1) | β_t(0,25) |
|---|---|---|---|---|---|---|
| 5 | 10 | 0,7539 | 0,1094 | 0,0020 | 1,64 | 0,573 |
| 6 | 20 | 0,5034 | 0,0414 | 0,0026 | 1,34 | 0,164 |
| 7 | 35 | 0,3105 | 0,0019 | 0,0019 | 0,993 | 0,0252 |
| 8 | 56 | 0,1409 | 0,0002 | 0,0018 | 0,653 | 0,0018 |
| 9 | 84 | 0,0630 | < 10⁻⁵ | 0,0030 | 0,373 | 5,5·10⁻⁵ |
| 10 | 120 | 0,0353 | < 10⁻⁵ | 0,0025 | 0,181 | 6,1·10⁻⁷ |

β_t(ε) = 2e^(−2ε²t), le terme d'erreur du corollaire 20′.

## Lois

1. **Exacte** : ν⁼ₖ (uniforme sur les fonctions de complexité exactement k) à n = 4 et 5, déjà calculée au cycle 86 (à recalculer comme contrôle), et à **n = 6** aussi loin que le temps le permet (k ≤ 4 au moins si possible). Aussi ρₖ (pondérée par r) quand elle est disponible.
2. **Proxys** pour n = 5 à 10 :
   - P0 : circuits aléatoires de taille k, dix types non dégénérés, toutes les portes servent ;
   - P1 : P0 réduit à un minimum local (suppression des portes inutiles, fusion des portes qui calculent la même fonction ou sa négation, simplifications locales à deux portes) ; on classe par la taille réduite k′ ;
   - P2 : P1 repondéré pour viser ν plutôt que la loi des descriptions (estimateur au choix de l'expérimentateur, documenté et justifié ; par exemple un estimateur de la multiplicité des descriptions par une marche sur les réécritures locales).
3. **Calibration.** À n = 5 et 6, comparer chaque proxy à la loi exacte, niveau par niveau : écart sur p_0,1, p_0,25, p_z et E[D], et sens du biais.

## Grille

n = 5 à 10 ; k de 2 jusqu'à la saturation observée ŝ(n) (taille où la taille réduite moyenne de P1 cesse de croître, à déclarer) ; au moins 20 000 fonctions par point quand le temps le permet, sinon un intervalle de confiance à 95 % sur chaque proportion. Graines fixées et écrites.

## Règles de décision (figées)

Soit k*(n) le plus petit k où p_0,1(n, k) ≤ ½ sous le proxy retenu, et κ(n) = k*(n)/ŝ(n). Faire de même avec p_z (k*_z, κ_z).

- **Proxy retenu.** Un proxy est retenu si, à n = 5 et 6, |p_proxy − p_exact| ≤ 0,10 sur p_0,1 pour tous les niveaux communs. Sinon, ses nombres sont donnés avec le sens de leur biais seulement. Un biais vers le déséquilibre (attendu pour P0) rend robuste un signal **contre** H et fragile un signal **pour** H.
- **Indication contre H** : κ(n) décroît d'au moins 30 % (relatif) de n = 7 à n = 10, de façon monotone aux incertitudes près, et un ajustement log-log de k*(n) donne une croissance au plus en n³.
- **Indication pour H** : κ(n) ne décroît pas de n = 7 à n = 10 (aux incertitudes près), ou p_0,1 ne descend jamais sous ½ avant ŝ(n) à n = 9 et 10.
- **Sinon : indécis**, en nommant ce qui manque.
- **Critère secondaire de C** (rapporté sans être décisif) : sous le proxy retenu, la part p_0,1 reste-t-elle au-dessus de 0,7 (H confortée), ou descend-elle sous 0,5 en décroissant avec k (H affaiblie) ?
- **Point de rupture 1 de C** : l'écart ρ − ν sur p_0,25 à n = 4, 5, 6 croît-il avec k ?

## Contraintes

Pas de réseau, pas de téléchargement, aucun code tiers. Python 3 standard (numpy n'est pas installé : ne pas l'installer) ou C compilé localement (cc, 12 cœurs). Temps de calcul : trois heures au plus par expérimentateur. Tout programme, toute sortie brute et tout journal restent dans le dossier de l'expérimentateur. Rien n'est extrapolé au-delà des tailles calculées sans la marque `[Inférence]`.
