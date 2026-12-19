"""CYC-0090, contradicteur : outils écrits sans reprendre le code du rédacteur ni des explorateurs.

Bibliothèque standard, arithmétique exacte.

Conventions.
- Point de F_2^n : entier 0 <= z < 2^n, bit i = coordonnée x_{i+1}.
- Terme normalisé : tuple de longueur 2^n, valeur None (hors support) ou exposant e (valeur i^e),
  normalisé à e = 0 au plus petit point du support.

Énumération par PARAMÉTRAGE (et non par la définition littérale, pour croiser avec le rédacteur) :
pour chaque sous-espace affine A = a + B F_2^d (B injective), toutes les fonctions
u -> i^{l(u)} (-1)^{q(u)} avec l linéaire sur F_2^d et q quadratique sans constante sur F_2^d.
Équivalence avec la définition de l'énoncé : lemme 1.2 de la démonstration dans un sens ; dans
l'autre, u = L(x + a) avec L inverse à gauche de B prolonge le paramétrage en une application
affine de F_2^n, et la constante de l(L(x+a)) passe dans le scalaire et dans q (lemme 1.1).
Le programme vérifie de plus l'égalité des ensembles avec l'énumération du rédacteur (n <= 4).

Rang : clés modulo P2 = 998 244 353 (premier, = 1 mod 4), autre premier que le rédacteur.
Clé d'un vecteur t modulo vect(base) : coordonnées de t sur les colonnes non pivots après
élimination par une base échelonnée réduite, normalisées par la première non nulle.
"""
from fractions import Fraction
from itertools import combinations, product

P2 = 998_244_353


