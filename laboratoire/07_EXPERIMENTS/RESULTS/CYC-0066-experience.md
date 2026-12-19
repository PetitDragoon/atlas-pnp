# CYC-0066 · Expérience : contrôle des deux tables de pertes

## Ce qui est éprouvé

Deux affirmations quantitatives de la démonstration. Le reste du cycle porte sur des appartenances de classes, que le calcul ne peut pas contrôler.

1. **Descente dans E avec perte.** Pour T(v) = 2^((log₂ v)^k), après bourrage de n à m = n^k, la borne lue à la longueur m a pour logarithme m^(1/k²).
2. **Témoins faciles avec perte s ↦ s^p.** Le seuil transmis est la racine p-ième du budget ; pour le budget du manuscrit, tout p > 1 le fait tomber sous la garantie triviale 2n − 1.

## Commande et pièces

```sh
python3 -B laboratoire/07_EXPERIMENTS/CYC-0066/pertes.py
```

Script : `laboratoire/07_EXPERIMENTS/CYC-0066/pertes.py`. Sortie exécutée le 29 novembre 2026 : `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0066-pertes.txt`.

## Résultats

- **Point 1, arithmétique entière exacte.** Pour k = 2 et k = 3, et h = 2, 3, 5, 8, avec n = h^k et m = n^k : le plus grand exposant e tel que e^k ≤ n vaut h, soit m^(1/k²), dans les huit cas.
- **Point 2, comparaison de logarithmes** aux longueurs 2^20, 2^100 et 2^1000 :

| Budget | p = 1 | p = 1,25 | p = 2 | p = 3 |
|---|---|---|---|---|
| n·√(log n) | au-dessus du trivial | en dessous | en dessous | en dessous |
| n·log n | au-dessus | en dessous | en dessous | en dessous |
| n³ (δ = 1/3) | au-dessus | au-dessus | au-dessus | égal à n, donc en dessous de 2n − 1 |
| n^(3/2) (δ = 2/3) | au-dessus | au-dessus | en dessous | en dessous |

Le seuil reste superlinéaire exactement quand δ·p < 1, comme l’annonce la démonstration ; au bord δ·p = 1 il vaut n.

## Limites

Le point 2 suppose une perte de la forme s^p, que la démonstration donne comme hypothèse illustrative : aucun exposant p n’est établi par une source. Le point 1 ne contrôle que l’inversion, pas l’appartenance à E du langage bourré.
