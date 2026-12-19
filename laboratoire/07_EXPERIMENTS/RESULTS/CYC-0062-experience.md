# CYC-0062 · Expérience : inversion numérique du temps du solveur

## Ce qui est éprouvé

La table R2 de la démonstration : l’ordre de U_T(n) = max {0} ∪ {1 ≤ v ≤ 2^n : T(v) ≤ 2^n} pour six solveurs, et celui du seuil de la carte, S_T(n) = max {s : (n+s+1)^p ≤ 2^⌊n/4⌋ et T(3s+Bn) ≤ 2^⌊n/4⌋}. L’expérience contrôle l’inversion symbolique. Elle ne dit rien de la preuve du transfert.

## Commande et pièces

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0062/table_seuils.py
```

Script : `laboratoire/07_EXPERIMENTS/CYC-0062/table_seuils.py`. Sortie exécutée le 28 novembre 2026 : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0062-table.txt`. Calcul sur les logarithmes binaires, recherche par doublement puis dichotomie ; les conditions sont monotones en v. Constantes d’essai : A = 1, b = 2, δ = 1/2, k = 2, B = 4, p = 3.

## Résultats pour la définition de la démonstration

| T(V) | Longueurs | Rapport de U_T(n) à l’ordre annoncé |
|---|---|---|
| V^b·2^(A·V/√log V) | 2^8 à 2^24 | 1,008 · 1,068 · 1,063 · 1,054 · 1,048 (ordre n·√(log n)/A) |
| 2^(V/log V) | 2^8 à 2^24 | 1,440 · 1,333 · 1,272 · 1,231 · 1,202 (ordre n·log n) |
| 2^(V^δ), δ = 1/2 | 2^8 à 2^24 | 1,000 à chaque longueur (ordre n²) |
| 2^((log V)²) | 64 à 4096 | log₂ U_T = √n exactement |
| V² | 64 à 4096 | log₂ U_T = n/2 exactement |
| 2^V | 2^8 à 2^24 | U_T = n exactement |

Les six ordres annoncés sont retrouvés. Les deux premiers rapports restent bornés et décroissent lentement vers une constante, comme le prévoit l’encadrement de la démonstration (log v ∼ log n).

## Observation sur la variante de la carte

Avec le budget 2^⌊n/4⌋ et le coût additif B·n de la carte, le solveur de référence ne donne aucun seuil avant n ≈ 2^254 : il faut √(log₂(Bn)) > 4·A·B pour que T(Bn) passe sous le budget. À n = 2^260 le rapport à n·√(log n) vaut 0,0010 et il atteint 0,039 à n = 2^900. Cette variante est donc vide à toute longueur concrète pour les constantes d’essai. La démonstration retenue évite ce défaut en absorbant le coût additif par le champ de parité, ce que confirme U_T ≥ n à toute longueur.

## Limites

- Constantes d’essai arbitraires ; les constantes réelles d, K, a de la démonstration ne sont pas calculées.
- Arithmétique flottante sur les logarithmes : les égalités « exactes » sont exactes aux longueurs testées, pas démontrées.
- Aucun contrôle des exemples limites à exposant irrégulier.
