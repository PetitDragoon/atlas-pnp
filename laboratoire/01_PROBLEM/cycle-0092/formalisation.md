# CYC-0092 · Portée des deux déclarations Lean

## Questions et réponses

**Que garantit 470 pour un circuit donné ?** Sur un graphe à `m=qp` sommets, sa conclusion est une inégalité finie entre une puissance entière et le nombre de portes, augmenté de `2T+3`. Elle s’applique à chaque circuit correct qui satisfait le budget.

**Que faut-il ajouter à 477 pour traiter toutes les grandes tailles ?** Son type suppose les deux entiers `q` et `p` déjà donnés. Le choix du premier pour chaque taille cible, la projection entre seuils et les estimations de croissance figurent dans la démonstration du cycle.

## Déclarations contrôlées

Lecture statique au commit `7a4fb02900ae5e5231d457ccf053708516c4a6b6`. Les empreintes SHA-256 recalculées des unités 470 et 477 coïncident avec les deux valeurs de [l’expérience](../../07_EXPERIMENTS/CYC-0092/experience.md).

| Unité | Hypothèses et conclusion du type |
|---|---|
| [L-clb-470](https://github.com/open-goat/pequalnp-proofs/blob/7a4fb02900ae5e5231d457ccf053708516c4a6b6/lean/PEqualNP/Outside/L_clb_470.lean#L2838) | Pour tout circuit et tous entiers naturels `q,p,r,ℓ,c,T`, le type exige `p` premier, `q≤p`, `ℓ≥2`, `ℓ(ℓ−1)≤c`, `2c(rH+3)≤r(r−1)` et `2^(T+2)≤p²`, avec `H=⌊log₂ (qp)⌋+1`. Sous les hypothèses de portes, de budget et de correction sur chaque vecteur de `b(m)=m(m−1)/2` bits, il donne `B^ℓ≤C.size+2T+3`, où `B=⌊q/[4rℓ⁴(⌊log₂ q⌋+1)²]⌋`. Le prédicat porte sur un ensemble d’exactement `r` sommets et lit le bit `j(j−1)/2+i` pour `i<j`. |
| [L-clb-477](https://github.com/open-goat/pequalnp-proofs/blob/7a4fb02900ae5e5231d457ccf053708516c4a6b6/lean/PEqualNP/Outside/L_clb_477.lean#L83) | Pour `d≥2,g≥1`, sous `g⁶d⁷(e+1)⁹≤2^e`, `36≤g(de+2)`, `⌊log₂ q⌋=e`, `p` premier, `⌊log₂ p⌋=(d−1)e` et `q≤p`, le type certifie les six hypothèses numériques de 470 pour le réglage entier publié et donne `b(m)^g+2T+3<B^ℓ`. La composition avec 470 donne strictement `C.size>b(m)^g`. Le seuil `r=2ℓ(ℓ−1)(de+2)+2` dépend de `g` par `ℓ`. |

`FanInTwo` restreint les opérations à ET, OU et NON et leurs listes de fils à deux éléments au plus. Sur cette base, seul NON envoie la liste `[true]` sur faux, même si le nombre réel de fils de la porte vaut zéro ou deux. Le filtre de 470 compte donc exactement les NON, y compris ceux dont la sortie est inutilisée. La taille est la longueur de la liste des portes. ET et OU vides donnent 1 et 0, unaires ils recopient le fil. NON utilise le premier fil ou renvoie 1 si la liste est vide. Un fil indisponible vaut 0. La preuve sur papier normalise ces cas par propagation des constantes et recâblage pour les fonctions non constantes du cycle, sans augmenter taille ni budget. [Définitions du circuit](https://github.com/open-goat/pequalnp-proofs/blob/7a4fb02900ae5e5231d457ccf053708516c4a6b6/lean/PEqualNP/Defs/CircuitLowerBounds.lean) · [Définition de FanInTwo](https://github.com/open-goat/pequalnp-proofs/blob/7a4fb02900ae5e5231d457ccf053708516c4a6b6/lean/PEqualNP/Defs/MetaComplexity.lean)

## Déductions de la démonstration figée

- **Projection.** Pour `2≤r≤m`, `r≤k` et `m+k−r≤v`, les `k−r` sommets joints puis les isolés donnent une substitution par fils et constantes. Tout circuit cible se restreint en un circuit source, donc `S(v,k,T)≥S(m,r,T)` au même budget. La description des arêtes occupe `O(v²)` emplacements.
- **Quantificateurs.** Le réglage de 477 fournit une puissance prescrite à un seuil qui en dépend. Fixer `g=1` et choisir un premier pour chaque `e`, puis revenir à 470, donne une même famille dont la taille est au moins `2^(Ω_d(e²))` sur les longueurs témoins. Pour atteindre chaque grand `v`, le manuscrit choisit d’abord `v`, puis un premier par le postulat de Bertrand. Avec `d=3`, on obtient `v/32<m≤v/2` et un budget au moins égal à `⌊(5/4)log₂ v⌋`. Le régime mobile utilise un autre choix, `q=⌈log₂ v⌉⁸`, et donne `v/4<m≤v/2`. Cela couvre toutes les longueurs d’entrée de la forme `b(v)` pour `v` assez grand.
- **Portée du contrôle.** Les exposants aux deux seuils de Kardeş, la perte additive `16log₂ log₂ v+O(1)` et l’argument de diagonalisation à partir d’A-363 sont des déductions sur papier. Les essais finis contrôlent des verdicts et de l’arithmétique. Le cycle n’a recompilé aucune des deux unités externes et ne dispose pas d’une preuve Lean de ces transferts asymptotiques. La lecture des types et des définitions concorde avec le [manuscrit déposé](../../05_PROOFS/DRAFTS/CYC-0092.md).
