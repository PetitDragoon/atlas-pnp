# Recompte préalable indépendant à quatre entrées, 28 novembre 2026

Au rayon M=4, le degré brut d=1 contribue −72 et le degré brut d=5 contribue +480 à Δ. Ces deux contributions valent aussi pour les seules sources sans aucun contrôle. La couche entière compte 10 624 fonctions, dont 9 344 à zéro contrôle et 1 280 à exactement un contrôle. K₂ est vide. Aux deux degrés concernés, l'unique différence d'effectifs est l'existence au degré 5 de 96 sources à un contrôle et de poids nul.

À triple fixé I={1,2,3}, d_I(F) est le nombre de mintermes a qui conduisent exactement de M à M+1 ; il précède toute annulation. Les octets u et v sont les deux sections de F sur le quatrième indice. Le poids w_I(F)=[(−1)^|u|+(−1)^|v|]/2 est celui de CYC-0031. Pour une population invariante par les changements de polarité des pivots et une strate d de cette population, la contribution à Δ est d Σ_F w_I(F) / 8 ; sa contribution à Δ/V_M a pour dénominateur supplémentaire V_M. La colonne dΣw dénombre les huit mintermes, la dernière est le numérateur signé par minterme. L'égalité est testée pour chaque étiquette et chaque triple. Les quantités par degré décrivent les incidences brutes, sans appariement. Une attribution après appariement devrait être justifiée séparément.

À M=4, V₄=13 624. La somme sur les degrés de la couche entière vaut 1 312, dont 1 296 viennent des sources sans contrôle et 16 des sources à un contrôle. Le quotient total 1 312/13 624=164/1703 recoupe CYC-0027. Les deux contributions ciblées sont donc −72/13 624 et +480/13 624 pour Δ/V₄.

À M=3, V₃=3 000, hors M≥n. Les nombres −72 et +480 apparaissent aussi à ce rayon sous **deux conventions différentes**, Σw au degré 2 et dΣw au degré 5. Avec la convention homogène dΣw/8, les deux valeurs sont −18 et +60 sur la couche entière. Il s'agit d'un contrôle de normalisation.

