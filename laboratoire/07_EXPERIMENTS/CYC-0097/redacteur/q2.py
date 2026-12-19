"""Question 2 : circuit de H (récurrence h_i = h_{i-1} T_i + P_{i-1} F_i, 7n-5 portes), préfixes (compte exact), critère de détermination."""
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from sa import *
random.seed(97)

class Ctr:
    def __init__(s, S): s.S, s.g = S, 0
    def add(s, x, y): s.g += 1; return s.S.add(x, y)
    def mul(s, x, y): s.g += 1; return s.S.mul(x, y)

def H_circuit(S, z, n):
    c = Ctr(S)
    if n == 0: return S.zero, 0
    if n == 1: return c.mul(z[0][0], z[0][1]), c.g
    T = lambda i: c.mul(c.add(z[i][0], z[i][1]), None) if False else None
    S1 = c.add(z[0][0], z[0][1]); T1 = c.mul(S1, S1); h = c.mul(z[0][0], z[0][1]); P = T1
    for i in range(1, n):
        Si = c.add(z[i][0], z[i][1]); Ti = c.mul(Si, Si); Fi = c.mul(z[i][0], z[i][1])
        h = c.add(c.mul(h, Ti), c.mul(P, Fi))
        if i < n - 1: P = c.mul(P, Ti)
    return h, c.g

NEG = float('-inf')
Zm = SR('Zmax', [NEG, -3, -1, 0, 2, 5], max, lambda x, y: x + y, NEG, 0)
ok = True; counts = {}
for S in [B, C3, B2, Lam, Pi3, PZ3, PZ4, Bk(3), Zm]:
    for n in range(0, 6):
        for _ in range(150 if n <= 4 else 30):
            z = [(random.choice(S.E), random.choice(S.E)) for _ in range(n)]
            h, g = H_circuit(S, z, n)
            if h != H_val(S, u_vals(S, z, n)): ok = False
            counts[n] = g
print('récurrence de H conforme :', ok, ' portes par n :', counts, ' 7n-5 :', {n: 7 * n - 5 for n in range(2, 6)})

def prefix_search(S, z, n):
    h = H_val(S, u_vals(S, z, n)); tests = 0; found = []
    def U(p):
        k = len(p)
        return S.prod([z[i][p[i]] for i in range(k)] + [S.add(z[i][0], z[i][1]) for i in range(k, n)])
    def live(p):
        nonlocal tests; tests += 1
        Up = U(p); return S.add(h, S.mul(Up, Up)) != h
    if not live(()): return set(), tests
    stack = [()]
    while stack:
        p = stack.pop()
        if len(p) == n: found.append(p); continue
        for c in (0, 1):
            if live(p + (c,)): stack.append(p + (c,))
    return set(found), tests

ok = True; okcount = True
for S in [B, C3, B2, Lam, Pi3, PZ3, PZ4, Bk(3)]:
    for n in (1, 2, 3):
        pts = all_points(S, n) if len(S.E) ** (2 * n) <= 5000 else ([(random.choice(S.E), random.choice(S.E)) for _ in range(n)] for _ in range(3000))
        for z in pts:
            D = D_set(S, z, n)[0]; F, t = prefix_search(S, z, n)
            if F != set(D): ok = False
            exp = 1 if not D else 1 + 2 * sum(len({a[:k] for a in D}) for k in range(n))
            if t != exp or t > 1 + 2 * n * len(D): okcount = False
print('préfixes = D :', ok, ' compte exact 1 + 2 sum_k |pi_k(D)| :', okcount)

# critère de détermination (C) contre injectivité réelle de T -> H + sum_{a in T} u_a^2
def crit_and_inj(S, z, n):
    D, u, h = D_set(S, z, n); D = sorted(D)
    sq = {a: S.mul(u[a], u[a]) for a in D}
    crit = all(not S.leq(sq[a], S.add(h, S.sum([sq[b] for b in D if b != a]))) for a in D)
    vals = set()
    for mask in range(1 << len(D)):
        vals.add(S.add(h, S.sum([sq[D[i]] for i in range(len(D)) if mask >> i & 1])))
    return crit, len(vals) == 1 << len(D)
for S in [B, C3, B2, Lam, Pi3, PZ3, Bk(3)]:
    agree = True; nondet = 0; tot = 0
    for n in (1, 2):
        for z in all_points(S, n):
            c, i = crit_and_inj(S, z, n); tot += 1
            if c != i: agree = False
            if not i: nondet += 1
    print('  %s : critère = injectivité partout : %s ; points non déterminants (n=1,2) : %d / %d' % (S.name, agree, nondet, tot))
z = [(frozenset({0}), frozenset({1}))]
D, u, h = D_set(Pi3, z, 1)
print('Pi3 z=({0},{1}) : D =', sorted(D), ' H =', sorted(h), ' G_0 =', sorted(Pi3.add(h, Pi3.mul(u[(0,)], u[(0,)]))), ' G_1 =', sorted(Pi3.add(h, Pi3.mul(u[(1,)], u[(1,)]))))
