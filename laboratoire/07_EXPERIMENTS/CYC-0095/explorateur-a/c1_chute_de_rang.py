"""C1 · Chute de rang, absorption à plusieurs lignes, critère d'interpolation.

Contrôles exacts (fractions) :
 (a) théorème 1 : ord_t det N >= k - rang N(t), sur des matrices construites
     avec N(0) = I, deg <= R et N(t0) de rang prescrit ;
 (b) théorème 2 : rang N(t) <= somme_h min(k_h, d_h + L_h) sur des tirages ;
 (c) proposition 4 : la borne floor(kR/(k-d)) est atteinte, sans perte de
     variable, par N = U diag(A_i) U^{-1} ; et le cas k = 2 par (c - p)(c + p) ;
 (d) lemme 6 : critère d'interpolation de Lagrange en 0.
Usage : python3 -B c1_chute_de_rang.py
"""
import random
from fractions import Fraction as Fr
from outils import (pnorm, padd, pmul, pscal, peval, pdeg, ordre_racine, prod_facteurs,
                    rang, inverse, pmat_eval, pmat_det)

random.seed(95001)
ok = True


def rnd(a=3):
    return Fr(random.randint(-a, a))


# (a) chute de rang
nb = 0
for essai in range(300):
    k = random.randint(2, 4)
    R = random.randint(1, 3)
    d = random.randint(0, k - 1)
    t0 = Fr(random.choice([1, 2, 3, -1, -2]), random.choice([1, 2, 3]))
    # K de rang d
    A = [[rnd() for _ in range(d)] for _ in range(k)]
    B = [[rnd() for _ in range(k)] for _ in range(d)]
    K = [[sum((A[i][l] * B[l][j] for l in range(d)), Fr(0)) for j in range(k)] for i in range(k)]
    # N(T) = I + (T/t0)(K - I) + T(T - t0) Z(T), deg Z <= R - 2
    N = []
    for i in range(k):
        ligne = []
        for j in range(k):
            p = [Fr(1 if i == j else 0)]
            p = padd(p, [Fr(0), (K[i][j] - (1 if i == j else 0)) / t0])
            if R >= 2:
                z = [rnd() for _ in range(R - 1)]
                p = padd(p, pmul(pmul([Fr(0), Fr(1)], [-t0, Fr(1)]), z))
            ligne.append(pnorm(p))
        N.append(ligne)
    assert all(peval(N[i][j], 0) == (1 if i == j else 0) for i in range(k) for j in range(k))
    D = pmat_det(N, k * R)
    assert peval(D, 0) == 1
    rk = rang(pmat_eval(N, t0))
    m = ordre_racine(D, t0)
    if m < k - rk:
        ok = False
        print("ECHEC (a)", k, R, d, t0, rk, m)
    nb += 1
print(f"(a) chute de rang : {nb} matrices, ord_t0 det N >= k - rang N(t0) partout : {ok}")

# (b) borne de rang du modèle en un point
okb = True
for essai in range(400):
    k = random.randint(2, 6)
    ng = random.randint(1, 3)
    grp = [random.randrange(ng) for _ in range(k)]           # groupe de la colonne v_j
    alpha = [random.randrange(ng + 1) for _ in range(k)]     # groupe de la clause de la ligne i (ng = groupe sans colonne)
    dims = [random.randint(0, 2) for _ in range(ng)]
    # espace R_h : d_h vecteurs aléatoires sur les colonnes du groupe h
    cols = {h: [j for j in range(k) if grp[j] == h] for h in range(ng)}
    base = {h: [[rnd() for _ in cols[h]] for _ in range(dims[h])] for h in range(ng)}
    N = []
    for i in range(k):
        ligne = [Fr(0)] * k
        for h in range(ng):
            if h == alpha[i]:
                for j in cols[h]:
                    ligne[j] = rnd()                          # case libre
            else:
                coef = [rnd() for _ in range(dims[h])]
                for a, j in enumerate(cols[h]):
                    ligne[j] = sum((coef[l] * base[h][l][a] for l in range(dims[h])), Fr(0))
        N.append(ligne)
    borne = sum(min(len(cols[h]), dims[h] + sum(1 for i in range(k) if alpha[i] == h)) for h in range(ng))
    if rang(N) > borne:
        okb = False
        print("ECHEC (b)")
print(f"(b) rang N(t) <= somme_h min(k_h, d_h + L_h) : 400 tirages : {okb}")
ok = ok and okb

