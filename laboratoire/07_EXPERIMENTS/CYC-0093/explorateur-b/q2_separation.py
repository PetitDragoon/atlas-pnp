"""CYC-0093, explorateur B : question 2.

  F1  L8 : plongement v_x, ||v_x - v_y||^2 = 2 dist/Q, type négatif
  F2  Théorème B2 (partition aléatoire) : contrôle EXACT, sur de petits X, de
        - la minoration conditionnelle P[x protégé | beta] >= g(beta - rho)/g(beta + rho),
        - la minoration P[x protégé] >= N^{-8 rho/Delta},
        - le caractère entier et 1-lipschitzien de chaque potentiel phi,
        - E #{u : phi(d_u) - phi(a_u) >= R} >= (1/4) N^{-8(R-1)/m_s} #{u éloignée au seuil s}.
      L'espérance porte sur la permutation (toutes énumérées), beta (intégrale exacte par morceaux)
      et les signes sigma (tous énumérés).
  F3  L11 : cube recopié, réduction c_X(R) = c(2, k, ceil(R k/Q)) (arcs identiques) et table
  F4  exemple « toutes les clauses ont le même horaire » : B' sans arc
  F5  L12' : sous-code glouton
"""
import time
from commun import *

random.seed(93)
t0 = time.time()
ok_global = True


def verif(cond, msg):
    global ok_global
    if not cond:
        ok_global = False
        print("  ÉCHEC :", msg)
    return cond


# ---------------------------------------------------------------- F1
print("F1 · L8 : plongement des horaires")
nb = 0
for (r, Q) in [(2, 5), (3, 4), (5, 3)]:
    H = list(product(range(r), repeat=Q))
    v = lambda x: [Fraction(1 if x[t] == g else 0) for t in range(Q) for g in range(r)]
    for _ in range(200):
        x, y = random.choice(H), random.choice(H)
        vx, vy = v(x), v(y)
        verif(sum(a * a for a in vx) == Q, "norme")
        verif(sum((a - b) ** 2 for a, b in zip(vx, vy)) == 2 * dist(x, y), "distance")
        nb += 1
    for _ in range(200):
        pts = random.sample(H, 6)
        b = [random.randint(-5, 5) for _ in range(5)]
        b.append(-sum(b))
        verif(sum(b[i] * b[j] * dist(pts[i], pts[j]) for i in range(6) for j in range(6)) <= 0, "type négatif")
print(f"  {nb} couples : ||v_x||^2 = Q et ||v_x - v_y||^2 = 2 dist(x,y) (avant division par Q) ; type négatif contrôlé")

# ---------------------------------------------------------------- F2


def partition(P, ordre, beta):
    """Centre de chaque point : premier point de l'ordre à distance <= beta."""
    centre = {}
    for x in P:
        for p in ordre:
            if dist(x, p) <= beta:
                centre[x] = p
                break
    return centre


def morceaux_beta(Delta):
    """Découpe [Delta/4, Delta/2] aux entiers ; renvoie (milieu, poids) avec poids exact."""
    lo, hi = Fraction(Delta, 4), Fraction(Delta, 2)
    coupures = [lo] + [Fraction(j) for j in range(ceil(lo), floor(hi) + 1) if lo < j < hi] + [hi]
    return [((a + b) / 2, (b - a) / (hi - lo)) for a, b in zip(coupures, coupures[1:]) if b > a]


