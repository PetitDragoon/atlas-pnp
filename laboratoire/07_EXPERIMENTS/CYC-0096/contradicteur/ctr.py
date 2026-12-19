"""CYC-0096, contradicteur : bibliothèque de contre-tests (Python 3 standard, arithmétique exacte).

Écrite indépendamment du programme du rédacteur. Contient :
- des corps finis GF(p^k) (tables) et premiers grands, et ℚ (Fraction) ;
- polynômes creux, équations f_J, vérification exacte d'un certificat ;
- certificats de base construits ici : I3 par det(I+F) (ℤ), I3 et W par le lemme de la quadrique (car. 2) ;
  le certificat entier de W en degré 9 est relu dans le bloc du brouillon (fait de calcul cité) ;
- transport (lemme 3.1) par un morphisme φ général, regroupement quelconque ;
- cas A (mineur 3 × 3) et cas B par une RECHERCHE de contraction (formes linéaires parcourues),
  et non par la construction du lemme 7.1 ;
- témoin moitié-moitié vérifié par force brute sur tous les monômes ;
- solveur linéaire gradué (multiplicateurs équilibrés) pour calculer D exactement sur de petits formats.
"""
import itertools
import random
from fractions import Fraction


# ---------------------------------------------------------------- corps
class GF:
    """GF(p^k). Éléments : entiers 0..q-1 (chiffres en base p = coefficients). k = 1 : arithmétique modulaire."""

    def __init__(self, p, k=1):
        self.p, self.k, self.q = p, k, p ** k
        self.char = p
        self.name = f"F{self.q}"
        self.zero, self.one = 0, 1
        if k > 1:
            self.mod = self._irreducible()
            q = self.q
            self.addt = [[self._add(a, b) for b in range(q)] for a in range(q)]
            self.mult = [[self._mul(a, b) for b in range(q)] for a in range(q)]
            self.invt = [None] + [next(b for b in range(1, q) if self.mult[a][b] == 1) for a in range(1, q)]
            self.negt = [next(b for b in range(q) if self.addt[a][b] == 0) for a in range(q)]

    def _digits(self, a):
        return [(a // self.p ** i) % self.p for i in range(self.k)]

    def _num(self, ds):
        return sum(c * self.p ** i for i, c in enumerate(ds))

    def _add(self, a, b):
        return self._num([(x + y) % self.p for x, y in zip(self._digits(a), self._digits(b))])

    def _mul(self, a, b):
        x, y = self._digits(a), self._digits(b)
        r = [0] * (2 * self.k - 1)
        for i, c in enumerate(x):
            for j, e in enumerate(y):
                r[i + j] = (r[i + j] + c * e) % self.p
        m = self.mod  # monic, degree k, list of k+1 coeffs
        for i in range(len(r) - 1, self.k - 1, -1):
            c = r[i]
            if c:
                for j in range(self.k + 1):
                    r[i - self.k + j] = (r[i - self.k + j] - c * m[j]) % self.p
        return self._num(r[: self.k])

    def _irreducible(self):
        p, k = self.p, self.k
        for tail in itertools.product(range(p), repeat=k):
            m = list(tail) + [1]
            if m[0] == 0:
                continue
            # pas de facteur de degré ≤ k/2 : test par absence de racines (k = 2) ou division générale
            if all(self._polyrem(m, list(f) + [1]) for d in range(1, k // 2 + 1)
                   for f in itertools.product(range(p), repeat=d)):
                return m
        raise ValueError

    def _polyrem(self, a, b):
        a = a[:]
        p = self.p
        while len(a) >= len(b):
            c = a[-1]
            if c:
                for j in range(len(b)):
                    a[len(a) - len(b) + j] = (a[len(a) - len(b) + j] - c * b[j]) % p
            a.pop()
        return any(a)

    def add(self, a, b):
        return self.addt[a][b] if self.k > 1 else (a + b) % self.p

    def neg(self, a):
        return self.negt[a] if self.k > 1 else (-a) % self.p

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def mul(self, a, b):
        return self.mult[a][b] if self.k > 1 else (a * b) % self.p

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError
        return self.invt[a] if self.k > 1 else pow(a, self.p - 2, self.p)

    def from_int(self, n):
        n %= self.p
        return n  # n < p : chiffre de poids 0

    def elements(self):
        return range(self.q)

    def rand(self, rng):
        return rng.randrange(self.q)

    def sqrt(self, a):  # car. 2 seulement (corps parfait)
        return self.pow(a, self.q // 2)

    def pow(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul(r, a)
        return r

    def finite(self):
        return True


class QQ:
    char = 0
    name = "Q"
    zero, one = Fraction(0), Fraction(1)

    def add(self, a, b): return a + b
    def neg(self, a): return -a
    def sub(self, a, b): return a - b
    def mul(self, a, b): return a * b
    def inv(self, a): return 1 / Fraction(a)
    def from_int(self, n): return Fraction(n)
    def rand(self, rng): return Fraction(rng.randint(-3, 3))
    def finite(self): return False


def field(name):
    if name == "Q":
        return QQ()
    q = int(name[1:])
    for p in range(2, q + 1):
        if q % p == 0:
            k = 0
            while q % p == 0:
                q //= p
                k += 1
            return GF(p, k)


# ---------------------------------------------------------------- algèbre linéaire
def rank(F, M):
    M = [row[:] for row in M]
    r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != F.zero), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = F.inv(M[r][c])
        M[r] = [F.mul(iv, x) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != F.zero:
                f = M[i][c]
                M[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(M[i], M[r])]
        r += 1
    return r


def independent_rows(F, M, want=None):
    """indices de lignes formant une base de l'espace des lignes (glouton)."""
    chosen, basis = [], []
    for i, row in enumerate(M):
        if rank(F, basis + [row]) > len(basis):
            basis.append(row)
            chosen.append(i)
            if want and len(chosen) == want:
                break
    return chosen


def transpose(M):
    return [list(c) for c in zip(*M)]


def matmul(F, A, B):
    return [[_dot(F, r, c) for c in zip(*B)] for r in A]


def _dot(F, r, c):
    s = F.zero
    for x, y in zip(r, c):
        if x != F.zero and y != F.zero:
            s = F.add(s, F.mul(x, y))
    return s


def inverse(F, M):
    n = len(M)
    A = [M[i][:] + [F.one if i == j else F.zero for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i][c] != F.zero)
        A[c], A[piv] = A[piv], A[c]
        iv = F.inv(A[c][c])
        A[c] = [F.mul(iv, x) for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != F.zero:
                f = A[i][c]
                A[i] = [F.sub(x, F.mul(f, y)) for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]


def det2(F, M):
    return F.sub(F.mul(M[0][0], M[1][1]), F.mul(M[0][1], M[1][0]))


# ---------------------------------------------------------------- tenseurs
def indices(fmt):
    return list(itertools.product(*[range(n) for n in fmt]))


def flattening(F, T, fmt, P):
    Q = [t for t in range(len(fmt)) if t not in P]
    rows = list(itertools.product(*[range(fmt[t]) for t in P]))
    cols = list(itertools.product(*[range(fmt[t]) for t in Q]))
    M = []
    for r in rows:
        row = []
        for c in cols:
            J = [0] * len(fmt)
            for t, a in zip(P, r):
                J[t] = a
            for t, a in zip(Q, c):
                J[t] = a
            row.append(T.get(tuple(J), F.zero))
        M.append(row)
    return M, rows, cols


def bipartitions(d):
    for k in range(1, d):
        for P in itertools.combinations(range(d), k):
            if 0 in P:
                yield list(P)


def max_flattening_rank(F, T, fmt):
    return max(rank(F, flattening(F, T, fmt, P)[0]) for P in bipartitions(len(fmt)))


def apply_maps(F, T, fmt, maps):
    """(A_1 ⊗ ... ⊗ A_d) T ; maps[t] : matrice n'_t × n_t."""
    out = {}
    newfmt = [len(A) for A in maps]
    for J, v in T.items():
        if v == F.zero:
            continue
        for b in itertools.product(*[range(n) for n in newfmt]):
            c = v
            for t in range(len(fmt)):
                c = F.mul(c, maps[t][b[t]][J[t]])
                if c == F.zero:
                    break
            if c != F.zero:
                out[b] = F.add(out.get(b, F.zero), c)
    return {k: x for k, x in out.items() if x != F.zero}, newfmt


def rank_one(F, vecs):
    T = {}
    for J in itertools.product(*[range(len(v)) for v in vecs]):
        c = F.one
        for t, a in enumerate(J):
            c = F.mul(c, vecs[t][a])
        if c != F.zero:
            T[J] = c
    return T


def tadd(F, A, B):
    C = dict(A)
    for k, v in B.items():
        C[k] = F.add(C.get(k, F.zero), v)
    return {k: v for k, v in C.items() if v != F.zero}


def W_tensor(F, d=3):
    T = {}
    for t in range(d):
        J = [0] * d
        J[t] = 1
        T[tuple(J)] = F.one
    return T


# ---------------------------------------------------------------- polynômes
class Ring:
    def __init__(self, F, fmt):
        self.F, self.fmt, self.d = F, fmt, len(fmt)
        self.off = []
        o = 0
        for n in fmt:
            self.off.append(o)
            o += 2 * n
        self.nvars = o

    def var(self, t, a, i):  # i ∈ {1, 2}
        return self.off[t] + 2 * a + (i - 1)

    def mono_Q(self, i, J):
        return tuple(sorted(self.var(t, a, i) for t, a in enumerate(J)))

    def f(self, T, J):
        F = self.F
        p = {self.mono_Q(1, J): F.one, self.mono_Q(2, J): F.one}
        c = T.get(J, F.zero)
        if c != F.zero:
            p[()] = F.neg(c)
        return p

    def mul(self, A, B):
        F = self.F
        out = {}
        for m1, c1 in A.items():
            for m2, c2 in B.items():
                m = tuple(sorted(m1 + m2))
                out[m] = F.add(out.get(m, F.zero), F.mul(c1, c2))
        return {m: c for m, c in out.items() if c != F.zero}

    def addto(self, A, B, scale=None):
        F = self.F
        for m, c in B.items():
            if scale is not None:
                c = F.mul(scale, c)
            v = F.add(A.get(m, F.zero), c)
            if v == F.zero:
                A.pop(m, None)
            else:
                A[m] = v
        return A


def deg(p):
    return max((len(m) for m in p), default=-1)


def verify_certificate(R, T, g):
    """renvoie (somme == 1, degré max des produits g_J f_J, nombre de termes)."""
    F = R.F
    S = {}
    D = -1
    nterms = 0
    for J, gJ in g.items():
        if not gJ:
            continue
        nterms += len(gJ)
        R.addto(S, R.mul(gJ, R.f(T, J)))
        D = max(D, deg(gJ) + R.d)
    return S == {(): F.one}, D, nterms


def balanced(R, g):
    """vrai si chaque monôme de chaque multiplicateur est équilibré (même nombre d'étiquettes 1 et 2 par mode)."""
    for gJ in g.values():
        for m in gJ:
            cnt = [[0, 0] for _ in range(R.d)]
            for v in m:
                t = max(t for t in range(R.d) if R.off[t] <= v)
                cnt[t][(v - R.off[t]) % 2] += 1
            if len({c[0] for c in cnt}) > 1 or len({c[1] for c in cnt}) > 1:
                return False
    return True


# ---------------------------------------------------------------- certificats de base (construits ici)
def cert_I3_det(F):
    """1 = −Σ f_aa − Σ_{a<b}(f_aa f_bb − f_ab f_ba) − det F, réparti (premier facteur) × (reste)."""
    fmt = [3, 3]
    R = Ring(F, fmt)
    T = {(a, a): F.one for a in range(3)}
    fj = {J: R.f(T, J) for J in indices(fmt)}
    g = {J: {} for J in indices(fmt)}
    m1 = F.neg(F.one)
    for a in range(3):
        R.addto(g[(a, a)], {(): m1})
    for a in range(3):
        for b in range(a + 1, 3):
            R.addto(g[(a, a)], fj[(b, b)], m1)
            R.addto(g[(a, b)], fj[(b, a)], F.one)
    for perm in itertools.permutations(range(3)):
        inv = sum(1 for i in range(3) for j in range(i + 1, 3) if perm[i] > perm[j])
        sgn = F.one if inv % 2 == 0 else m1
        rest = R.mul(fj[(1, perm[1])], fj[(2, perm[2])])
        R.addto(g[(0, perm[0])], rest, F.neg(sgn))
    return fmt, T, g


def cert_quadric(F, fmt, T, qterms):
    """lemme de la quadrique : q(T) = B(U,F) − q(F) quand B(T,·) = 0 ; qterms = [(J, K, c)]."""
    R = Ring(F, fmt)
    g = {J: {} for J in indices(fmt)}
    qT = F.zero
    for J, K, c in qterms:
        c = F.from_int(c)
        qT = F.add(qT, F.mul(c, F.mul(T.get(J, F.zero), T.get(K, F.zero))))
        R.addto(g[K], {R.mono_Q(1, J): c})
        R.addto(g[J], {R.mono_Q(1, K): c})
        R.addto(g[K], R.f(T, J), F.neg(c))
    # contrôle (ii) : B(T, e_L) = 0 pour tout L
    for L in indices(fmt):
        b = F.zero
        for J, K, c in qterms:
            c = F.from_int(c)
            if K == L:
                b = F.add(b, F.mul(c, T.get(J, F.zero)))
            if J == L:
                b = F.add(b, F.mul(c, T.get(K, F.zero)))
        assert b == F.zero, "B(T,·) ≠ 0"
    iv = F.inv(qT)
    for J in g:
        g[J] = {m: F.mul(iv, c) for m, c in g[J].items()}
    return g


def cert_I3_char2(F):
    fmt = [3, 3]
    T = {(a, a): F.one for a in range(3)}
    q = []
    for a in range(3):
        for b in range(a + 1, 3):
            q += [((a, a), (b, b), 1), ((a, b), (b, a), -1)]
    return fmt, T, cert_quadric(F, fmt, T, q)


def cert_W_char2(F):
    fmt = [2, 2, 2]
    T = W_tensor(F)

    def eps(*S):
        return tuple(1 if t in S else 0 for t in range(3))
    q = []
    for s in range(3):
        for t in range(s + 1, 3):
            q += [(eps(s), eps(t), 1), (eps(), eps(s, t), -1)]
    return fmt, T, cert_quadric(F, fmt, T, q)


def cert_W_from_draft(F, path):
    """relit le bloc « CERTIFICAT W Z 9 » du brouillon (fait de calcul que la preuve cite)."""
    txt = open(path, encoding="utf-8").read()
    blk = txt.split("CERTIFICAT W Z 9")[1].split("FIN")[0]
    fmt = [2, 2, 2]
    R = Ring(F, fmt)
    letters = {"x": (0, 1), "X": (0, 2), "y": (1, 1), "Y": (1, 2), "z": (2, 1), "Z": (2, 2)}
    g = {J: {} for J in indices(fmt)}
    for line in blk.strip().splitlines():
        lhs, rhs = line.split("=", 1)
        J = tuple(int(c) - 1 for c in lhs.strip()[2:-1].split(","))
        rhs = rhs.replace("- ", "-").replace("+ ", "+")
        for tok in rhs.split():
            sign = -1 if tok.startswith("-") else 1
            tok = tok.lstrip("+-")
            coef = 1
            mono = []
            for fac in tok.split("*"):
                if fac.isdigit():
                    coef *= int(fac)
                else:
                    t, i = letters[fac[0]]
                    mono.append(R.var(t, int(fac[1:]) - 1, i))
            R.addto(g[J], {tuple(sorted(mono)): F.from_int(sign * coef)})
    return fmt, W_tensor(F), g


# ---------------------------------------------------------------- transport (lemme 3.1)
def transport(F, fmt, T, parts, maps, basefmt, baseT, baseg):
    """parts : liste de listes de modes ; maps[s] : matrice n'_s × N_s, colonnes = (J_t)_{t∈parts[s]} en ordre lexicographique."""
    d = len(fmt)
    R = Ring(F, fmt)
    Rb = Ring(F, basefmt)
    m = len(parts)
    alphas = [list(itertools.product(*[range(fmt[t]) for t in P])) for P in parts]
    # contrôle : T' = (⊗A_s)(T^♭) == baseT
    Tp = {}
    for J, v in T.items():
        a = [alphas[s].index(tuple(J[t] for t in parts[s])) for s in range(m)]
        for b in itertools.product(*[range(n) for n in basefmt]):
            c = v
            for s in range(m):
                c = F.mul(c, maps[s][b[s]][a[s]])
            if c != F.zero:
                Tp[b] = F.add(Tp.get(b, F.zero), c)
    Tp = {k: x for k, x in Tp.items() if x != F.zero}
    assert Tp == {k: x for k, x in baseT.items() if x != F.zero}, "contraction ≠ tenseur de base"
    # images des variables
    img = {}
    for s in range(m):
        for b in range(basefmt[s]):
            for i in (1, 2):
                p = {}
                for ai, al in enumerate(alphas[s]):
                    c = maps[s][b][ai]
                    if c != F.zero:
                        mono = tuple(sorted(R.var(t, al[k], i) for k, t in enumerate(parts[s])))
                        R.addto(p, {mono: c})
                img[Rb.var(s, b, i)] = p
    cache = {}

    def phi_mono(mono):
        if mono not in cache:
            p = {(): F.one}
            for v in mono:
                p = R.mul(p, img[v])
            cache[mono] = p
        return cache[mono]

    phig = {}
    for b, gb in baseg.items():
        p = {}
        for mono, c in gb.items():
            R.addto(p, phi_mono(mono), c)
        phig[b] = p
    g = {}
    for J in indices(fmt):
        a = [alphas[s].index(tuple(J[t] for t in parts[s])) for s in range(m)]
        p = {}
        for b, pb in phig.items():
            c = F.one
            for s in range(m):
                c = F.mul(c, maps[s][b[s]][a[s]])
                if c == F.zero:
                    break
            if c != F.zero and pb:
                R.addto(p, pb, c)
        g[J] = p
    return R, g


# ---------------------------------------------------------------- cas A
def case_A(F, T, fmt):
    for P in bipartitions(len(fmt)):
        M, rows, cols = flattening(F, T, fmt, P)
        if rank(F, M) >= 3:
            Rr = independent_rows(F, M, 3)
            sub = [M[i] for i in Rr]
            Cc = independent_rows(F, transpose(sub), 3)
            M0 = [[M[i][j] for j in Cc] for i in Rr]
            M0i = inverse(F, M0)
            SR = [[F.one if k == i else F.zero for k in range(len(rows))] for i in Rr]
            SC = [[F.one if k == j else F.zero for k in range(len(cols))] for j in Cc]
            A1 = matmul(F, M0i, SR)
            Q = [t for t in range(len(fmt)) if t not in P]
            return [list(P), Q], [A1, SC]
    return None


# ---------------------------------------------------------------- forme normale 2×2×2 → W (recherche)
def to_W(F, X):
    """X : dict sur {0,1}^3. Renvoie (G1, G2, G3) avec (G1⊗G2⊗G3)X = W vérifié, ou None."""
    fmt = [2, 2, 2]
    if any(rank(F, flattening(F, X, fmt, [t])[0]) < 2 for t in range(3)):
        return None
    M = [[[X.get((a, b, k), F.zero) for b in range(2)] for a in range(2)] for k in range(2)]

    def comb(s, t):
        return [[F.add(F.mul(s, M[0][a][b]), F.mul(t, M[1][a][b])) for b in range(2)] for a in range(2)]
    # une forme quadratique binaire non nulle a au plus deux zéros projectifs : trois points suffisent
    pts = [(F.one, F.zero), (F.zero, F.one), (F.one, F.one)]
    s0t0 = next(((s, t) for s, t in pts if det2(F, comb(s, t)) != F.zero), None)
    if s0t0 is None:
        return None
    s0, t0 = s0t0
    s1, t1 = (F.zero, F.one) if s0 != F.zero else (F.one, F.zero)
    G = [[s0, t0], [s1, t1]]
    N1, N2 = comb(s0, t0), comb(s1, t1)
    N1i = inverse(F, N1)
    N = matmul(F, N1i, N2)
    tau = F.add(N[0][0], N[1][1])
    delta = det2(F, N)
    if F.char == 2:
        if tau != F.zero:
            return None
        lam = F.sqrt(delta)
    else:
        disc = F.sub(F.mul(tau, tau), F.mul(F.from_int(4), delta))
        if disc != F.zero:
            return None
        lam = F.mul(tau, F.inv(F.from_int(2)))
    Z = [[F.sub(N[a][b], lam if a == b else F.zero) for b in range(2)] for a in range(2)]
    if all(x == F.zero for r in Z for x in r):
        return None
    v = [F.one, F.zero] if (Z[0][0] != F.zero or Z[1][0] != F.zero) else [F.zero, F.one]
    Zv = [_dot(F, Z[0], v), _dot(F, Z[1], v)]
    P = [[Zv[0], v[0]], [Zv[1], v[1]]]
    G1 = matmul(F, inverse(F, P), N1i)
    S = [[F.zero, F.one], [F.one, F.zero]]
    G2 = matmul(F, S, transpose(P))
    G3 = matmul(F, [[F.one, F.zero], [F.neg(lam), F.one]], G)
    Y, _ = apply_maps(F, X, fmt, [G1, G2, G3])
    if Y != W_tensor(F):
        raise AssertionError("forme normale fausse")
    return G1, G2, G3


def projective_forms(F, rng, tries=6):
    if F.finite() and F.q <= 16:
        return [[F.one, F.zero]] + [[x, F.one] for x in F.elements()]
    base = [[F.one, F.zero], [F.zero, F.one], [F.one, F.one]]
    return base + [[F.rand(rng), F.rand(rng)] for _ in range(tries)]


def concise_maps(F, T, fmt):
    """λ_t : V_t → K^{r_t} inverse à gauche d'une base de U_t."""
    lams = []
    for t in range(len(fmt)):
        M, _, _ = flattening(F, T, fmt, [t])
        cols = transpose(M)
        basis_idx = independent_rows(F, cols)
        B = [cols[i] for i in basis_idx]           # r × n_t, lignes = vecteurs de base de U_t
        r = len(B)
        piv = independent_rows(F, transpose(B), r)  # r coordonnées où B est inversible
        Bs = [[B[k][j] for j in piv] for k in range(r)]   # r × r
        Bsi = inverse(F, transpose(Bs))           # coordonnées dans la base
        lam = [[F.zero] * fmt[t] for _ in range(r)]
        for k in range(r):
            for jj, j in enumerate(piv):
                lam[k][j] = Bsi[k][jj]
        lams.append(lam)
    return lams


def case_B_search(F, T, fmt, rng):
    """cherche (p, q, j) et des formes sur les autres modes donnant un 2×2×2 équivalent à W."""
    d = len(fmt)
    lams = concise_maps(F, T, fmt)
    Tt, rfmt = apply_maps(F, T, fmt, lams)
    active = [t for t in range(d) if rfmt[t] == 2]
    if len(active) < 3:
        return None
    forms = projective_forms(F, rng)
    for p, q, j in itertools.combinations(active, 3):
        others = [t for t in active if t not in (p, q, j)]
        for choice in itertools.product(forms, repeat=len(others)):
            maps = []
            for t in range(d):
                if t in (p, q, j):
                    maps.append([[F.one, F.zero], [F.zero, F.one]])
                elif t in others:
                    maps.append([choice[others.index(t)]])
                else:
                    maps.append([[F.one]])
            X, _ = apply_maps(F, Tt, rfmt, maps)
            X3 = {(J[p], J[q], J[j]): v for J, v in X.items()}
            Gs = to_W(F, X3)
            if Gs is None:
                continue
            G1, G2, G3 = Gs
            P1 = [p] + [t for t in range(d) if t not in (p, q, j)]
            # A_1 = (G1 λ_p) ⊗ ⊗_k (ℓ_k λ_k)
            lin = {p: matmul(F, G1, lams[p])}
            for t in P1[1:]:
                lin[t] = matmul(F, maps[t], lams[t])
            alph = list(itertools.product(*[range(fmt[t]) for t in P1]))
            A1 = [[F.zero] * len(alph) for _ in range(2)]
            for b in range(2):
                for ai, al in enumerate(alph):
                    c = lin[p][b][al[0]]
                    for k, t in enumerate(P1[1:]):
                        c = F.mul(c, lin[t][0][al[k + 1]])
                    A1[b][ai] = c
            return [P1, [q], [j]], [A1, matmul(F, G2, lams[q]), matmul(F, G3, lams[j])]
    return None


# ---------------------------------------------------------------- témoin moitié-moitié (force brute)
def witness_L(F, R, T):
    two_inv = F.inv(F.from_int(2))
    L = {(): F.one}
    for K in indices(R.fmt):
        tk = T.get(K, F.zero)
        for i in (1, 2):
            L[R.mono_Q(i, K)] = F.mul(tk, two_inv)
        for J in indices(R.fmt):
            L[tuple(sorted(R.mono_Q(1, K) + R.mono_Q(2, J)))] = F.mul(F.mul(tk, T.get(J, F.zero)), two_inv)
    return L


def check_witness(F, R, T, maxdeg):
    """nombre de violations L(m f_J) ≠ 0 sur tous les monômes m de degré ≤ maxdeg (sans graduation)."""
    L = witness_L(F, R, T)
    Js = indices(R.fmt)
    fs = [(R.mono_Q(1, J), R.mono_Q(2, J), T.get(J, F.zero)) for J in Js]
    viol = 0
    count = 0
    for dg in range(maxdeg + 1):
        for m in itertools.combinations_with_replacement(range(R.nvars), dg):
            Lm = L.get(m, F.zero)
            for q1, q2, tj in fs:
                count += 1
                s = F.add(L.get(tuple(sorted(m + q1)), F.zero), L.get(tuple(sorted(m + q2)), F.zero))
                s = F.sub(s, F.mul(tj, Lm))
                if s != F.zero:
                    viol += 1
    return count, viol


# ---------------------------------------------------------------- solveur gradué
def balanced_monos(R, kmax):
    """monômes équilibrés de bidegré (k1, k2), k1 + k2 ≤ kmax."""
    out = []
    for k1 in range(kmax + 1):
        for k2 in range(kmax + 1 - k1):
            per_mode = []
            for t, n in enumerate(R.fmt):
                opts = []
                for A in itertools.combinations_with_replacement(range(n), k1):
                    for B in itertools.combinations_with_replacement(range(n), k2):
                        opts.append(tuple(R.var(t, a, 1) for a in A) + tuple(R.var(t, b, 2) for b in B))
                per_mode.append(opts)
            for combo in itertools.product(*per_mode):
                out.append(tuple(sorted(sum(combo, ()))))
    return out


def solve_graded(F, R, T, k):
    """existe-t-il un certificat de degré ≤ k·d ? (multiplicateurs équilibrés, lemme 1.2)."""
    monos = balanced_monos(R, k - 1)
    cols = []
    for J in indices(R.fmt):
        fJ = R.f(T, J)
        for m in monos:
            cols.append({tuple(sorted(m + mm)): c for mm, c in fJ.items()})
    # élimination sur les colonnes (vecteurs creux indexés par monômes) ; cible = {(): 1}
    pivots = {}  # monôme pivot → vecteur réduit (pivot normalisé à 1)

    def reduce(v):
        v = dict(v)
        while True:
            hit = max((m for m in v if m in pivots), default=None)
            if hit is None:
                return v
            c = v[hit]
            for mm, cc in pivots[hit].items():
                nv = F.sub(v.get(mm, F.zero), F.mul(c, cc))
                if nv == F.zero:
                    v.pop(mm, None)
                else:
                    v[mm] = nv
    for v in cols:
        v = reduce(v)
        if v:
            m0 = max(v)
            iv = F.inv(v[m0])
            pivots[m0] = {mm: F.mul(iv, c) for mm, c in v.items()}
    return not reduce({(): F.one}), len(cols)


def solve_general(F, R, T, monos):
    """existe-t-il Σ g_J f_J = 1 avec g_J ∈ vect(monos) ? (aucune graduation)."""
    cols = []
    for J in indices(R.fmt):
        fJ = R.f(T, J)
        for m in monos:
            cols.append({tuple(sorted(m + mm)): c for mm, c in fJ.items()})
    pivots = {}

    def reduce(v):
        v = dict(v)
        while True:
            hit = max((m for m in v if m in pivots), default=None)
            if hit is None:
                return v
            c = v[hit]
            for mm, cc in pivots[hit].items():
                nv = F.sub(v.get(mm, F.zero), F.mul(c, cc))
                if nv == F.zero:
                    v.pop(mm, None)
                else:
                    v[mm] = nv
    for v in cols:
        v = reduce(v)
        if v:
            m0 = max(v)
            iv = F.inv(v[m0])
            pivots[m0] = {mm: F.mul(iv, c) for mm, c in v.items()}
    return not reduce({(): F.one}), len(cols)
