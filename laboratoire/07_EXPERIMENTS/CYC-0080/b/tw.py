"""Largeur arborescente exacte par programmation dynamique sur les sous-ensembles
(ordres d'elimination). tw(G) = min sur les ordres du max des degres a l'elimination."""
import sys
from functools import lru_cache
sys.path.insert(0, __import__('os').path.dirname(__file__))
import cfi


def treewidth(V, E):
    idx = {v: i for i, v in enumerate(V)}
    n = len(V)
    adj = [0] * n
    for a, b in E:
        adj[idx[a]] |= 1 << idx[b]
        adj[idx[b]] |= 1 << idx[a]

    def Q(S, v):
        # sommets hors de S + {v} atteignables depuis v par un chemin interieur a S
        seen = 1 << v
        stack = [v]
        out = 0
        while stack:
            u = stack.pop()
            nb = adj[u] & ~seen
            seen |= nb
            out |= nb & ~S
            inner = nb & S
            while inner:
                b = inner & -inner
                inner ^= b
                stack.append(b.bit_length() - 1)
        return bin(out & ~(1 << v)).count('1')

    full = (1 << n) - 1
    TW = {0: -1}
    for S in range(1, full + 1):
        best = n
        T = S
        while T:
            b = T & -T
            T ^= b
            v = b.bit_length() - 1
            rest = S ^ b
            val = max(TW[rest], Q(rest, v))
            if val < best:
                best = val
        TW[S] = best
    return TW[full]


if __name__ == '__main__':
    cases = [('chemin P3', cfi.path(3)), ('anneau 3', cfi.cycle(3)), ('anneau 4', cfi.cycle(4)),
             ('anneau 5', cfi.cycle(5)), ('grille 2x2', cfi.grid(2)), ('grille 3x3', cfi.grid(3)),
             ('grille 4x4', cfi.grid(4)), ('tore 3x3', cfi.torus(3)), ('tore 4x4', cfi.torus(4)),
             ('K4', cfi.complete(4)), ('K33', cfi.k33()), ('Petersen', cfi.petersen())]
    for name, (V, E) in cases:
        print(name, 'tw =', treewidth(V, E))
