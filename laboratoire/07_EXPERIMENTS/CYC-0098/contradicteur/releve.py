# Contradicteur CYC-0098 : relève une forme l du lemme 3.1 en témoin du système ORDINAIRE
#   f_ij = sum_k x_ik y_kj - delta_ij  (n termes, N lignes, variables libres)
# par L(x^A y^{A^T}) = l(d^A r_1^{d-|A|}), puis contrôle L(mu f_ij) = 0 pour deg mu <= 2d-2
# et L(1) != 0, par le support (complet : un couple dont aucun terme ne touche le support vaut 0).
# Cela éprouve d'un bloc le lemme 3.1 et le point 3 de la proposition 0.2.
# Usage : python3 -I releve.py fichier n N p d
import gzip, sys
from math import factorial
from itertools import product
f, n, N, p, d = sys.argv[1], *map(int, sys.argv[2:6])
op = gzip.open if f.endswith('.gz') else open
ell = {}
for line in op(f, 'rt'):
    if line.startswith('#') or not line.strip(): continue
    a, v = line.split()
    key = []
    for c in a.split(','):
        i, e = map(int, c.split(':'))
        key.append((i, e) if e else None)
    v = int(v) % p
    if v: ell[tuple(key)] = v
# l(d^A r_1^c) ; A : tuple par trou de (pigeon, exposant) ou None
def l_of(A, c):
    # r_1^c = sum over compositions of c on holes free or occupied by pigeon 1
    tot = 0
    holes = [k for k in range(n) if A[k] is None or A[k][0] == 1]
    def rec(idx, rest, cur, co):
        nonlocal tot
        if idx == len(holes):
            if rest == 0:
                tot += co * ell.get(tuple(cur), 0)
            return
        k = holes[idx]
        for a in range(rest + 1):
            old = cur[k]
            if a:
                cur[k] = (1, (old[1] if old else 0) + a)
            rec(idx + 1, rest - a, cur, co // factorial(a))
            cur[k] = old
    rec(0, c, list(A), factorial(c))
    return tot % p
# support de L : A obtenus en retirant des facteurs d_{1,k} d'un monôme du support de l
cand = set()
for M in ell:
    opts = []
    for k in range(n):
        c = M[k]
        if c and c[0] == 1:
            opts.append([(1, e) if e else None for e in range(c[1], -1, -1)])
        else:
            opts.append([c])
    for A in product(*opts):
        cand.add(A)
def mono(A):  # monôme x^A y^{A^T} : dict var -> exp
    m = {}
    for k in range(n):
        if A[k]:
            i, e = A[k]
            m[('x', i, k)] = e; m[('y', k, i)] = e
    return tuple(sorted(m.items()))
Lsup = {}
for A in cand:
    dA = sum(c[1] for c in A if c)
    v = l_of(A, d - dA)
    if v: Lsup[mono(A)] = v
def deg(m): return sum(e for _, e in m)
def mul(m, vs):
    dd = dict(m)
    for v in vs: dd[v] = dd.get(v, 0) + 1
    return tuple(sorted(dd.items()))
def div(m, vs):
    dd = dict(m)
    for v in vs:
        if dd.get(v, 0) == 0: return None
        dd[v] -= 1
        if dd[v] == 0: del dd[v]
    return tuple(sorted(dd.items()))
Dw = 2 * d
pairs = set()
for s in Lsup:
    for (v, e) in s:
        if v[0] != 'x': continue
        _, i, k = v
        for (w, e2) in s:
            if w[0] == 'y' and w[1] == k:
                mu = div(s, [v, w])
                if mu is not None and deg(mu) <= Dw - 2:
                    pairs.add((mu, i, w[2]))
    if deg(s) <= Dw - 2:
        for i in range(1, N + 1): pairs.add((s, i, i))
fails = 0
for (mu, i, j) in pairs:
    t = sum(Lsup.get(mul(mu, [('x', i, k), ('y', k, j)]), 0) for k in range(n))
    if i == j: t -= Lsup.get(mu, 0)
    if t % p: fails += 1
L1 = Lsup.get((), 0)
print(f"{f.split('/')[-1]} n={n} N={N} p={p} temoin ordinaire au degre {Dw}: support={len(Lsup)} couples={len(pairs)} echecs={fails} L(1)={L1}",
      "OK" if fails == 0 and L1 else "REJET")