# (c) atteinte de floor(kR/(k-d)) sans perte
okc = True
for (k, d, R) in [(2, 1, 1), (2, 1, 2), (2, 1, 3), (3, 1, 1), (3, 1, 2), (3, 2, 1), (3, 2, 2), (4, 2, 2), (4, 3, 1), (4, 1, 3)]:
    m = (k * R) // (k - d)
    pts = [Fr(i + 1) for i in range(m)]
    # racines des A_i : répartition circulaire ; chaque point reçoit k-d racines
    Z = [[] for _ in range(k)]
    cible = [k - d] * m
    paires = [(i, t) for t in range(m) for i in range(k)]
    # glouton : au point t, les k-d indices i les moins chargés
    for t in range(m):
        ordre = sorted(range(k), key=lambda i: len(Z[i]))
        for i in ordre[:k - d]:
            Z[i].append(pts[t])
    assert all(len(z) <= R for z in Z), (k, d, R, Z)
    A = [prod_facteurs(z) for z in Z]
    # U rationnelle tirée jusqu'à ce que les diagonales soient non nulles en tous les points
    for essai in range(200):
        U = [[Fr(random.randint(-3, 3)) for _ in range(k)] for _ in range(k)]
        if rang(U) < k:
            continue
        V = inverse(U)
        N = []
        for i in range(k):
            ligne = []
            for j in range(k):
                p = [Fr(0)]
                for l in range(k):
                    p = padd(p, pscal(U[i][l] * V[l][j], A[l]))
                ligne.append(p)
            N.append(ligne)
        diag_ok = all(peval(N[i][i], t) != 0 for i in range(k) for t in pts)
        if diag_ok:
            break
    else:
        okc = False
        print("pas de U trouvée", k, d, R)
        continue
    assert all(peval(N[i][j], 0) == (1 if i == j else 0) for i in range(k) for j in range(k))
    assert max(pdeg(N[i][j]) for i in range(k) for j in range(k)) <= R
    rangs = [rang(pmat_eval(N, t)) for t in pts]
    bon = all(r == d for r in rangs) and diag_ok
    okc = okc and bon
    print(f"(c) k={k} d={d} R={R} : {m} points de rang {d} (borne floor(kR/(k-d)) = {m}), diagonales non nulles : {bon} ; U = {[[int(x) for x in l] for l in U]}")

# cas k = 2 explicite : c = (A + B)/2, p = (B - A)/2, N = [[c, p], [p, c]]
for R in [1, 2, 3, 4]:
    ra = [Fr(i + 1) for i in range(R)]
    rb = [Fr(-(i + 1)) for i in range(R)]
    Ap, Bp = prod_facteurs(ra), prod_facteurs(rb)
    c = pscal(Fr(1, 2), padd(Ap, Bp))
    p = pscal(Fr(1, 2), padd(Bp, pscal(-1, Ap)))
    N = [[c, p], [p, c]]
    D = pmat_det(N, 2 * R)
    pts = ra + rb
    bon = (peval(p, 0) == 0 and peval(c, 0) == 1 and all(rang(pmat_eval(N, t)) == 1 for t in pts)
           and all(peval(c, t) != 0 for t in pts) and pdeg(D) == 2 * R)
    okc = okc and bon
    print(f"(c') k=2, R={R} : 2R = {2*R} points de rang 1, coefficient propre non nul : {bon}")
ok = ok and okc

# (d) critère d'interpolation
okd = True


def lagr0(Y):
    """Poids l_t(0) de l'extrapolation en 0 sur Y."""
    w = {}
    for t in Y:
        v = Fr(1)
        for s in Y:
            if s != t:
                v *= s / (s - t)
        w[t] = v
    return w


for essai in range(200):
    R = random.randint(1, 4)
    X = random.sample([Fr(a, b) for a in range(-6, 7) if a != 0 for b in (1, 2, 3)], R + 3)
    X = list(dict.fromkeys(X))
    if len(X) < R + 1:
        continue
    P = [Fr(random.choice([0, 1]))] + [rnd() for _ in range(R)]
    for Y in [random.sample(X, R + 1) for _ in range(4)]:
        w = lagr0(Y)
        if sum((w[t] * peval(P, t) for t in Y), Fr(0)) != P[0]:
            okd = False
        if any(w[t] == 0 for t in Y) or sum(w.values()) != 1:
            okd = False
print(f"(d) extrapolation en 0 sur tout (R+1)-sous-ensemble, poids non nuls de somme 1 : {okd}")
ok = ok and okd
print("C1 :", "SUCCES" if ok else "ECHEC")
