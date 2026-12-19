# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B test_D.py > sortie_test_D.txt
"""Énumération exhaustive des points : lemmes L1, L2, L3, L4, L5, L6, L7, L10.

Pour chaque semi-anneau fini et n = 1, 2 (n = 3 pour max |D| quand c'est faisable) :
- β(S) : taille maximale d'une famille irrédondante (x_i ≰ somme des autres) ;
- βc(S) : taille maximale d'une famille x_1..x_k avec x_i² ≰ ⊕_{j≠l} x_j x_l
  (condition nécessaire pour que les x_i soient les u_a d'indices de D(z)) ;
- max |D(z)| sur tous les points, avec un point qui l'atteint ;
- contrôles L2, L5 (toutes les f), L6 (préfixes), L7 (injectivité de T ↦ H ⊕ Σ_T u_a²), L10.
"""
import itertools
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import (FINIS, C3C3, MAT2, zmax, indices, us, H, fhat, Dset, points, u, NINF)


def beta(S):
    E = [x for x in S.elems if x != S.zero]
    best = 0
    for k in range(1, len(E) + 1):
        trouve = False
        for fam in itertools.combinations(E, k):
            if all(not S.le(x, S.somme(y for y in fam if y is not x and y != x)) for x in fam):
                trouve = True
                break
        if not trouve:
            break
        best = k
    return best


def beta_carre(S):
    E = [x for x in S.elems if x != S.zero]
    best = 0
    for k in range(1, len(E) + 1):
        trouve = False
        for fam in itertools.combinations(E, k):
            croises = S.somme(S.mul(fam[j], fam[l]) for j in range(k) for l in range(k) if j != l)
            if all(not S.le(S.mul(x, x), croises) for x in fam):
                trouve = True
                break
        if not trouve:
            break
        best = k
    return best


def swap(z, i):
    z = list(z)
    z[2 * i], z[2 * i + 1] = z[2 * i + 1], z[2 * i]
    return tuple(z)


def prefixes_D(S, z, n, h):
    """Recherche de D(z) par préfixes (L6) ; rend (D, nombre de tests)."""
    tests = 0
    trouve = []

    def U(p):
        return S.prod([z[2 * i + c] for i, c in enumerate(p)] +
                      [S.add(z[2 * i], z[2 * i + 1]) for i in range(len(p), n)])

    def test(p):
        nonlocal tests
        tests += 1
        x = U(p)
        return not S.le(S.mul(x, x), h)

    pile = [()] if test(()) else []
    while pile:
        p = pile.pop()
        if len(p) == n:
            trouve.append(p)
            continue
        for c in (0, 1):
            if test(p + (c,)):
                pile.append(p + (c,))
    return frozenset(trouve), tests


def analyse(S, n, complet=True):
    N = 2 ** n
    idx = indices(n)
    maxD, ex = -1, None
    familles = set()
    err = {"L2": 0, "L2fort": 0, "L5": 0, "L6": 0, "L10": 0, "L6tests": 0}
    collision = None
    nb_coll = 0
    nb = 0
    for z in points(S, n):
        nb += 1
        U = us(S, z, n)
        h = H(S, U)
        D = Dset(S, U, h)
        familles.add(D)
        if len(D) > maxD:
            maxD, ex = len(D), z
        if not complet:
            continue
        for a in D:
            if S.le(U[a], S.somme(U[b] for b in D if b != a)):
                err["L2"] += 1
            if S.le(U[a], S.somme(U[b] for b in idx if b != a)):
                err["L2fort"] += 1
        # L5 : toutes les f
        for k in range(N + 1):
            for supp in itertools.combinations(idx, k):
                v = fhat(S, U, h, supp)
                loc = fhat(S, U, h, [a for a in supp if a in D])
                if v != loc:
                    err["L5"] += 1
        # L6
        Dp, t = prefixes_D(S, z, n, h)
        if Dp != D:
            err["L6"] += 1
        if t > 2 * n * max(1, len(D)) + 1:
            err["L6tests"] += 1
        # L10
        for i in range(n):
            z2 = swap(z, i)
            U2 = us(S, z2, n)
            h2 = H(S, U2)
            D2 = Dset(S, U2, h2)
            img = frozenset(tuple(c ^ (j == i) for j, c in enumerate(a)) for a in D)
            if h2 != h or D2 != img:
                err["L10"] += 1
        # L7 : injectivité de T ↦ H ⊕ Σ_T u_a² sur les parties de D
        vus = {}
        Dl = sorted(D)
        for k in range(len(Dl) + 1):
            for T in itertools.combinations(Dl, k):
                v = fhat(S, U, h, T)
                if v in vus:
                    nb_coll += 1
                    if collision is None:
                        collision = (z, vus[v], T, v)
                else:
                    vus[v] = T
    return dict(nb=nb, maxD=maxD, ex=ex, familles=familles, err=err, collision=collision, nb_coll=nb_coll)


