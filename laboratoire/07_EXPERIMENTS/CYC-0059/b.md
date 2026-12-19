# Rapport B scellé · CYC-0059 · 28 novembre 2026

Un état de poids huit et de désaccord 4 impose **exactement quatre pas** pour descendre, même en autorisant toutes les hausses. Son **plus petit maximum de D** sur un chemin de descente vaut **6**. Le même chemin atteint les deux optima. Une règle qui sonde au plus trois pas échoue ici, de même qu’une règle qui autorise un nombre arbitraire de pas sans hausse. La descente universelle avec détours arbitraires reste ouverte.

## Orientation complète et sortie

L’entier hexadécimal ci-dessous contient les 256 bits dans la numérotation de `reseau(4)`. Le coefficient de (2^e) vaut 1 si la liaison (e) va de A vers B.

    563336acacc6cc95635335c9cca3caa5663656a5acc3cc99536535c5ccc3ccc9

Les 128 sites satisfont les quotas. Le bit 0 vaut 1. La verticale de position (i) à l’interface (k) porte l’indice (64k+4i+3). Voici les quatre retournements dans l’ordre orienté de l’état courant. La dernière colonne compte tous les supports dirigés dans l’état de la ligne, après réévaluation du catalogue complet.

| Pas | Cycle inversé pour atteindre la ligne | Masques décimaux | D | Supports dirigés |
|---|---|---|---:|---:|
| 0 | — | 751, 751, 1006, 1006 | 4 | 112 |
| 1 | 80, 147, 144, 162, 163, 82 | 751, 751, 766, 1006 | 6 | 108 |
| 2 | 64, 131, 128, 146, 147, 66 | 751, 751, 751, 1006 | 4 | 108 |
| 3 | 211, 210, 224, 227, 165, 166, 148, 149 | 751, 751, 751, 766 | 4 | 111 |
| 4 | 195, 194, 208, 211, 144, 146 | 751, 751, 751, 751 | 0 | 109 |

Les quatre masques initiaux ont huit bits. Sur un état complet, la conservation du flux sur une couche impose l’égalité des poids aux deux interfaces qui la bordent. Deux masques différents de même poids diffèrent donc d’au moins deux bits. Un quadruplet cyclique non constant a au moins deux jonctions inégales, donc (D\ge4). La seule valeur strictement inférieure à 4 est ainsi 0.

## Certificat de barrière

Pour un quadruplet de masques (I), poser (s(I)=(I_1\oplus I_0,I_2\oplus I_0,I_3\oplus I_0)). Le désaccord ne dépend que de cette signature. Un retournement de projection verticale (T) ajoute par XOR la signature (s(T)), indépendante du sens et des flèches horizontales. On énumère tous les cycles simples du graphe sans la liaison 0, de longueur au plus huit. Au quadruplet initial, **123 supports donnent 4, 160 donnent 6, 540 donnent 8, 16 donnent 10 et 64 donnent 12** en ignorant l’orientation. Les 123 de la première classe ont tous une signature nulle. Par conséquent tout chemin assujetti à (D\le4) conserve par récurrence la signature de départ, y compris après modification simultanée de plusieurs interfaces ou des flèches horizontales. La valeur de (D) étant toujours paire, toute sortie monte au moins à 6. Le premier retournement du chemin réalise ce maximum.

## Certificat de distance

L’énumération donne l’ensemble (S) de 289 signatures possibles de retournements, zéro compris, et (U=\{a\oplus b:a,b\in S\}) de cardinal 38 009. Pour la signature initiale (s=(0,257,257)), on vérifie que (s\oplus a\notin U) pour tout (a\in S). Comme zéro appartient à (S), cette seule disjonction exclut aussi un ou deux pas. Cette obstruction traite toute succession de trois mouvements, en autorisant même les supports non dirigés. Quatre pas suffisent d’après le tableau.

## Reproduction

Depuis la racine du projet, enregistrer le bloc ci-dessous dans un fichier temporaire puis l’exécuter avec `python3 -B`. La recherche en profondeur part du plus petit sommet du cycle, garde les sommets distincts et retient un seul des deux sens via les indices des arêtes extrêmes. L’état a été construit en imposant les verticales et l’orientation nécessaire aux quatre pas, puis en prolongeant les bits libres par le flot du projet. Le contrôle ci-dessous se suffit du témoin final.

```python
from collections import Counter
from pathlib import Path
import sys

sys.path.insert(0, str(Path.cwd() / "experiences"))
from essai_glace import verifier_orientation
from glace_cycles_reference import retourner
from reseau_glace import reseau

sites, aretes = reseau(4)
adj = [[] for site in sites]
for e, (u, v) in enumerate(aretes):
    if e:
        adj[u].append((v, e))
        adj[v].append((u, e))

def cycles(racine, u, chemin, vus):
    for v, e in adj[u]:
        if v == racine and len(chemin) >= 3 and chemin[0] < e:
            yield (*chemin, e)
        elif v > racine and v not in vus and len(chemin) < 7:
            yield from cycles(racine, v, (*chemin, e), vus | {v})

def projection(cycle):
    t = [0] * 4
    for e in cycle:
        if e % 4 == 3:
            t[e // 64] ^= 1 << (e // 4 % 16)
    return tuple(t)

def signature(t):
    return sum((t[k] ^ t[0]) << (16 * (k - 1)) for k in range(1, 4))

def desaccord(t):
    return sum((a ^ b).bit_count() for a, b in zip(t, t[1:] + t[:1]))

def dirige(c, bits):
    queues = [aretes[e][1 - bits[e]] for e in c]
    tetes = [aretes[e][bits[e]] for e in c]
    return tetes == queues[1:] + queues[:1]

catalogue = [c for u in range(128) for c in cycles(u, u, (), {u})]
assert len(catalogue) == len({frozenset(c) for c in catalogue}) == 903
tours = [projection(c) for c in catalogue]
initial = (751, 751, 1006, 1006)
def apres(t):
    return desaccord(tuple(a ^ b for a, b in zip(t, initial)))
assert Counter(map(apres, tours)) == {4: 123, 6: 160, 8: 540, 10: 16, 12: 64}
assert all(signature(t) == 0 for t in tours if apres(t) <= 4)
s = {signature(t) for t in tours}
u = {a ^ b for a in s for b in s}
assert (len(s), len(u)) == (289, 38009) and 0 in s
assert all((signature(initial) ^ a) not in u for a in s)

mot = int("563336acacc6cc95635335c9cca3caa5663656a5acc3cc99536535c5ccc3ccc9", 16)
bits = [(mot >> e) & 1 for e in range(256)]
chemin = [
    [80, 147, 144, 162, 163, 82],
    [64, 131, 128, 146, 147, 66],
    [211, 210, 224, 227, 165, 166, 148, 149],
    [195, 194, 208, 211, 144, 146],
]
for j in range(5):
    verifier_orientation(128, aretes, {0: 1}, bits)
    t = tuple(sum(bits[64*k + 4*i + 3] << i for i in range(16)) for k in range(4))
    assert j != 0 or t == initial
    assert all(a.bit_count() == 8 for a in t)
    assert desaccord(t) == [4, 6, 4, 4, 0][j]
    actifs = [c for c in catalogue if dirige(c, bits) or dirige(c[::-1], bits)]
    assert len(actifs) == [112, 108, 108, 111, 109][j]
    if j < 4:
        assert any(set(c) == set(chemin[j]) for c in actifs)
        retourner(aretes, bits, chemin[j])
print("Barrière 6 et distance 4 confirmées.")
```
