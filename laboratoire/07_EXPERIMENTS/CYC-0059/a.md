# Rapport A scellé · CYC-0059 · 28 novembre 2026

Un état de poids huit et de désaccord 4 exige une hausse avant toute baisse. Sa distance au désaccord nul vaut exactement **quatre** si toute hausse est permise. La plus petite hauteur nécessaire vaut **six**. À cette hauteur la distance vaut **sept**. Les deux arrivées appartiennent à la famille déjà rattachée à P par CYC-0056.

## Témoin et mécanisme

Avec la numérotation de `reseau(4)`, le bit de rang e de l'entier suivant code la liaison e. L'écriture va du bit fort au bit faible.

```text
6a636663c6caacac53533535999c999c36363636acaccaca35355353c9c9c9c9
```

La lecture vaut 1. Les 128 sites ont chacun deux bits 1. Les quatre masques sont, dans l'ordre, 00ff, 00ff, 00ff, 40bf. Une verticale a quitté la colonne 6 pour la colonne 14 dans la quatrième interface. Pour réduire le désaccord il faut ramener les quatre interfaces à un même masque. En effet, une liste cyclique non constante change au moins deux fois, et deux masques distincts de même poids sont distants d'au moins deux.

Aucun des 903 supports, même en ignorant son orientation, ne permet de corriger seul ce défaut vertical. Parmi les supports, 167 préserveraient le désaccord, mais **aucun des 167 n'est dirigé dans l'orientation complète**. Les 56 pas légaux portent le désaccord à 6 (deux pas), 8 (46 pas), 10 (deux pas) ou 12 (six pas). Le plateau atteignable sous le plafond 4 est donc réduit au témoin.

Le chemin le plus court retire d’abord une verticale à chaque interface au moyen d'un octogone. Un octogone horizontal prépare ensuite l'hexagone qui aligne les interfaces 0, 2 et 3. Le dernier octogone aligne la quatrième interface et rétablit le poids huit. Les étiquettes de chaque ligne suivent le tour du cycle.

| Pas | Liaisons | Masques après le pas | D |
|---|---|---|---:|
| 1 | 9 11 250 251 138 139 69 71 | 00fb 00fd 00fb 00bf | 8 |
| 2 | 200 250 248 234 232 218 216 202 | 00fb 00fd 00fb 00bf | 8 |
| 3 | 154 152 219 216 202 203 | 00fb 00fd 00fb 00fb | 4 |
| 4 | 9 11 200 203 136 139 69 71 | 00ff 00ff 00ff 00ff | 0 |

Un autre chemin minimise la hauteur. La deuxième et la cinquième inversions préparent les flèches horizontales. Le sixième pas rétablit le désaccord initial avec une autre orientation et le septième l'annule.

| Pas | Liaisons | D après le pas |
|---|---|---:|
| 1 | 25 27 213 214 39 38 | 6 |
| 2 | 9 8 26 25 20 22 | 6 |
| 3 | 8 75 72 139 138 251 250 11 | 6 |
| 4 | 41 43 229 231 164 167 100 103 | 6 |
| 5 | 200 250 248 234 232 218 216 202 | 6 |
| 6 | 24 42 43 218 216 27 | 4 |
| 7 | 24 91 88 155 154 203 202 27 | 0 |

Le masque commun d'arrivée vaut 02bb au poids sept. Comparer les deux minima montre que limiter la hausse à la plus petite valeur possible allonge de trois mouvements le premier trajet de baisse. La construction donne un obstacle à toute stratégie monotone et à toute borne uniforme de trois pas pour obtenir une baisse avec détours libres. Elle laisse ouverte la descente à partir des autres orientations.

## Certificat rejouable

