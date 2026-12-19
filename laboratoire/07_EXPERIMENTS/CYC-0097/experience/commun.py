# Module commun de l'expérimentateur CYC-0097 (écrit à partir de l'énoncé figé seulement).
# Semi-anneaux finis par tables, évaluation de u_a, H, G_a, D(z), invariants nu et beta,
# solveur exact de programmes linéaires (simplexe, règle de Bland, Fraction) avec certificat.
from fractions import Fraction
from itertools import product, combinations


class SA:
    """Semi-anneau fini : éléments 0..k-1, tables add/mul, zero, un, noms."""
    def __init__(self, nom, elems, add, mul, zero, un, noms=None):
        self.nom = nom
        idx = {e: i for i, e in enumerate(elems)}
        self.k = len(elems)
        self.elems = list(elems)
        self.A = [[idx[add(x, y)] for y in elems] for x in elems]
        self.M = [[idx[mul(x, y)] for y in elems] for x in elems]
        self.z = idx[zero]
        self.u = idx[un]
        self.noms = noms or [str(e) for e in elems]
        self.idx = idx

    def le(self, x, y):
        return self.A[x][y] == y

    def verifier_axiomes(self):
        k, A, M = self.k, self.A, self.M
        R = range(k)
        for x in R:
            assert A[x][x] == x, "idempotence"
            assert A[x][self.z] == x and M[x][self.u] == x and M[x][self.z] == self.z
            for y in R:
                assert A[x][y] == A[y][x] and M[x][y] == M[y][x]
                for w in R:
                    assert A[A[x][y]][w] == A[x][A[y][w]]
                    assert M[M[x][y]][w] == M[x][M[y][w]]
                    assert M[x][A[y][w]] == A[M[x][y]][M[x][w]]
        assert self.z != self.u
        return True


def bool1():
    return SA("B", [0, 1], lambda x, y: x | y, lambda x, y: x & y, 0, 1)


def chaine3():
    return SA("C3", [0, 1, 2], max, min, 0, 2, ["0", "m", "1"])


def bool2():
    return SA("B2", [0, 1, 2, 3], lambda x, y: x | y, lambda x, y: x & y, 0, 3,
              ["00", "10", "01", "11"])


def booln(K):
    return SA("B%d" % K, list(range(2 ** K)), lambda x, y: x | y, lambda x, y: x & y, 0, 2 ** K - 1)


def lam():
    # a + b eps, a,b dans B ; eps^2 = 0
    el = [(0, 0), (1, 0), (0, 1), (1, 1)]
    return SA("Lambda", el, lambda x, y: (x[0] | y[0], x[1] | y[1]),
              lambda x, y: (x[0] & y[0], (x[0] & y[1]) | (x[1] & y[0])),
              (0, 0), (1, 0), ["0", "1", "e", "1+e"])


def pi3():
    # plats affines de F3 : ensembles (frozenset)
    F = frozenset([0, 1, 2])
    el = [frozenset(), frozenset([0]), frozenset([1]), frozenset([2]), F]

    def add(x, y):
        u = x | y
        return u if len(u) <= 1 else F

    def mul(x, y):
        if not x or not y:
            return frozenset()
        return frozenset((a + b) % 3 for a in x for b in y)
    return SA("Pi3", el, add, mul, frozenset(), frozenset([0]), ["{}", "{0}", "{1}", "{2}", "F3"])


def pzm(m):
    # parties de Z_m, codées par masques ; réunion et somme de Minkowski
    def mul(x, y):
        r = 0
        for a in range(m):
            if x >> a & 1:
                for b in range(m):
                    if y >> b & 1:
                        r |= 1 << ((a + b) % m)
        return r

    def nom(x):
        return "{" + ",".join(str(a) for a in range(m) if x >> a & 1) + "}"
    el = list(range(2 ** m))
    return SA("P(Z%d)" % m, el, lambda x, y: x | y, mul, 0, 1, [nom(x) for x in el])


def temoins():
    return [bool1(), chaine3(), bool2(), lam(), pi3(), pzm(3)]


# ---------- évaluation ----------

def indices(n):
    return list(product((0, 1), repeat=n))


def u_vals(S, z, n):
    """z : tuple de longueur 2n, z[2i+c] = Z_{i+1,c}. Rend la liste u_a, a dans l'ordre de indices(n)."""
    M = S.M
    res = []
    for a in product((0, 1), repeat=n):
        v = S.u
        for i in range(n):
            v = M[v][z[2 * i + a[i]]]
        res.append(v)
    return res


def H_def(S, us):
    """H = somme sur les couples ordonnés a != b de u_a u_b (définition brute)."""
    A, M = S.A, S.M
    h = S.z
    N = len(us)
    for a in range(N):
        for b in range(N):
            if a != b:
                h = A[h][M[us[a]][us[b]]]
    return h


def D_of(S, us, h):
    A, M = S.A, S.M
    return [a for a in range(len(us)) if A[h][M[us[a]][us[a]]] != h]


def fhat(S, us, h, f):
    A, M = S.A, S.M
    v = h
    for a in range(len(us)):
        if f[a]:
            v = A[v][M[us[a]][us[a]]]
    return v


def somme(S, xs):
    v = S.z
    for x in xs:
        v = S.A[v][x]
    return v


def condition_nu(S, ys):
    """yi^2 non sous la somme des yj yk, j != k (positions distinctes)."""
    A, M = S.A, S.M
    c = S.z
    m = len(ys)
    for j in range(m):
        for k in range(m):
            if j != k:
                c = A[c][M[ys[j]][ys[k]]]
    return all(A[c][M[y][y]] != c for y in ys)


