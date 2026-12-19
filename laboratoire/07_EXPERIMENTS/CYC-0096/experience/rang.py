"""CYC-0096 · expérience : rang sur la clôture algébrique, par arguments explicites.

1. Minorant par aplatissement : un mineur 3 x 3 non nul d'un aplatissement donne rang >= 3 sur
   toute extension (le rang d'un aplatissement ne change pas par extension des scalaires, vaut 1 sur
   un tenseur de rang 1 et est sous-additif).
2. Ensemble R_q(format) des tenseurs à coefficients dans F_q de rang <= 2 sur la clôture de F_q,
   par l'argument de Galois : si rang = 2 sur la clôture et que les deux termes diffèrent dans au
   moins 3 modes, la décomposition est unique (Kruskal), donc stable par le Frobenius : les deux
   termes sont dans F_q, ou conjugués dans F_{q^2}. S'ils diffèrent dans 2 modes au plus, T est une
   matrice de rang 2 tensorisée par des vecteurs, et le rang d'une matrice se lit sur F_q.
   Donc R_q = {x + y : x, y de rang <= 1 sur F_q} ∪ {z + Frob(z) : z de rang 1 sur F_{q^2}}.
3. Restriction : rang((A_1 ⊗ ... ⊗ A_d) T) <= rang(T) ; une contraction de rang 3 minore donc rang T.
4. Contrôle croisé pour 2 x 2 x 2 : T est hors de R_q si et seulement si T est concis et le
   discriminant b^2 - 4ac de det(s M_1 + t M_2) = a s^2 + b s t + c t^2 est nul.
"""

from itertools import product, combinations


def indices(fmt):
    return list(product(*[range(n) for n in fmt]))


def vect(T, fmt):
    return tuple(T.get(a, 0) for a in indices(fmt))


# ------------------------------------------------ algèbre linéaire sur F_q

def rang_mod(M, q):
    M = [list(r) for r in M]
    rg = 0
    nl, nc = len(M), len(M[0]) if M else 0
    for c in range(nc):
        piv = None
        for i in range(rg, nl):
            if M[i][c] % q:
                piv = i
                break
        if piv is None:
            continue
        M[rg], M[piv] = M[piv], M[rg]
        inv = pow(M[rg][c], q - 2, q)
        M[rg] = [(x * inv) % q for x in M[rg]]
        for i in range(nl):
            if i != rg and M[i][c] % q:
                f = M[i][c]
                M[i] = [(x - f * y) % q for x, y in zip(M[i], M[rg])]
        rg += 1
    return rg


def det3(M, q):
    a = M
    v = (a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1])
         - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0])
         + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]))
    return v % q


def aplatissements(fmt):
    """Bipartitions (S | complémentaire) avec 0 ∈ S, S propre."""
    d = len(fmt)
    out = []
    for k in range(1, d):
        for S in combinations(range(d), k):
            if 0 in S:
                out.append(S)
    return out


def matrice_aplatie(T, fmt, S):
    d = len(fmt)
    Sc = [t for t in range(d) if t not in S]
    lignes = list(product(*[range(fmt[t]) for t in S]))
    cols = list(product(*[range(fmt[t]) for t in Sc]))
    M = []
    for li in lignes:
        row = []
        for co in cols:
            al = [0] * d
            for t, x in zip(S, li):
                al[t] = x
            for t, x in zip(Sc, co):
                al[t] = x
            row.append(T.get(tuple(al), 0))
        M.append(row)
    return M, lignes, cols


def mineur3(T, fmt, q):
    """Cherche un mineur 3 x 3 non nul dans un aplatissement. Renvoie une description ou None."""
    for S in aplatissements(fmt):
        M, lignes, cols = matrice_aplatie(T, fmt, S)
        if len(M) < 3 or len(M[0]) < 3:
            continue
        if rang_mod(M, q) < 3:
            continue
        for I in combinations(range(len(M)), 3):
            for J in combinations(range(len(M[0])), 3):
                sub = [[M[i][j] for j in J] for i in I]
                dv = det3(sub, q)
                if dv:
                    return {"modes_lignes": list(S), "lignes": [list(lignes[i]) for i in I],
                            "colonnes": [list(cols[j]) for j in J], "det": dv}
    return None


def rangs_aplatissements(T, fmt, q):
    return [rang_mod(matrice_aplatie(T, fmt, S)[0], q) for S in aplatissements(fmt)]


# ------------------------------------------------ F_{q^2}

