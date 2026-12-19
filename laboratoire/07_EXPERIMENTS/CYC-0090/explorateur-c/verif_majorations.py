"""Vérification exacte des majorations (explorateur C, CYC-0090).

Chaque identité est vérifiée sur toutes les valeurs, en rationnels exacts, et
chaque terme est testé élémentaire par recollement.is_stab.
  (a) C_3 (x) C_3 = 1 - delta (x) 1 - 1 (x) delta + delta (x) delta      : R(3,2) <= 4
  (b) C_2 (x) C_2 = 1/2 . 1 - d (x) d + 1/2 v (x) v                    : R(2,2) <= 3
  (c) C_2 (x) C_2 = d (x) d + 1/2 (v (x) 1 + 1 (x) v)                  : 2e écriture
  (d) C_2^{(x)3} = 1/4 (111 + 1vv + v1v + vv1) - ddd                   : R_R(2,3) <= 5
  (e) C_2^{(x)3} = ddd + 1/4 (11v + 1v1 + v11 + vvv)                   : 2e écriture
  (f) C_2^{(x)m} = (-1)^m d^{(x)m} + 2^{1-m} sum_{|S| = m+1 mod 2} v^S, m <= 5
      soit R_R(2,m) <= 2^{m-1} + 1
  (g) C_2 (x) C_3 = 1/2 (1 + v) (x) (1 - delta) : 4 termes réels      : R(C_2 x C_3) <= 4
où, sur un bloc de k bits, delta = indicatrice de 0, d = delta (k = 2),
v = 1 - 2 d = (-1)^d (k = 2, phase quadratique).
"""
from fractions import Fraction as Fr
from itertools import product
from recollement import is_stab


def block_funcs(k):
    N = 2 ** k
    one = [1] * N
    delta = [1 if x == 0 else 0 for x in range(N)]
    v = [1 - 2 * delta[x] for x in range(N)]
    C = [0 if x == 0 else 1 for x in range(N)]
    return {"1": one, "d": delta, "v": v, "C": C}


def tensor(fs, ks):
    """Produit tensoriel ; le bloc i occupe les bits [sum ks[:i], ...)."""
    out = [1]
    # le premier bloc doit être le bloc des bits de poids faible
    tot = 0
    vals = [1]
    for f, k in zip(fs, ks):
        new = [0] * (len(vals) * len(f))
        for hi in range(len(f)):
            for lo in range(len(vals)):
                new[lo | (hi << tot)] = vals[lo] * f[hi]
        vals = new
        tot += k
    return vals


def codes(vec):
    """Codes pour is_stab (vecteur à valeurs 0, ±1)."""
    nz = [x for x in vec if x != 0]
    c = []
    for x in vec:
        c.append(-1 if x == 0 else (0 if x == nz[0] else 2))
    return tuple(c)


def check(name, ks, terms, target):
    N = 2 ** sum(ks)
    tot = [Fr(0)] * N
    allstab = True
    for coef, word in terms:
        fs = [block_funcs(k)[c] for c, k in zip(word, ks)]
        t = tensor(fs, ks)
        allstab &= is_stab(codes(t))
        for p in range(N):
            tot[p] += coef * t[p]
    tg = tensor([block_funcs(k)["C"] for k in ks], ks) if target is None else target
    ok = all(tot[p] == tg[p] for p in range(N))
    print("%-40s termes : %2d  identité exacte : %s  termes élémentaires : %s"
          % (name, len(terms), ok, allstab))
    return ok and allstab


h = Fr(1, 2)
q = Fr(1, 4)
res = []
res.append(check("(a) C3xC3, 4 termes", [3, 3],
                 [(1, "11"), (-1, "d1"), (-1, "1d"), (1, "dd")], None))
res.append(check("(b) C2xC2, 3 termes", [2, 2],
                 [(h, "11"), (-1, "dd"), (h, "vv")], None))
res.append(check("(c) C2xC2, 3 termes (2e)", [2, 2],
                 [(1, "dd"), (h, "v1"), (h, "1v")], None))
res.append(check("(d) C2^3, 5 termes réels", [2, 2, 2],
                 [(q, "111"), (q, "1vv"), (q, "v1v"), (q, "vv1"), (-1, "ddd")], None))
res.append(check("(e) C2^3, 5 termes réels (2e)", [2, 2, 2],
                 [(1, "ddd"), (q, "11v"), (q, "1v1"), (q, "v11"), (q, "vvv")], None))
for m in range(2, 6):
    terms = [(Fr((-1) ** m), "d" * m)]
    for S in product([0, 1], repeat=m):
        if sum(S) % 2 == (m + 1) % 2:
            terms.append((Fr(2) ** (1 - m), "".join("v" if s else "1" for s in S)))
    res.append(check("(f) C2^%d, 2^(m-1)+1 termes" % m, [2] * m, terms, None))
res.append(check("(g) C2xC3, 4 termes", [2, 3],
                 [(h, "11"), (-h, "1d"), (h, "v1"), (-h, "vd")], None))
print("tout est vérifié :", all(res))
