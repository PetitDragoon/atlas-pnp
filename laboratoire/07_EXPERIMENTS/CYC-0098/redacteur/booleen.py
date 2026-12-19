# Contrôle du rédacteur (v2) : degré du Nullstellensatz de XY = I_N avec axiomes booléens
# x^2 = x, y^2 = y, sur F_p. On travaille dans l'anneau multilinéaire (réduction par x^2 - x),
# ce qui équivaut au calcul avec les axiomes booléens au même degré.
# Usage : python3 -I booleen.py n N p D  -> cherche g_ij de degré <= D-2 avec sum g_ij f_ij = 1,
# puis re-développe le certificat trouvé et vérifie la somme.
import sys, itertools
n, N, p, D = map(int, sys.argv[1:5])
X = [('x', i, k) for i in range(N) for k in range(n)]
Y = [('y', k, j) for k in range(n) for j in range(N)]
V = X + Y; idx = {v: t for t, v in enumerate(V)}
def mul(a, b):  # polynômes : dict frozenset -> coeff mod p (multilinéaire)
    r = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = m1 | m2; r[m] = (r.get(m, 0) + c1 * c2) % p
    return {m: c for m, c in r.items() if c}
f = {}
for i in range(N):
    for j in range(N):
        P = {}
        for k in range(n):
            m = frozenset((idx[('x', i, k)], idx[('y', k, j)])); P[m] = (P.get(m, 0) + 1) % p
        if i == j: P[frozenset()] = (P.get(frozenset(), 0) - 1) % p
        f[(i, j)] = P
mons = [frozenset(c) for d in range(D - 1) for c in itertools.combinations(range(len(V)), d)]
cols = [(e, m) for e in f for m in mons]
rows = {}
colvecs = []
for (e, m) in cols:
    v = {}
    for mm, c in mul({m: 1}, f[e]).items():
        r = rows.setdefault(mm, len(rows)); v[r] = (v.get(r, 0) + c) % p
    colvecs.append(v)
one = rows.setdefault(frozenset(), len(rows))
# élimination de Gauss sur les colonnes (système A g = e_1), en lignes creuses
R = len(rows); C = len(cols)
eqs = [dict() for _ in range(R)]
for c, v in enumerate(colvecs):
    for r, a in v.items():
        if a: eqs[r][c] = a
rhs = [0] * R; rhs[one] = 1
piv = {}  # colonne -> (ligne réduite, rhs)
ok = True
order = []
for r in range(R):
    row = dict(eqs[r]); b = rhs[r]
    changed = True
    while row:
        c = min(row)
        if c in piv:
            pr, pb = piv[c]; a = row[c]
            for cc, val in pr.items():
                nv = (row.get(cc, 0) - a * val) % p
                if nv: row[cc] = nv
                else: row.pop(cc, None)
            b = (b - a * pb) % p
        else:
            inv = pow(row[c], p - 2, p)
            row = {cc: val * inv % p for cc, val in row.items()}; b = b * inv % p
            piv[c] = (row, b); order.append(c); break
    if not row and b:
        ok = False; break
if not ok:
    print(f"booleen n={n} N={N} p={p} D={D} : aucun certificat"); sys.exit(0)
# remontée
sol = {}
for c in sorted(order, reverse=True):  # chaque ligne pivot ne contient que des colonnes > c
    row, b = piv[c]
    s = b - sum(val * sol.get(cc, 0) for cc, val in row.items() if cc != c)
    sol[c] = s % p
tot = {}
for c, a in sol.items():
    if a:
        for r, val in colvecs[c].items():
            tot[r] = (tot.get(r, 0) + a * val) % p
tot = {r: v for r, v in tot.items() if v}
verif = (tot == {one: 1})
print(f"booleen n={n} N={N} p={p} D={D} : CERTIFICAT, {sum(1 for a in sol.values() if a)} termes, re-développement {'= 1, VÉRIFIÉ' if verif else 'FAUX'}")