def coherents(S, n):
    """L1 : points cohérents."""
    pb = 0
    idx = indices(n)
    for w in idx:
        z = tuple(S.one if w[i] == c else S.zero for i in range(n) for c in (0, 1))
        U = us(S, z, n)
        h = H(S, U)
        if any(U[a] != (S.one if a == w else S.zero) for a in idx) or h != S.zero:
            pb += 1
        for k in range(len(idx) + 1):
            for supp in itertools.combinations(idx, k):
                if fhat(S, U, h, supp) != (S.one if w in supp else S.zero):
                    pb += 1
    # sommes booléennes de H et G_a
    for a in idx:
        sH = S.zero
        sG = S.zero
        for w in idx:
            z = tuple(S.one if w[i] == c else S.zero for i in range(n) for c in (0, 1))
            U = us(S, z, n)
            h = H(S, U)
            sH = S.add(sH, h)
            sG = S.add(sG, fhat(S, U, h, [a]))
        if sH != S.zero or sG != S.one:
            pb += 1
    return pb


def montrer(x):
    if isinstance(x, frozenset):
        return "{" + ",".join(map(str, sorted(x))) + "}"
    return str(x)


if __name__ == "__main__":
    print("== L1 : points cohérents, n = 0..3 ==")
    for S in FINIS + [zmax(range(-2, 3)), MAT2]:
        print(f"{S.nom:8s}", [coherents(S, n) for n in range(4)], "(nombre d'écarts par n)")

    print("\n== β, βc, max|D| ; contrôles L2 L5 L6 L7 L10 (exhaustifs) ==")
    for S in FINIS + [C3C3, MAT2]:
        b, bc = beta(S), beta_carre(S)
        print(f"\n{S.nom}  |S|={len(S.elems)}  β={b}  βc={bc}")
        for n in (1, 2):
            r = analyse(S, n)
            ex = tuple(montrer(x) for x in r["ex"])
            print(f"  n={n} points={r['nb']} max|D|={r['maxD']} atteint en z={ex}")
            print(f"     familles D distinctes : {len(r['familles'])} ; écarts {r['err']}")
            print(f"     L7 collisions (T≠T' ⊆ D, même valeur) : {r['nb_coll']}")
            if r["collision"]:
                z, T1, T2, v = r["collision"]
                print(f"     exemple : z={tuple(montrer(x) for x in z)} T={T1} T'={T2} valeur={montrer(v)}")
        if len(S.elems) ** 6 <= 300000:
            r = analyse(S, 3, complet=False)
            print(f"  n=3 points={r['nb']} max|D|={r['maxD']} (seul le maximum est calculé)")

    print("\n== ℤ_max sur la fenêtre {-∞,-3..3} : D(z) non vide ssi Z_{i,0} ≠ Z_{i,1} pour tout i ==")
    Z = zmax(range(-3, 4))
    for n in (1, 2):
        ecarts = 0
        tot = 0
        for z in points(Z, n):
            tot += 1
            U = us(Z, z, n)
            h = H(Z, U)
            D = Dset(Z, U, h)
            pred = all(z[2 * i] != z[2 * i + 1] for i in range(n))
            attendu = frozenset([tuple(0 if z[2 * i] > z[2 * i + 1] else 1 for i in range(n))]) if pred else frozenset()
            if D != attendu:
                ecarts += 1
        print(f"  n={n} points={tot} écarts à la description={ecarts}")