Sources utilisées : `laboratoire/07_EXPERIMENTS/orientations_tailles_adjacentes.py` (énumération des coûts exacts jusqu'à 5), `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-orientations.txt`, `laboratoire/07_EXPERIMENTS/RESULTS/CYC-0027-classes.txt` et `laboratoire/05_PROOFS/DRAFTS/CYC-0031.md` (poids). Commande : `python3 -B /private/tmp/pnp-reperes34.py`. Les deux filtres « moins2 » et « K2 » désignent respectivement moins de deux contrôles, et au moins deux sur la couche exacte.

Rayon 3, V_M=3000.
| Source | d | w=+1 | w=0 | w=−1 | Σw | dΣw | dΣw/8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| tout | 0 | 234 | 0 | 48 | 186 | 0 | 0 |
| tout | 1 | 96 | 0 | 16 | 80 | 80 | 10 |
| tout | 2 | 216 | 0 | 288 | -72 | -144 | -18 |
| tout | 3 | 192 | 544 | 0 | 192 | 576 | 72 |
| tout | 4 | 312 | 192 | 48 | 264 | 1056 | 132 |
| tout | 5 | 96 | 96 | 0 | 96 | 480 | 60 |
| tout | 6 | 48 | 0 | 0 | 48 | 288 | 36 |
| tout | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| tout | 8 | 48 | 0 | 0 | 48 | 384 | 48 |
| 0 | 0 | 154 | 0 | 48 | 106 | 0 | 0 |
| 0 | 1 | 0 | 0 | 16 | -16 | -16 | -2 |
| 0 | 2 | 120 | 0 | 48 | 72 | 144 | 18 |
| 0 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 4 | 312 | 0 | 48 | 264 | 1056 | 132 |
| 0 | 5 | 96 | 96 | 0 | 96 | 480 | 60 |
| 0 | 6 | 48 | 0 | 0 | 48 | 288 | 36 |
| 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 8 | 48 | 0 | 0 | 48 | 384 | 48 |
| 1 | 0 | 80 | 0 | 0 | 80 | 0 | 0 |
| 1 | 1 | 96 | 0 | 0 | 96 | 96 | 12 |
| 1 | 2 | 48 | 0 | 192 | -144 | -288 | -36 |
| 1 | 3 | 192 | 320 | 0 | 192 | 576 | 72 |
| 1 | 4 | 0 | 192 | 0 | 0 | 0 | 0 |
| 1 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 2 | 48 | 0 | 48 | 0 | 0 | 0 |
| K2 | 3 | 0 | 224 | 0 | 0 | 0 | 0 |
| K2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| moins2 | 0 | 234 | 0 | 48 | 186 | 0 | 0 |
| moins2 | 1 | 96 | 0 | 16 | 80 | 80 | 10 |
| moins2 | 2 | 168 | 0 | 240 | -72 | -144 | -18 |
| moins2 | 3 | 192 | 320 | 0 | 192 | 576 | 72 |
| moins2 | 4 | 312 | 192 | 48 | 264 | 1056 | 132 |
| moins2 | 5 | 96 | 96 | 0 | 96 | 480 | 60 |
| moins2 | 6 | 48 | 0 | 0 | 48 | 288 | 36 |
| moins2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| moins2 | 8 | 48 | 0 | 0 | 48 | 384 | 48 |

Rayon 4, V_M=13624.
| Source | d | w=+1 | w=0 | w=−1 | Σw | dΣw | dΣw/8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| tout | 0 | 272 | 0 | 112 | 160 | 0 | 0 |
| tout | 1 | 96 | 96 | 672 | -576 | -576 | -72 |
| tout | 2 | 976 | 192 | 1104 | -128 | -256 | -32 |
| tout | 3 | 288 | 1152 | 96 | 192 | 576 | 72 |
| tout | 4 | 1104 | 1920 | 96 | 1008 | 4032 | 504 |
| tout | 5 | 768 | 864 | 0 | 768 | 3840 | 480 |
| tout | 6 | 288 | 384 | 0 | 288 | 1728 | 216 |
| tout | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| tout | 8 | 144 | 0 | 0 | 144 | 1152 | 144 |
| 0 | 0 | 256 | 0 | 112 | 144 | 0 | 0 |
| 0 | 1 | 96 | 96 | 672 | -576 | -576 | -72 |
| 0 | 2 | 960 | 192 | 816 | 144 | 288 | 36 |
| 0 | 3 | 192 | 768 | 96 | 96 | 288 | 36 |
| 0 | 4 | 1008 | 1632 | 96 | 912 | 3648 | 456 |
| 0 | 5 | 768 | 768 | 0 | 768 | 3840 | 480 |
| 0 | 6 | 288 | 384 | 0 | 288 | 1728 | 216 |
| 0 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 0 | 8 | 144 | 0 | 0 | 144 | 1152 | 144 |
| 1 | 0 | 16 | 0 | 0 | 16 | 0 | 0 |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 2 | 16 | 0 | 288 | -272 | -544 | -68 |
| 1 | 3 | 96 | 384 | 0 | 96 | 288 | 36 |
| 1 | 4 | 96 | 288 | 0 | 96 | 384 | 48 |
| 1 | 5 | 0 | 96 | 0 | 0 | 0 | 0 |
| 1 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| K2 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| moins2 | 0 | 272 | 0 | 112 | 160 | 0 | 0 |
| moins2 | 1 | 96 | 96 | 672 | -576 | -576 | -72 |
| moins2 | 2 | 976 | 192 | 1104 | -128 | -256 | -32 |
| moins2 | 3 | 288 | 1152 | 96 | 192 | 576 | 72 |
| moins2 | 4 | 1104 | 1920 | 96 | 1008 | 4032 | 504 |
| moins2 | 5 | 768 | 864 | 0 | 768 | 3840 | 480 |
| moins2 | 6 | 288 | 384 | 0 | 288 | 1728 | 216 |
| moins2 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |
| moins2 | 8 | 144 | 0 | 0 | 144 | 1152 | 144 |


## Code de reproduction

```python
"""Recompte sur les tables distinctes, à partir des coûts de CYC-0027."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

PROJECT = Path('/local/Desktop/PNP')
sys.path.insert(0, str(PROJECT / 'laboratoire/07_EXPERIMENTS'))
from orientations_tailles_adjacentes import couts_quatre_entrees

def nb_controles(f):
    count = 0
    for i in range(4):
        hi = sum(1 << x for x in range(16) if (x >> i) & 1)
        count += any((f & m) in (m, 0) for m in (hi, 65535 ^ hi))
    return count

def calcul(couts, M, I):
    pts = [[x for x in range(16)
            if tuple((x >> i) & 1 for i in I) == tuple((a >> j) & 1 for j in range(3))]
           for a in range(8)]
    flips = [sum(1 << x for x in paire) for paire in pts]
    z = next(i for i in range(4) if i not in I)
    section = sum(1 << x for x in range(16) if not ((x >> z) & 1))
    c, fixed = Counter(), Counter()
    for f, s in couts.items():
        if s != M:
            continue
        pair = tuple((-1)**((f & m).bit_count()) for m in (section, 65535 ^ section))
        w = sum(pair) // 2
        adj = [a for a,m in enumerate(flips) if couts.get(f ^ m) == M + 1]
        d = len(adj)
        b = nb_controles(f)
        for g in ('tout', b, 'moins2' if b < 2 else 'K2'):
            c[g,d,w] += 1
            for a in adj:
                fixed[g,d,a] += w
    for g in ('tout',0,1,'K2','moins2'):
        for d in range(9):
            A = c[g,d,1] - c[g,d,-1]
            for a in range(8):
                assert 8 * fixed[g,d,a] == d * A, (M,I,g,d,a)
    return c

def main():
    couts = couts_quatre_entrees()
    for M in (3,4):
        c = calcul(couts, M, (0,1,2))
        for I in combinations(range(4),3):
            assert c == calcul(couts, M, I)
        print(f'Rayon {M}, V_M={sum(s <= M for s in couts.values())}.')
        print('| Source | d | w=+1 | w=0 | w=−1 | Σw | dΣw | dΣw/8 |')
        print('|---|---:|---:|---:|---:|---:|---:|---:|')
        for g in ('tout',0,1,'K2','moins2'):
            for d in range(9):
                p,z,m = (c[g,d,w] for w in (1,0,-1))
                A = p-m
                print(f'| {g} | {d} | {p} | {z} | {m} | {A} | {d*A} | {Fraction(d*A,8)} |')
        print()
    assert sum(s <= 4 for s in couts.values()) == 13624

if __name__ == '__main__':
    main()
```
