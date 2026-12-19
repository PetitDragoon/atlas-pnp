# CYC-0067 · Expérience : contrôles arithmétiques des écarts et de la borne à toute longueur

## Ce qui est éprouvé

Trois affirmations chiffrées de la démonstration. Les constructions de sources et les appartenances de classes ne se contrôlent pas par le calcul.

## Commande et pièces

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0067/ecarts.py
```

Script : `laboratoire/07_EXPERIMENTS/CYC-0067/ecarts.py`. Sortie exécutée le 29 novembre 2026 : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0067-ecarts.txt`.

## Résultats

1. **Cas test T(v) = 2^⌈√v⌉, entiers exacts.** Pour n = 5, 8, 16, 40, 100 : ⌈√(n²)⌉ = n et ⌈√(n² + 1)⌉ > n, avec n² ≤ 2^n. Donc U_T(n) = n², comme annoncé.
2. **Suite b_{j+1} = 2^{b_j}, b₁ = 2, entiers exacts.** Pour N = 2, 3, 5, 10, 17, 1000 et 65537, le premier terme au-dessus de N est sous 2^(9N) : la suite rencontre bien ces intervalles. L’intervalle [b_j + 1, (b_j + 1)^c] est vide de termes à partir de j = 3 pour c = 2 et à partir de j = 4 pour c = 5 et c = 20. Une garantie d’écart exponentiel n’entraîne donc pas un écart polynomial.
3. **Borne à toute longueur par dénombrement, (u/log₂(2+u))^(1/3), comparée à 2n − 1.** Aux longueurs 2^20, 2^100 et 2^1000 :

| Ordre de U_T(n) | Position par rapport à la garantie triviale |
|---|---|
| n·√(log n), n·log n | très en dessous |
| n² | en dessous |
| n³ | juste en dessous, d’un facteur logarithmique |
| n⁴, n⁶ | au-dessus, d’un facteur qui croît comme une puissance de n |

La borne à toute longueur n’a de contenu que pour un solveur donnant U_T d’ordre supérieur à n³, soit T(v) = 2^(v^δ) avec δ < 1/3.

## Limites

Le point 2 ne teste que quatre termes de la suite. Le point 3 compare des ordres de grandeur sans les constantes de la démonstration. Aucun contrôle de la variante à devinette bornée ni de l’écart ⌈N^q⌉ sous solveur quasi polynomial.
