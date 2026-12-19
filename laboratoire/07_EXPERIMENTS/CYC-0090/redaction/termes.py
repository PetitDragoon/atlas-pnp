"""CYC-0090, rédaction : énumération des termes élémentaires depuis la définition de l'énoncé.

Écrit par le rédacteur sans reprendre le code des explorateurs.
Bibliothèque standard seulement, arithmétique exacte.

Conventions.
- Un point de F_2^n est un entier 0 <= z < 2^n ; le bit i de z est la coordonnée x_{i+1}.
- Une valeur complexe de la forme i^e est codée par l'exposant e dans {0, 1, 2, 3} ; la valeur 0 par None.
- Un terme élémentaire est g(x) = 1_A(x) i^{l(x)} (-1)^{q(x)}, avec A sous-espace affine non vide,
  l forme linéaire (valeur 0/1 lue comme entier), q polynôme de degré <= 2 (constante comprise).
  Valeur en x : i^{l(x) + 2 q(x)}, exposant l(x) + 2 q(x) mod 4.
- On normalise à un scalaire près : on divise par la valeur au premier point (plus petit entier) de A.
"""
from itertools import combinations

P = 1_000_000_009          # premier, P = 1 mod 4
I_MOD = None               # racine carrée de -1 modulo P, calculée plus bas


def _racine_moins_un(p):
    # p = 1 mod 4 : pour un non-résidu a, a^((p-1)/4) est une racine de -1
    for a in range(2, 1000):
        if pow(a, (p - 1) // 2, p) == p - 1:
            r = pow(a, (p - 1) // 4, p)
            assert r * r % p == p - 1
            return r
    raise RuntimeError


I_MOD = _racine_moins_un(P)
UNITE_MOD = [1, I_MOD, P - 1, P - I_MOD]          # i^e modulo P
UNITE_GAUSS = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # i^e en entiers de Gauss (re, im)


def bit(z, i):
    return (z >> i) & 1


def sous_espaces_lineaires(n):
    """Tous les sous-espaces linéaires de F_2^n, comme frozenset de points."""
    vus = {frozenset([0])}
    frontiere = [frozenset([0])]
    while frontiere:
        nouveaux = []
        for S in frontiere:
            for v in range(1, 2 ** n):
                if v not in S:
                    T = frozenset(S | {s ^ v for s in S})
                    if T not in vus:
                        vus.add(T)
                        nouveaux.append(T)
        frontiere = nouveaux
    return sorted(vus, key=lambda S: (len(S), sorted(S)))


def sous_espaces_affines(n):
    """Tous les sous-espaces affines non vides de F_2^n (frozenset de points)."""
    res = set()
    for S in sous_espaces_lineaires(n):
        for a in range(2 ** n):
            res.add(frozenset(a ^ s for s in S))
    return sorted(res, key=lambda S: (len(S), sorted(S)))


def est_affine(S):
    """Vrai si l'ensemble non vide S de points est un sous-espace affine (stable par a+b+c)."""
    S = set(S)
    if not S:
        return False
    L = list(S)
    for a in L:
        for b in L:
            for c in L:
                if a ^ b ^ c not in S:
                    return False
    return True


def monomes(n):
    """Monômes de degré <= 2 : (), (i,), (i, j)."""
    return [()] + [(i,) for i in range(n)] + list(combinations(range(n), 2))


def termes(n, reel=False):
    """Ensemble des termes élémentaires normalisés sur F_2^n.

    Renvoie une liste triée de tuples t de longueur 2^n, t[z] = exposant (0..3) ou None.
    Énumération littérale : toutes les parties affines A, toutes les formes linéaires l
    (l = 0 seulement si reel), tous les q de degré <= 2.
    """
    N = 2 ** n
    mons = monomes(n)
    # table des valeurs des monômes en chaque point
    val_mon = [[1 if all(bit(z, i) for i in m) else 0 for z in range(N)] for m in mons]
    # toutes les fonctions q : F_2^n -> F_2 de degré <= 2, comme listes de bits
    qs = set()
    for coeffs in range(2 ** len(mons)):
        q = [0] * N
        for k in range(len(mons)):
            if (coeffs >> k) & 1:
                vm = val_mon[k]
                q = [q[z] ^ vm[z] for z in range(N)]
        qs.add(tuple(q))
    formes = range(1) if reel else range(N)  # l_a(x) = a . x
    ls = [[bin(a & z).count("1") & 1 for z in range(N)] for a in formes]
    res = set()
    for A in sous_espaces_affines(n):
        pts = sorted(A)
        z0 = pts[0]
        for l in ls:
            for q in qs:
                e0 = (l[z0] + 2 * q[z0]) % 4
                t = [None] * N
                for z in pts:
                    t[z] = (l[z] + 2 * q[z] - e0) % 4
                res.add(tuple(t))
    return sorted(res, key=lambda t: tuple(-1 if e is None else e for e in t))


def vers_mod(t):
    """Vecteur modulo P d'un terme normalisé."""
    return [0 if e is None else UNITE_MOD[e] for e in t]


def vers_gauss(t):
    return [(0, 0) if e is None else UNITE_GAUSS[e] for e in t]


def est_terme(vec_gauss, index_termes):
    """vec_gauss : liste de (re, im) entiers ou Fractions. Vrai si c'est un multiple non nul d'un terme.

    index_termes : set des tuples normalisés.
    """
    from fractions import Fraction
    N = len(vec_gauss)
    nz = [z for z in range(N) if vec_gauss[z] != (0, 0)]
    if not nz:
        return False
    a, b = vec_gauss[nz[0]]
    n2 = a * a + b * b
    t = []
    for z in range(N):
        x, y = vec_gauss[z]
        if (x, y) == (0, 0):
            t.append(None)
            continue
        # (x + iy) / (a + ib) = (x + iy)(a - ib) / n2
        re = Fraction(x * a + y * b) / n2
        im = Fraction(y * a - x * b) / n2
        if (re, im) == (1, 0):
            t.append(0)
        elif (re, im) == (0, 1):
            t.append(1)
        elif (re, im) == (-1, 0):
            t.append(2)
        elif (re, im) == (0, -1):
            t.append(3)
        else:
            return False
    return tuple(t) in index_termes


if __name__ == "__main__":
    import sys, time
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    for n in range(1, nmax + 1):
        t0 = time.time()
        T = termes(n)
        R = termes(n, reel=True)
        formule = 2 ** n
        for j in range(1, n + 1):
            formule *= 2 ** j + 1
        formule_r = 2 ** n
        for j in range(0, n):
            formule_r *= 2 ** j + 1
        nA = len(sous_espaces_affines(n))
        print(f"n={n} : sous-espaces affines {nA} ; termes {len(T)} (formule 2^n prod(2^j+1) = {formule}) ;"
              f" termes réels {len(R)} (formule 2^n prod_(j<n)(2^j+1) = {formule_r}) ; {time.time() - t0:.1f} s")
        # les termes réels sont des termes, à valeurs dans {0, +-1}
        assert set(R) <= set(T)
        assert all(e in (None, 0, 2) for t in R for e in t)
