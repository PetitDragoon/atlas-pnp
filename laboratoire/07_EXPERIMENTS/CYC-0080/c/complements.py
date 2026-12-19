"""Complements : codage C par litteraux non etiquetes (C'), sucette (cycle + queue).
Lancer : python3 -B complements.py"""
import itertools
from wl import *

def code_Clit(V, E, c):
    """C' : deux elements-litteraux par inconnue (x_e, non x_e) sans dire lequel est positif,
    relies par PAIR ; une clause par affectation interdite, reliee a ses litteraux."""
    inc = incident(V, E)
    cl = []
    for v in V:
        for a in itertools.product((0, 1), repeat=len(inc[v])):
            if sum(a) % 2 != c.get(v, 0):
                cl.append((v, [2 * e + (1 - b) for e, b in zip(inc[v], a)]))  # litteral vrai ssi x_e != a_e
    n = 2 * len(E) + len(cl)
    col, M = mk(n)
    for e in range(len(E)): setrel(M, 2 * e, 2 * e + 1, PAIR)
    for k, (v, lits) in enumerate(cl):
        x = 2 * len(E) + k; col[x] = 1
        for l in lits: setrel(M, x, l, INC)
        for k2, (v2, _) in enumerate(cl):
            if k2 > k and v2 == v: setrel(M, x, 2 * len(E) + k2, SAMEV)
    return n, col, M

for name, (V, E), v0 in [('anneau6', ring(6), 0), ('K4', k4(), 0), ('K33', k33(), 0)]:
    S0, S1 = code_Clit(V, E, {}), code_Clit(V, E, {v0: 1})
    r = [('1-WL', wl1([S0, S1])), ('2-WL', wl2([S0, S1]))]
    if r[1][1][0] != 'separe': r.append(('3-WL', wl3([S0, S1])))
    print("C' (litteraux sans signe)", name, r)

# sucette : anneau4 + queue de longueur 2 ; charge sur la queue ou sur l'anneau
V, E = ring(4); V = V + [4, 5]; E = E + [(0, 4), (4, 5)]
for v0 in (5, 2):
    print('sucette, charge en', v0, ': 1-WL', wl1([code_B(V, E, {}), code_B(V, E, {v0: 1})]),
          ' 2-WL', wl2([code_B(V, E, {}), code_B(V, E, {v0: 1})]))