def _rac(p):
    for a in range(2, 10_000):
        if pow(a, (p - 1) // 2, p) == p - 1:
            r = pow(a, (p - 1) // 4, p)
            assert r * r % p == p - 1
            return r
    raise RuntimeError


I2 = _rac(P2)
U2 = [1, I2, P2 - 1, P2 - I2]


# ----------------------------------------------------------------- énumération
def lineaires(n):
    """Sous-espaces linéaires de F_2^n, chacun avec une base, par bases échelonnées réduites."""
    res = []
    for d in range(n + 1):
        for piv in combinations(range(n), d):
            # base échelonnée réduite : vecteur k a son pivot en piv[k] (bit le plus haut), zéros
            # aux autres pivots ; bits libres = bits < piv[k] qui ne sont pas des pivots
            libres = [[b for b in range(p) if b not in piv] for p in piv]
            for choix in product(*[range(2 ** len(l)) for l in libres]):
                base = []
                for p, l, c in zip(piv, libres, choix):
                    v = 1 << p
                    for j, b in enumerate(l):
                        if (c >> j) & 1:
                            v |= 1 << b
                    base.append(v)
                res.append(base)
    return res


def span(base):
    S = [0]
    for b in base:
        S = S + [s ^ b for s in S]
    return S


def affines(n):
    """(base, translatés) : chaque sous-espace affine une seule fois."""
    out = []
    for base in lineaires(n):
        S = span(base)
        vus = set()
        for a in range(2 ** n):
            if a in vus:
                continue
            coset = frozenset(a ^ s for s in S)
            vus |= coset
            out.append((min(coset), base))
    return out


def termes_param(n):
    N = 2 ** n
    res = set()
    for a, base in affines(n):
        d = len(base)
        pts = []
        for u in range(2 ** d):
            x = a
            for k in range(d):
                if (u >> k) & 1:
                    x ^= base[k]
            pts.append(x)
        quad = [(k,) for k in range(d)] + list(combinations(range(d), 2))
        for lc in range(2 ** d):
            for qc in range(2 ** len(quad)):
                t = [None] * N
                for u in range(2 ** d):
                    l = bin(lc & u).count("1") & 1
                    q = 0
                    for j, m in enumerate(quad):
                        if (qc >> j) & 1 and all((u >> k) & 1 for k in m):
                            q ^= 1
                    t[pts[u]] = (l + 2 * q) % 4
                z0 = min(pts)
                e0 = t[z0]
                res.add(tuple(None if e is None else (e - e0) % 4 for e in t))
    return sorted(res, key=lambda t: tuple(-1 if e is None else e for e in t))


def mod(t):
    return [0 if e is None else U2[e] for e in t]


def normalise(vals):
    """vals : liste d'exposants/None -> normalisé (ou None si nul)."""
    z0 = next((z for z, e in enumerate(vals) if e is not None), None)
    if z0 is None:
        return None
    e0 = vals[z0]
    return tuple(None if e is None else (e - e0) % 4 for e in vals)


# ----------------------------------------------------------------- algèbre modulo P2
def echelon(rows):
    """Base échelonnée réduite modulo P2 ; renvoie (lignes, pivots) ; None si liée."""
    out, piv = [], []
    for r in rows:
        r = [x % P2 for x in r]
        for c, pr in zip(piv, out):
            if r[c]:
                f = r[c]
                r = [(x - f * y) % P2 for x, y in zip(r, pr)]
        c0 = next((c for c, x in enumerate(r) if x), None)
        if c0 is None:
            return None
        inv = pow(r[c0], P2 - 2, P2)
        r = [x * inv % P2 for x in r]
        out = [[(x - pr[c0] * y) % P2 for x, y in zip(pr, r)] if pr[c0] else pr for pr in out]
        out.append(r)
        piv.append(c0)
    return out, piv


def cle_fn(base):
    e = echelon(base)
    if e is None:
        raise ValueError("base liée")
    out, piv = e
    N = len(base[0])
    nonpiv = [c for c in range(N) if c not in piv]
    M = [[out[k][c] for k in range(len(piv))] for c in nonpiv]

    def cle(t):
        tp = [t[c] for c in piv]
        res = []
        for c, col in zip(nonpiv, M):
            s = t[c] - sum(a * b for a, b in zip(tp, col))
            res.append(s % P2)
        for j, x in enumerate(res):
            if x:
                inv = pow(x, P2 - 2, P2)
                return (j,) + tuple(y * inv % P2 for y in res[j + 1:])
        return None
    return cle


def gauss_mod(v):
    """v : liste de (re, im) entiers -> modulo P2."""
    return [(a + b * I2) % P2 for a, b in v]


# ----------------------------------------------------------------- exact dans Q(i)
def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def cdiv(a, b):
    n = b[0] * b[0] + b[1] * b[1]
    return (Fraction(a[0] * b[0] + a[1] * b[1], 1) / n, Fraction(a[1] * b[0] - a[0] * b[1], 1) / n)


UG = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def exact(t):
    return [(Fraction(0), Fraction(0)) if e is None else (Fraction(UG[e][0]), Fraction(UG[e][1])) for e in t]


def resout(cible, vecs):
    """cible = sum c_j vecs_j dans Q(i)^N ; renvoie c (liste) si solution unique, 'lie' si famille liée, None sinon."""
    N, m = len(cible), len(vecs)
    A = [[vecs[j][z] for j in range(m)] + [cible[z]] for z in range(N)]
    zero = (Fraction(0), Fraction(0))
    r = 0
    pivc = []
    for c in range(m):
        p = next((i for i in range(r, N) if A[i][c] != zero), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = cdiv((Fraction(1), Fraction(0)), A[r][c])
        A[r] = [cmul(x, inv) for x in A[r]]
        for i in range(N):
            if i != r and A[i][c] != zero:
                f = A[i][c]
                A[i] = [(x[0] - cmul(f, y)[0], x[1] - cmul(f, y)[1]) for x, y in zip(A[i], A[r])]
        pivc.append(c)
        r += 1
    if any(A[i][m] != zero for i in range(r, N)):
        return None
    if len(pivc) < m:
        return "lie"
    c = [zero] * m
    for i, col in enumerate(pivc):
        c[col] = A[i][m]
    for z in range(N):
        s = (Fraction(0), Fraction(0))
        for j in range(m):
            p = cmul(c[j], vecs[j][z])
            s = (s[0] + p[0], s[1] + p[1])
        assert s == cible[z]
    return c


# ----------------------------------------------------------------- rang <= 3 (lemme des collisions)
def ecritures_courtes(cible_mod, TM, premiers=None):
    """Toutes les écritures à 1, 2, 3 termes de la cible (indices), avec g1 parmi `premiers` (défaut : tous).

    Rang 1 : cible proportionnelle à un terme. Deux termes : t dans vect(cible, g1) hors vect(g1).
    Trois termes : t, t' de même clé non nulle modulo vect(cible, g1) et de clés différentes modulo vect(g1).
    La liste des triplets n'est complète que s'il n'y a aucune écriture à au plus deux termes.
    """
    if premiers is None:
        premiers = range(len(TM))
    r1 = [j for j, t in enumerate(TM) if cle_fn([t])(cible_mod) is None]
    deux, trois = set(), set()
    for i in premiers:
        g = TM[i]
        if cle_fn([g])(cible_mod) is None:
            continue
        k1 = cle_fn([cible_mod, g])
        k2 = cle_fn([g])
        cl = {}
        for j, t in enumerate(TM):
            k = k1(t)
            if k is None:
                if k2(t) is not None:
                    deux.add(frozenset((i, j)))
            else:
                cl.setdefault(k, []).append(j)
        for mem in cl.values():
            if len(mem) < 2:
                continue
            sous = {}
            for j in mem:
                sous.setdefault(k2(TM[j]), []).append(j)
            if len(sous) > 1:
                gr = list(sous.values())
                for a in range(len(gr)):
                    for b in range(a + 1, len(gr)):
                        for j in gr[a]:
                            for jp in gr[b]:
                                trois.add(frozenset((i, j, jp)))
    return r1, deux, trois