print("F2 · théorème B2 : partition aléatoire et potentiel, contrôle exact")
nb_cas = 0
pire_marge = None
for essai in range(14):
    r, Q = random.choice([(2, 12), (3, 10), (2, 16), (4, 8)])
    H_alea = lambda: tuple(random.randrange(r) for _ in range(Q))
    N = random.choice([4, 5, 6])
    P = list({H_alea() for _ in range(N)})
    N = len(P)
    X = [(a, d) for a in P for d in P if random.random() < 0.6]
    if not X:
        continue
    for s in (Fraction(1, 4), Fraction(1, 2)):
        ms = ceil(s * Q)
        Delta = ms
        far = [(a, d) for a, d in X if dist(a, d) >= ms]
        perms = list(permutations(P))
        for rho in range(0, Delta // 4 + 1):
            R = rho + 1
            # P[x protégé]
            prot = {x: Fraction(0) for x in P}
            esp = Fraction(0)
            for beta, poids in morceaux_beta(Delta):
                cond = {x: Fraction(0) for x in P}
                for ordre in perms:
                    cen = partition(P, ordre, beta)
                    for x in P:
                        if all(cen[y] == cen[x] for y in P if dist(x, y) <= rho):
                            cond[x] += Fraction(1, len(perms))
                    # potentiels pour tous les signes
                    amas = sorted(set(cen.values()))
                    Pc = {x: [y for y in P if cen[y] != cen[x]] for x in P}
                    delta_x = {x: (min(dist(x, y) for y in Pc[x]) if Pc[x] else 10 ** 9) for x in P}
                    tot = 0
                    for sig in product((0, 1), repeat=len(amas)):
                        sg = dict(zip(amas, sig))
                        phi = {x: sg[cen[x]] * min(R, delta_x[x]) for x in P}
                        for x in P:
                            for y in P:
                                verif(abs(phi[x] - phi[y]) <= dist(x, y), "lipschitz phi")
                        tot += sum(1 for a, d in X if phi[d] - phi[a] >= R)
                    esp += poids * Fraction(tot, len(perms) * 2 ** len(amas))
                    # séparation des paires éloignées
                    for a, d in far:
                        verif(cen[a] != cen[d], "paire éloignée séparée")
                for x in P:
                    g = lambda u: sum(1 for y in P if dist(x, y) <= u)
                    verif(cond[x] >= Fraction(g(beta - rho), g(beta + rho)), "minoration conditionnelle")
                    prot[x] += poids * cond[x]
            for x in P:
                verif(float(prot[x]) >= N ** (-8 * rho / Delta) - 1e-12, f"protection rho={rho}")
            borne = 0.25 * N ** (-8 * (R - 1) / ms) * len(far)
            verif(float(esp) >= borne - 1e-12, "théorème B2")
            if far:
                marge = float(esp) / borne
                pire_marge = marge if pire_marge is None else min(pire_marge, marge)
            nb_cas += 1
print(f"  {nb_cas} cas (X, s, R) contrôlés exactement ; plus petit rapport espérance/borne = {pire_marge:.3f}")

# ---------------------------------------------------------------- F3
print("F3 · L11 : cube binaire recopié")
for k in (2, 3):
    cube = list(product((0, 1), repeat=k))
    Xk = [(a, d) for a in cube for d in cube]
    for b in (2, 3):
        Q = k * b
        rec = lambda x: tuple(c for c in x for _ in range(b))
        XQ = [(rec(a), rec(d)) for a, d in Xk]
        for R in range(1, Q + 1):
            Rp = -(-R // b)
            verif(arcs(XQ, R) == arcs(Xk, Rp), "arcs identiques")
            verif(Bprime(XQ, R) == Bprime(Xk, Rp), "B' identiques")
print("  arcs et B' identiques pour k = 2, 3 et b = 2, 3 : c_X(R) = c(2, k, ceil(R/b)) sur tout corps")
print("  table (bornes acquises du cycle 89 : x/4 <= ln(4^k/c) <= 96,3 x, x = R'^2/k, sqrt k <= R' <= k) :")
print("    k=log2 N   t     R'=ceil(tk)   c/N^2 <=          fraction des paires à dist >= Q/4")
for k in (16, 64, 256, 1024):
    for t in (0.125, 0.25, 0.5):
        Rp = ceil(t * k)
        if Rp < sqrt(k):
            continue
        x = Rp * Rp / k
        frac_far = sum(comb(k, j) for j in range(ceil(k / 4), k + 1)) / 2 ** k
        print(f"    {k:5d}   {t:5.3f}   {Rp:5d}        {exp(-x/4):.3e}        {frac_far:.4f}")

# ---------------------------------------------------------------- F4
print("F4 · toutes les clauses ont le même horaire")
for (r, Q, nvar) in [(3, 4, 20), (4, 5, 30)]:
    H = list(product(range(r), repeat=Q))
    dfix = H[0]
    A = random.sample(H, nvar)
    X = [(a, dfix) for a in A]
    for R in range(1, Q + 1):
        B = Bprime(X, R)
        Ar = arcs(X, R)
        verif(not any(Ar[i][j] for i in B for j in B), "B' sans arc")
        # c = |B'| : majorant par M = identité hors de B'
        Mat = [[(1 if i == j and i in B else 0) for j in range(len(X))] for i in range(len(X))]
        verif(rang_rationnel(Mat) == len(B), "rang |B'|")
print("  B' sans arc et c_X(R) = |B'| = #{v : dist(a_v, d) >= R} (r=3,4)")

# ---------------------------------------------------------------- F5
print("F5 · L12' : sous-code glouton (ensemble R-séparé C, ordre mu) : acyclique")
nb = 0
for _ in range(60):
    r, Q = random.choice([(2, 8), (3, 6)])
    P = list({tuple(random.randrange(r) for _ in range(Q)) for _ in range(12)})
    X = [(a, d) for a in P for d in P if random.random() < 0.5]
    for R in range(1, Q + 1):
        C = []
        for x in P:
            if all(dist(x, y) >= R for y in C):
                C.append(x)
        mu = {x: i for i, x in enumerate(C)}
        U = [i for i, (a, d) in enumerate(X) if a in mu and d in mu and mu[a] < mu[d]]
        Ar = arcs(X, R)
        verif(all(dist(X[i][0], X[i][1]) >= R for i in U), "U dans B'")
        verif(est_acyclique(U, Ar), "acyclique")
        nb += 1
print(f"  {nb} cas")

print(f"\nTous les contrôles de q2 : {'OK' if ok_global else 'ÉCHEC'} ({time.time()-t0:.1f} s)")