class Fq2:
    """F_q[s]/(s^2 - nu) pour q impair (nu non carré), F_2[s]/(s^2 + s + 1) pour q = 2."""

    def __init__(self, q):
        self.q = q
        if q == 2:
            self.nu = None
        else:
            carres = {(x * x) % q for x in range(q)}
            self.nu = min(x for x in range(1, q) if x not in carres)

    def elements(self):
        return [(a, b) for a in range(self.q) for b in range(self.q)]

    def mul(self, x, y):
        q = self.q
        a, b = x
        c, d = y
        if q == 2:
            return ((a * c + b * d) % 2, (a * d + b * c + b * d) % 2)
        return ((a * c + b * d * self.nu) % q, (a * d + b * c) % q)

    def trace(self, x):
        """x + Frob(x) ∈ F_q."""
        a, b = x
        if self.q == 2:
            return b % 2
        return (2 * a) % self.q


def vecteurs_proj(K, n, zero, un):
    """Représentants des droites de K^n : première coordonnée non nulle égale à 1."""
    out = []
    els = K
    for v in product(els, repeat=n):
        nz = [x for x in v if x != zero]
        if not nz:
            continue
        if nz[0] == un:
            out.append(v)
    return out


def ensemble_R(fmt, q):
    """Tous les tenseurs sur F_q (en tuple d'entrées) de rang <= 2 sur la clôture."""
    idx = indices(fmt)
    d = len(fmt)
    # rang 1 sur F_q (à scalaire près, puis tous les multiples)
    Fq = list(range(q))
    proj = [vecteurs_proj(Fq, n, 0, 1) for n in fmt]
    r1 = set()
    for vs in product(*proj):
        base = tuple(_prod_ent([vs[t][al[t]] for t in range(d)]) % q for al in idx)
        for lam in range(1, q):
            r1.add(tuple((lam * x) % q for x in base))
    zero = tuple(0 for _ in idx)
    r01 = list(r1) + [zero]
    R = set()
    for x in r01:
        for y in r01:
            R.add(tuple((a + b) % q for a, b in zip(x, y)))
    # z + Frob(z), z de rang 1 sur F_{q^2} : deux premiers facteurs normalisés, dernier libre
    K = Fq2(q)
    els = K.elements()
    projK = [vecteurs_proj(els, n, (0, 0), (1, 0)) for n in fmt[:-1]]
    derniers = [v for v in product(els, repeat=fmt[-1]) if any(x != (0, 0) for x in v)]
    for vs in product(*projK):
        # produit partiel sur les d-1 premiers modes
        part = {}
        for al in product(*[range(n) for n in fmt[:-1]]):
            x = (1, 0)
            for t in range(d - 1):
                x = K.mul(x, vs[t][al[t]])
            part[al] = x
        for w in derniers:
            R.add(tuple(K.trace(K.mul(part[al[:-1]], w[al[-1]])) for al in idx))
    return R


def _prod_ent(xs):
    p = 1
    for x in xs:
        p *= x
    return p


# ------------------------------------------------ 2 x 2 x 2 : discriminant

def concis_disc_nul(Tv, q):
    """Tv : tuple des 8 entrées d'un 2x2x2 dans l'ordre lexicographique (a,b,c)."""
    T = {al: Tv[k] for k, al in enumerate(indices((2, 2, 2)))}
    if any(r < 2 for r in rangs_aplatissements(T, (2, 2, 2), q)):
        return False
    M1 = [[T[(a, b, 0)] for b in range(2)] for a in range(2)]
    M2 = [[T[(a, b, 1)] for b in range(2)] for a in range(2)]
    A = M1[0][0] * M1[1][1] - M1[0][1] * M1[1][0]
    C = M2[0][0] * M2[1][1] - M2[0][1] * M2[1][0]
    B = M1[0][0] * M2[1][1] + M1[1][1] * M2[0][0] - M1[0][1] * M2[1][0] - M1[1][0] * M2[0][1]
    return (B * B - 4 * A * C) % q == 0


# ------------------------------------------------ contractions

def contracte(T, fmt, j, forme):
    """Contracte le mode j par la forme linéaire (liste de coefficients)."""
    d = len(fmt)
    out = {}
    for al, v in T.items():
        c = forme[al[j]]
        if c:
            be = al[:j] + al[j + 1:]
            out[be] = out.get(be, 0) + c * v
    fmt2 = fmt[:j] + fmt[j + 1:]
    return out, fmt2