La recherche du témoin a fixé successivement six quadruplets de masques de poids huit et demandé à CaDiCaL une orientation où aucun cycle de variation négative ou nulle ne soit dirigé. Le sixième a fourni le témoin. Le rejeu ci-dessous est autonome à partir du générateur du réseau et de la bibliothèque standard Python. Il parcourt les 903 supports à chaque sommet. Pour exclure les chemins d'au plus trois pas, il compare les quatre masques à leur rotation d'un étage par XOR. Cette différence vaut zéro exactement pour une arrivée uniforme. Le XOR d'un support prédit son effet sur la différence indépendamment de la directivité. Avec un dernier pas disponible, on peut ainsi écarter tout état dont la différence ne figure pas dans les différences de supports. Les distances minimales sous plafond 6 se vérifient par une recherche en largeur sans cette optimisation.

```python
from collections import Counter
from experiences.reseau_glace import reseau

sites, edges = reseau(4)
start = int('6a636663c6caacac53533535999c999c36363636acaccaca35355353c9c9c9c9', 16)
assert start & 1
assert all(sum((start >> e) & 1 for e, ends in enumerate(edges) if u in ends) == 2
           for u in range(len(sites)))

adj = [[] for _ in sites]
for e, (a, b) in enumerate(edges):
    if e != 0:
        adj[a].append((b, e))
        adj[b].append((a, e))
cycles = []

def visit(root, u, path, es):
    for v, e in adj[u]:
        if v == root and len(es) >= 5 and path[1] < u:
            cycles.append(tuple(es + [e]))
        if v > root and v not in path and len(es) < 7:
            visit(root, v, path + [v], es + [e])

for u in range(len(sites)):
    visit(u, u, [u], [])
assert Counter(map(len, cycles)) == {6: 250, 8: 653}

def mask(es):
    return sum(1 << e for e in es)

def vertical(bits):
    return sum(((bits >> (4 * j + 3)) & 1) << j for j in range(64))

def diff(i):
    return i ^ ((i >> 16) | ((i & 65535) << 48))

moves = []
for c in cycles:
    t, a = mask(c), mask(c[::2])
    moves.append((t, a, t ^ a, diff(vertical(t))))
initial = diff(vertical(start))
assert initial.bit_count() == 4

def successors(s, h):
    for t, a, b, change in moves:
        if s & t in (a, b):
            yield s ^ t, h ^ change

counts = Counter(h.bit_count() for _, h in successors(start, initial))
assert counts == {6: 2, 8: 46, 10: 2, 12: 6}
assert Counter((initial ^ change).bit_count() for _, _, _, change in moves) == {
    4: 167, 6: 88, 8: 572, 10: 8, 12: 68}

changes = {change for _, _, _, change in moves}
def short(s, h, budget):
    if h == 0:
        return True
    if budget == 0 or (budget == 1 and h not in changes):
        return False
    return any(short(t, k, budget - 1) for t, k in successors(s, h))

assert not short(start, initial, 3)
front = {start: initial}
seen = {start}
for size in (2, 6, 14, 40, 141, 562):
    front = {t: k for s, h in front.items() for t, k in successors(s, h)
             if k.bit_count() <= 6 and t not in seen}
    assert len(front) == size and 0 not in front.values()
    seen.update(front)

fast = [(9,11,250,251,138,139,69,71), (200,250,248,234,232,218,216,202),
        (154,152,219,216,202,203), (9,11,200,203,136,139,69,71)]
low = [(25,27,213,214,39,38), (9,8,26,25,20,22), (8,75,72,139,138,251,250,11),
       (41,43,229,231,164,167,100,103), (200,250,248,234,232,218,216,202),
       (24,42,43,218,216,27), (24,91,88,155,154,203,202,27)]
for sequence, profile, target in [(fast, [8,8,4,0], 0xff), (low, [6,6,6,6,6,4,0], 0x2bb)]:
    s, h = start, initial
    for c, value in zip(sequence, profile, strict=True):
        t, a, b, change = moves[cycles.index(c)]
        assert s & t in (a, b)
        s, h = s ^ t, h ^ change
        assert h.bit_count() == value
    assert vertical(s) == target * 0x1000100010001
```
