"""CYC-0090, rédaction : outils d'algèbre linéaire exacte et modulo P.

Principe du test (démontré dans la démonstration, section « Certificats ») :
- tous les vecteurs sont à coordonnées dans Z[i] ; on réduit par i -> I_MOD (P = 1 mod 4) ;
- un mineur m non nul de Z[i] avec |m|^2 < P ne s'annule pas modulo P (la norme de l'idéal noyau vaut P) ;
- quand tous les mineurs en jeu ont |m|^2 < P (borne de Hadamard), le rang modulo P de toute famille
  extraite est égal à son rang sur Q(i), donc sur C ; les décisions prises modulo P sont exactes ;
- chaque écriture trouvée est de plus revérifiée en rationnels de Gauss exacts (Fraction).
"""
from fractions import Fraction
from termes import P


def rref_mod(rows):
    """Forme échelonnée réduite modulo P. Renvoie (lignes, pivots) ; lève ValueError si la famille est liée."""
    rows = [list(r) for r in rows]
    piv = []
    out = []
    for r in rows:
        r = r[:]
        for (c, pr) in zip(piv, out):
            if r[c]:
                f = r[c]
                r = [(a - f * b) % P for a, b in zip(r, pr)]
        nz = next((c for c, a in enumerate(r) if a), None)
        if nz is None:
            raise ValueError("famille liée modulo P")
        inv = pow(r[nz], -1, P)
        r = [a * inv % P for a in r]
        # réduire les lignes précédentes
        new_out = []
        for pr in out:
            if pr[nz]:
                f = pr[nz]
                pr = [(a - f * b) % P for a, b in zip(pr, r)]
            new_out.append(pr)
        out = new_out + [r]
        piv.append(nz)
    return out, piv


def fabrique_cle(base_rows):
    """Renvoie une fonction t -> clé projective de l'image de t dans F_P^N / vect(base), ou None si l'image est nulle."""
    out, piv = rref_mod(base_rows)
    N = len(base_rows[0])
    libres = [c for c in range(N) if c not in piv]
    # pour chaque colonne libre c : r_c = t_c - sum_k t[piv_k] * out_k[c]
    coeffs = [[out[k][c] for k in range(len(piv))] for c in libres]
    pv = piv

    def cle(t):
        tp = [t[c] for c in pv]
        r = []
        for c, co in zip(libres, coeffs):
            s = t[c]
            for a, b in zip(tp, co):
                if a and b:
                    s -= a * b
            r.append(s % P)
        for idx, a in enumerate(r):
            if a:
                inv = pow(a, -1, P)
                return (idx,) + tuple(b * inv % P for b in r[idx + 1:])
        return None
    return cle


# ---------- arithmétique exacte dans Q(i) ----------

class G:
    """Rationnel de Gauss exact."""
    __slots__ = ("re", "im")

    def __init__(self, re, im=0):
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.re + o.re, s.im + o.im)

    __radd__ = __add__

    def __sub__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.re - o.re, s.im - o.im)

    def __rsub__(s, o):
        return G(o) - s

    def __mul__(s, o):
        o = o if isinstance(o, G) else G(o)
        return G(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)

    __rmul__ = __mul__

    def __truediv__(s, o):
        o = o if isinstance(o, G) else G(o)
        n = o.re * o.re + o.im * o.im
        return G((s.re * o.re + s.im * o.im) / n, (s.im * o.re - s.re * o.im) / n)

    def __neg__(s):
        return G(-s.re, -s.im)

    def __eq__(s, o):
        o = o if isinstance(o, G) else G(o)
        return s.re == o.re and s.im == o.im

    def __hash__(s):
        return hash((s.re, s.im))

    def iszero(s):
        return s.re == 0 and s.im == 0

    def __repr__(s):
        def f(x):
            return str(x)
        if s.im == 0:
            return f(s.re)
        if s.re == 0:
            return f(s.im) + "i"
        return "(" + f(s.re) + ("+" if s.im > 0 else "") + f(s.im) + "i)"


UNITE_G = [G(1), G(0, 1), G(-1), G(0, -1)]


def terme_vers_G(t):
    return [G(0) if e is None else UNITE_G[e] for e in t]


def resoudre_exact(cible, vecs):
    """Cherche c tel que cible = sum c_j vecs_j exactement sur Q(i). Renvoie la liste des c_j ou None.

    Élimination de Gauss exacte sur le système (N équations, len(vecs) inconnues).
    """
    N = len(cible)
    m = len(vecs)
    A = [[vecs[j][z] for j in range(m)] + [cible[z]] for z in range(N)]
    piv_cols = []
    row = 0
    for col in range(m):
        pr = next((r for r in range(row, N) if not A[r][col].iszero()), None)
        if pr is None:
            continue
        A[row], A[pr] = A[pr], A[row]
        inv = G(1) / A[row][col]
        A[row] = [a * inv for a in A[row]]
        for r in range(N):
            if r != row and not A[r][col].iszero():
                f = A[r][col]
                A[r] = [a - f * b for a, b in zip(A[r], A[row])]
        piv_cols.append(col)
        row += 1
    for r in range(row, N):
        if not A[r][m].iszero():
            return None
    if len(piv_cols) < m:
        return "lie"  # famille liée : la solution n'est pas unique
    c = [G(0)] * m
    for r, col in enumerate(piv_cols):
        c[col] = A[r][m]
    # vérification directe
    for z in range(N):
        s = G(0)
        for j in range(m):
            s = s + c[j] * vecs[j][z]
        assert s == cible[z]
    return c
