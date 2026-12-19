# CYC-0073 · Expérience : la réduction appliquée à cinq petites formules

## Ce qui est éprouvé

Le cœur de la réduction de #3-SAT au comptage sur le cercle : le nombre Z(ℓ) de mots du cercle, quand les copies d’une même variable sont écartées de ℓ pas, s’écrit Σ c_μ μ^ℓ, et sa valeur extrapolée en ℓ = 0 est le nombre de modèles de la formule. L’expérience suit la construction décrite dans la pièce de littérature ; elle ne contrôle pas d’éventuelles variantes de la démonstration.

## Méthode

- **Construction.** Groupes x₁, u₁, v₁, x₂, u₂, v₂, … sur le cercle ; une position par occurrence ; ℓ pas entre copies successives d’une même variable, un pas entre groupes ; les clauses de la formule lisent une copie par littéral ; (¬u ∨ ¬u ∨ ¬u) et (v ∨ v ∨ v) sur les trois copies de chaque u et de chaque v.
- **Comptage exact.** Z(ℓ) par programmation dynamique le long du cercle, en entiers exacts, pour ℓ de 1 au degré de la récurrence.
- **Extrapolation exacte.** Les produits de s valeurs propres de la matrice de transfert sont de la forme ±φ^e·ω^j avec |e| ≤ s, où s est le nombre d’écarts internes. Ils sont racines du polynôme entier P(X) = (X⁶ − 1)·Π_{e=1..s}(X¹² − L_{6e}·X⁶ + 1), où L désigne les nombres de Lucas, de terme constant −1. La récurrence donne Z(0) = Σ_{i≥1} p_i·Z(i), sans aucun calcul flottant.

## Commande et pièces

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0073/interpolation.py
```

Script : `laboratoire/07_EXPERIMENTS/CYC-0073/interpolation.py`. Sortie exécutée le 29 novembre 2026 : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0073-interpolation.txt`.

## Résultats

| Formule | Écarts internes | Degré | Cercles | Z(1), Z(2), Z(3) | Z(0) extrapolé | Modèles |
|---|---|---|---|---|---|---|
| x ∨ x ∨ x | 6 | 78 | 9 à 471 positions | 78, 1048, 13335 | 1 | 1 |
| x ∨ ¬x ∨ x | 6 | 78 | 9 à 471 | 61, 983, 15240 | 2 | 2 |
| x₁ ∨ x₂ ∨ x₂ | 9 | 114 | 15 à 1032 | 1282, 64806, 3033298 | 3 | 3 |
| x₁ ∨ ¬x₂ ∨ ¬x₂ | 9 | 114 | 15 à 1032 | 1261, 64726, 3016369 | 3 | 3 |
| (x ∨ x ∨ x) ∧ (¬x ∨ ¬x ∨ ¬x) | 9 | 114 | 12 à 1029 | 324, 17186, 770370 | 0 | 0 |

L’accord est exact dans les cinq cas. La formule insatisfaisable donne zéro en ℓ = 0 alors que chaque cercle réel a des centaines de mots, comme le prévoit CYC-0037.

Contrôles préalables de la direction : le polynôme caractéristique de la matrice de transfert est (X² − X − 1)(X² + X + 1) ; trace(Uⁿ) redonne 10, 20, 28, 78, 122 mots du cercle sans clause pour n = 5, 6, 7, 9, 10, comme l’énumération.

## Limites

- Cinq formules, à une ou deux variables et une ou deux clauses. Ce n’est pas une preuve.
- Le polynôme P contient toutes les racines possibles ; il n’est pas minimal. Le degré réellement nécessaire, 12s + 6, est linéaire en s, plus petit que la borne en s³ de la littérature.
- L’expérience ne teste ni la taille de l’arithmétique dans une réduction générale, ni la frontière entre câblages faciles et difficiles.
