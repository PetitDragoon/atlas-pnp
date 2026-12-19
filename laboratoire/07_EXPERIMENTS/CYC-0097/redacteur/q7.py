"""Question 7 : les trois retraits, exemples explicites, toutes les f, n <= 3."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from sa import *
NEG = float('-inf')
Zm = SR('Zmax', [], max, lambda x, y: x + y, NEG, 0)
ok = {'sans masque': True, 'sans carrés Zmax': True, 'sans carrés Lambda': True, 'N puissances': True, 'F2 parité': True}
for n in (1, 2, 3):
    V = list(product((0, 1), repeat=n)); N = 2 ** n
    fs = list(product((0, 1), repeat=N))
    # sans masque, tous les rails à 1, dans tous les semi-anneaux finis témoins
    for S in [B, C3, B2, Lam, Pi3, PZ3]:
        z = [(S.one, S.one)] * n; u = u_vals(S, z, n)
        for f in fs:
            val = S.sum([u[a] for a, fa in zip(V, f) if fa])
            if val != (S.one if any(f) else S.zero): ok['sans masque'] = False
    # sans carrés, Zmax, Z_{i,0} = -N, Z_{i,1} = -N + 2^{i-1}
    z = [(-N, -N + 2 ** i) for i in range(n)]; u = u_vals(Zm, z, n); h = H_val(Zm, u)
    vals = set()
    for f in fs:
        v = Zm.add(h, Zm.sum([u[a] for a, fa in zip(V, f) if fa]))
        if any(f): vals.add(v)
        if (v == h) != (not any(f)): ok['sans carrés Zmax'] = False
    single = {Zm.add(h, u[a]) for a in V}
    if len(single) != N: ok['sans carrés Zmax'] = False
    # sans carrés, Lambda, rails (eps, eps) puis (1, 1)
    eps = (0, 1)
    z = [(eps, eps)] + [((1, 0), (1, 0))] * (n - 1); u = u_vals(Lam, z, n); h = H_val(Lam, u)
    if not all(not Lam.leq(u[a], h) for a in V): ok['sans carrés Lambda'] = False
    # N, Z_{i,0} = 1, Z_{i,1} = 2^(2^(i-1)) : f entière en une évaluation
    z = [(1, 2 ** (2 ** i)) for i in range(n)]
    u = {a: eval('*'.join(str(z[i][a[i]]) for i in range(n))) for a in V}
    h = sum(u[a] * u[b] for a in V for b in V if a != b)
    for f in fs:
        d = sum(u[a] ** 2 for a, fa in zip(V, f) if fa)
        digits = [(d >> (2 * sum(a[i] << i for i in range(n)))) & 3 for a in V]
        if digits != list(f): ok['N puissances'] = False
    # F2, tous les rails à 1 : f^ - H = |f| mod 2
    for f in fs:
        hh = (N * (N - 1)) % 2; val = (hh + sum(f)) % 2
        if val != sum(f) % 2: ok['F2 parité'] = False
print(ok)
