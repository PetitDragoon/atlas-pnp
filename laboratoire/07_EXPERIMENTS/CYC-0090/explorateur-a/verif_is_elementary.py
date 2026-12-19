"""Contrôle du test is_elementary : sur 3 bits, parmi les 5^8 vecteurs à
valeurs dans {0,+-1,+-i} normalisés (première valeur non nulle = 1),
exactement les 1080 termes de stab.py passent le test."""
from itertools import product
from stab import stabilizer_states, to_gauss
from sous_espace_invariant import is_elementary
vals = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)]
S = set(tuple(to_gauss(s)) for s in stabilizer_states(3))
ok = set()
for G in product(range(5), repeat=8):
    if not any(G):
        continue
    if next(g for g in G if g) != 1:
        continue
    v = [vals[g] for g in G]
    if is_elementary(v, 3):
        ok.add(tuple(v))
print("3 bits : passent le test", len(ok), "; égal à l'énumération :", ok == S)