def irredondante(S, ys):
    m = len(ys)
    for i in range(m):
        s = somme(S, [ys[j] for j in range(m) if j != i])
        if S.A[s][ys[i]] == s:
            return False
    return True


def plus_grandes_familles(S, cond, liste=False, borne=None):
    """Recherche exhaustive (la propriété est héréditaire) de la taille maximale d'une famille
    d'éléments distincts satisfaisant cond. Rend (taille, familles de taille max si liste)."""
    k = S.k
    elems = [x for x in range(k) if cond(S, [x])]
    best = [0, []]

    def rec(fam, start):
        if len(fam) > best[0]:
            best[0] = len(fam)
            best[1] = [tuple(fam)] if liste else []
        elif liste and len(fam) == best[0] and fam:
            best[1].append(tuple(fam))
        if borne is not None and best[0] >= borne and not liste:
            return
        for t in range(start, len(elems)):
            x = elems[t]
            nf = fam + [x]
            if cond(S, nf):
                rec(nf, t + 1)
    rec([], 0)
    return best[0], best[1]


# ---------- simplexe exact ----------

def simplexe_max(Amat, c):
    """max c.x  s.c.  Amat x <= 1, x >= 0 (second membre 1 partout, l'origine est réalisable).
    Règle de Bland, arithmétique Fraction. Rend (valeur, x, y) où y est la solution duale
    (min 1.y s.c. Amat^T y >= c, y >= 0). Lève une erreur si non borné."""
    m = len(Amat)
    nv = len(c)
    # tableau : lignes m, colonnes nv + m (écarts) + 1 (second membre)
    T = [[Fraction(v) for v in Amat[i]] + [Fraction(1 if j == i else 0) for j in range(m)] + [Fraction(1)]
         for i in range(m)]
    z = [Fraction(-v) for v in c] + [Fraction(0)] * m + [Fraction(0)]
    base = [nv + i for i in range(m)]
    while True:
        ent = None
        for j in range(nv + m):
            if z[j] < 0:
                ent = j
                break
        if ent is None:
            break
        sor = None
        best = None
        for i in range(m):
            if T[i][ent] > 0:
                r = T[i][-1] / T[i][ent]
                if best is None or r < best or (r == best and base[i] < base[sor]):
                    best, sor = r, i
        if sor is None:
            raise ValueError("non borné")
        p = T[sor][ent]
        T[sor] = [v / p for v in T[sor]]
        for i in range(m):
            if i != sor and T[i][ent] != 0:
                f = T[i][ent]
                T[i] = [a - f * b for a, b in zip(T[i], T[sor])]
        if z[ent] != 0:
            f = z[ent]
            z = [a - f * b for a, b in zip(z, T[sor])]
        base[sor] = ent
    x = [Fraction(0)] * nv
    for i in range(m):
        if base[i] < nv:
            x[base[i]] = T[i][-1]
    y = [z[nv + i] for i in range(m)]
    val = z[-1]
    # certificat : primal et dual réalisables, objectifs égaux
    for i in range(m):
        assert sum(Amat[i][j] * x[j] for j in range(nv)) <= 1
    assert all(v >= 0 for v in x) and all(v >= 0 for v in y)
    for j in range(nv):
        assert sum(Amat[i][j] * y[i] for i in range(m)) >= c[j]
    assert sum(c[j] * x[j] for j in range(nv)) == val == sum(y)
    return val, x, y


def jeu_min_max(E):
    """E[i][j] : perte (erreur) du joueur colonne j contre l'entrée i, dans [0,1].
    Rend (v, p, q) : v = min_p max_i (E p)_i, p loi sur colonnes, q loi sur lignes, vérifiés."""
    m = len(E)
    nc = len(E[0])
    Ep = [[Fraction(E[i][j]) + 1 for j in range(nc)] for i in range(m)]
    val, x, y = simplexe_max(Ep, [1] * nc)
    vp = 1 / val
    p = [v * vp for v in x]
    q = [v * vp for v in y]
    v = vp - 1
    # contrôle du certificat dans le jeu d'origine
    assert sum(p) == 1 and sum(q) == 1
    assert max(sum(Fraction(E[i][j]) * p[j] for j in range(nc)) for i in range(m)) == v
    assert min(sum(Fraction(E[i][j]) * q[i] for i in range(m)) for j in range(nc)) == v
    return v, p, q


def jeu_max_min(Cmat):
    """Cmat[i][j] in {0,1} : gain (couverture) de la colonne j sur la ligne i.
    Rend kappa = max_p min_i (C p)_i, exact, vérifié par certificat."""
    m = len(Cmat)
    nc = len(Cmat[0])
    if any(all(Cmat[i][j] == 0 for j in range(nc)) for i in range(m)):
        return Fraction(0)
    # tau* = max 1.y s.c. C^T y <= 1 (empilement fractionnaire) ; kappa = 1/tau*
    CT = [[Cmat[i][j] for i in range(m)] for j in range(nc)]
    val, y, x = simplexe_max(CT, [1] * m)
    kappa = 1 / val
    p = [v * kappa for v in x]   # loi sur colonnes (couverture fractionnaire normalisée)
    lam = [v * kappa for v in y]  # loi sur lignes
    assert sum(p) == 1 and sum(lam) == 1
    assert min(sum(Cmat[i][j] * p[j] for j in range(nc)) for i in range(m)) == kappa
    assert max(sum(Cmat[i][j] * lam[i] for i in range(m)) for j in range(nc)) == kappa
    return kappa
