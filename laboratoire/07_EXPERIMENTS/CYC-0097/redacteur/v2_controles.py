"""Contrôles de la version 2 : O7 (Pi3 séparé par trois applications additives vers une chaîne), O1 (0 ⊗ 0 = 0 sans absorption, sur un exemple)."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sa import *
F3 = frozenset({0, 1, 2})
def phi(j):
    def f(x):
        if not x: return 0
        if x == frozenset({j}): return 1
        return 2
    return f
maps = [phi(j) for j in range(3)]
add_ok = all(m(Pi3.add(x, y)) == max(m(x), m(y)) for m in maps for x in Pi3.E for y in Pi3.E)
sep_ok = len({tuple(m(x) for m in maps) for x in Pi3.E}) == len(Pi3.E)
mul_ok = all(m(Pi3.mul(x, y)) == min(m(x), m(y)) for m in maps for x in Pi3.E for y in Pi3.E)
print('O7 : additives', add_ok, '; séparantes', sep_ok, '; multiplicatives (min)', mul_ok)
z = [(frozenset({0}), frozenset({1}))]
D, u, h = D_set(Pi3, z, 1)
G = {a: Pi3.add(h, Pi3.mul(u[a], u[a])) for a in D}
print('   z = ({0},{1}) : D =', sorted(D), ' G_0 = G_1 :', G[(0,)] == G[(1,)])
