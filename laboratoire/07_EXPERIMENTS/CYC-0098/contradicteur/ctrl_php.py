# Contradicteur CYC-0098 : contrôle indépendant (par le support) d'une forme l du lemme 3.1.
# S_N = F_p[d_{i,k}] / (d_{i,k} d_{j,k}, i != j) ; r_i = sum_k d_{i,k}.
# On vérifie l(mu*(r_i - r_1)) = 0 pour tout monôme mu de degré deg-1 et tout pigeon i,
# et l(r_1^deg) != 0.  Complétude : si aucun des monômes mu*d_{i,k}, mu*d_{1,k} n'est dans
# le support, la relation vaut 0 ; on engendre donc tous les mu = (support)/d_{j,k}.
# Usage : python3 -I ctrl_php.py fichier n N p deg
import gzip, sys
from math import factorial
f, n, N, p, deg = sys.argv[1], *map(int, sys.argv[2:6])
op = gzip.open if f.endswith('.gz') else open
L = {}
for line in op(f, 'rt'):
    if line.startswith('#') or not line.strip():
        continue
    a, v = line.split()
    key = []
    for c in a.split(','):
        i, e = map(int, c.split(':'))
        assert (i == 0) == (e == 0)
        assert 0 <= i <= N
        key.append((i, e) if e else None)
    assert len(key) == n
    assert sum(c[1] for c in key if c) == deg
    v = int(v) % p
    if v:
        L[tuple(key)] = v
def mul(mu, i):
    out = []
    for k in range(n):
        c = mu[k]
        if c is None:
            out.append(mu[:k] + ((i, 1),) + mu[k+1:])
        elif c[0] == i:
            out.append(mu[:k] + ((i, c[1] + 1),) + mu[k+1:])
    return out
def ell(mu, i):
    return sum(L.get(m, 0) for m in mul(mu, i)) % p
cands = set()
for m in L:
    for k in range(n):
        c = m[k]
        if c:
            nc = (c[0], c[1] - 1) if c[1] > 1 else None
            cands.add(m[:k] + (nc,) + m[k+1:])
fails = 0; nrel = 0
for mu in cands:
    base = ell(mu, 1)
    for i in range(1, N + 1):
        nrel += 1
        if ell(mu, i) != base:
            fails += 1
# l(r_1^deg) : somme sur les compositions (a_1..a_n) de deg, coefficient multinomial
tot = 0
def comps(k, r):
    if k == n - 1:
        yield (r,)
        return
    for a in range(r + 1):
        for t in comps(k + 1, r - a):
            yield (a,) + t
for a in comps(0, deg):
    co = factorial(deg)
    for x in a:
        co //= factorial(x)
    key = tuple((1, x) if x else None for x in a)
    tot += co * L.get(key, 0)
tot %= p
print(f"{f.split('/')[-1]} n={n} N={N} p={p} deg={deg} support={len(L)} mu={len(cands)} relations={nrel} echecs={fails} l(r1^deg)={tot}",
      "OK" if fails == 0 and tot != 0 else "REJET")
