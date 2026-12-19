#!/usr/bin/env python3
"""CYC-0093, contrôles indépendants de l'auditeur (8 décembre 2026).

Bibliothèque standard seulement. Écrit sans relire experience_v2.py ni tests_adverses.py.
A1  Rang minimal exact sur F_2 et F_3 (énumération de toutes les M admissibles) contre :
    lemme 1 (plus grand ensemble sans cycle), théorème 4, proposition 10, théorème 14,
    proposition 21, proposition 31 (horaire de clause unique). Teste « sur tout corps ».
A2  Lemme 13 et théorème 14 : probabilités exactes (Fractions) par une méthode distincte :
    pour chaque permutation, β est intégré entre ses points de rupture ; l'espérance de
    |U(ψ)| est calculée avec la loi exacte de l'ordre des morceaux (1/(k+1)).
A3  Constantes des théorèmes 26 à 29, des propositions 7, 31, 32, du corollaire 9.
A4  Lemme 22 sur le graphe de Heawood : accord maximal exhaustif.
A5  Proposition 30 : construction rejouée pour n = 1 à 80.
A6  Théorème 29 : construction gloutonne rejouée (équilibre, h ≤ T + 2), ordres adverses.
A7  Proposition 18 (i) : correspondance des arcs et de la diagonale (cube recopié).
"""
import itertools, math, random, sys, time
from fractions import Fraction as Fr

T0 = time.time()
ECHECS = []
NB = [0]

def ok(cond, msg):
    NB[0] += 1
    print(("  [OK] " if cond else "  [ÉCHEC] ") + msg)
    if not cond:
        ECHECS.append(msg)

def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)

# ---------------------------------------------------------------- A1
def rang_mod(rows, p):
    m = [list(r) for r in rows]
    rk, ncol = 0, len(m[0]) if m else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(m)) if m[i][c] % p), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][c], p - 2, p)
        m[rk] = [(v * inv) % p for v in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][c] % p:
                f = m[i][c]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk

def support(X, R):
    S = []
    for i, u in enumerate(X):
        for j, w in enumerate(X):
            if dist(u[1], w[0]) <= R - 1:   # arc u -> w, ou diagonale si i = j
                S.append((i, j))
    return S

def rang_min(X, R, p):
    S = support(X, R)
    k = len(X)
    best = k
    for vals in itertools.product(range(p), repeat=len(S)):
        Mt = [[(1 if i == j else 0) for j in range(k)] for i in range(k)]
        for (i, j), v in zip(S, vals):
            Mt[i][j] = (Mt[i][j] - v) % p
        best = min(best, rang_mod(Mt, p))
        if best == 0:
            break
    return best, len(S)

def acyclique(X, R, idx):
    # sans cycle orienté (arcs u != w) et diagonale nulle requise
    for i in idx:
        if dist(X[i][0], X[i][1]) < R:
            return False
    succ = {i: [j for j in idx if j != i and dist(X[i][1], X[j][0]) <= R - 1] for i in idx}
    etat = {}
    def dfs(v):
        etat[v] = 1
        for w in succ[v]:
            if etat.get(w) == 1:
                return False
            if w not in etat and not dfs(w):
                return False
        etat[v] = 2
        return True
    return all(dfs(v) for v in idx if v not in etat)

def plus_grand_sans_cycle(X, R):
    n = len(X)
    for k in range(n, -1, -1):
        for idx in itertools.combinations(range(n), k):
            if acyclique(X, R, idx):
                return k
    return 0

def rho2(m, R):
    if R > m:
        return Fr(0)
    return Fr(sum(math.comb(2 * m, j) for j in range(m + R, 2 * m + 1)), 4 ** m)

def rho_pi(m, R, pi):
    loi = {0: Fr(1)}
    for _ in range(m):
        nl = {}
        for v, pr in loi.items():
            for st, q in ((1, pi), (-1, pi), (0, 1 - 2 * pi)):
                nl[v + st] = nl.get(v + st, 0) + pr * q
        loi = nl
    return sum((pr for v, pr in loi.items() if v >= R), Fr(0))

def pi_r(r):
    k = r // 2
    return Fr(k * (r - k), r * (r - 1))

def A1():
    print("=== A1 · rang minimal exact sur F_2 et F_3 contre les minorants")
    rnd = random.Random(93001)
    cas = 0; egal_lb = 0; viol = []
    for essai in range(400):
        r = rnd.choice([2, 3]); Q = rnd.choice([3, 4, 5]); R = rnd.choice([1, 2, 3])
        if R > Q:
            continue
        H = list(itertools.product(range(r), repeat=Q))
        mode = rnd.random()
        k = rnd.choice([3, 4, 5, 6])
        if mode < 0.25:   # horaire de clause unique (proposition 31)
            d = rnd.choice(H)
            X = list({(rnd.choice(H), d) for _ in range(k)})
        elif mode < 0.5:  # peu d'horaires (adverse pour le théorème 14)
            P = rnd.sample(H, 3)
            X = list({(rnd.choice(P), rnd.choice(P)) for _ in range(k)})
        else:
            X = list({(rnd.choice(H), rnd.choice(H)) for _ in range(k)})
        S = support(X, R)
        for p in (2, 3):
            lim = 13 if p == 2 else 8
            if len(S) > lim:
                continue
            c, _ = rang_min(X, R, p)
            cas += 1
            U = plus_grand_sans_cycle(X, R)
            Bp = [u for u in X if dist(u[0], u[1]) >= R]
            A = [u[0] for u in X]
            add = max(sum((rho2(dist(*u), R) for u in X), Fr(0)),
                      sum((rho_pi(dist(*u), R, pi_r(r)) for u in X), Fr(0)))
            t4 = math.ceil(add)
            loc = sum((Fr(1, 1 + sum(1 for a in A if dist(u[1], a) <= R - 1)) for u in Bp), Fr(0))
            # théorème 14, tous les s = j/Q admissibles
            Sset = {h for u in X for h in u}; N = len(Sset)
            t14 = 0.0
            for j in range(1, Q + 1):
                ms = j
                if 4 * (R - 1) <= ms:
                    far = sum(1 for u in X if dist(*u) >= ms)
                    if far and N >= 2:
                        t14 = max(t14, 0.5 * N ** (-8 * (R - 1) / ms) * far)
            # proposition 21 : C = S(X) si R-séparé
            p21 = 0
            if all(dist(x, y) >= R for x, y in itertools.combinations(Sset, 2)):
                p21 = math.ceil(Fr(sum(1 for u in X if u[0] != u[1]), 2))
            # proposition 31 : horaire de clause unique
            dset = {u[1] for u in X}
            exact31 = len(Bp) if len(dset) == 1 else None
            good = (t4 <= U and math.ceil(loc) <= U and t14 <= U + 1e-12 and p21 <= U
                    and U <= c and (exact31 is None or exact31 == c))
            if not good:
                viol.append((r, Q, R, X, p, c, U, t4, loc, t14, p21, exact31))
            if U == c:
                egal_lb += 1
    ok(not viol, f"{cas} cas (X, F_p) : théorème 4, prop. 10, théorème 14, prop. 21 ≤ plus grand sans cycle ≤ rang minimal exact sur F_p ; prop. 31 exacte ; sans cycle = rang minimal dans {egal_lb} cas")
    if viol:
        print("    témoin :", viol[0])

# ---------------------------------------------------------------- A2
def proba_protection(P, D, x, rho, Delta):
    """P[B(x, rho) ⊂ morceau de x], β ~ U[Δ/4, Δ/2], π uniforme ; exact."""
    n = len(P)
    lo, hi = Fr(Delta, 4), Fr(Delta, 2)
    pts = {lo, hi}
    for i in range(n):
        for j in range(n):
            for b in (D[i][j], D[i][j] - rho, D[i][j] + rho):
                if lo < b < hi:
                    pts.add(Fr(b))
    pts = sorted(pts)
    tot = Fr(0)
    perms = list(itertools.permutations(range(n)))
    boule = [y for y in range(n) if D[x][y] <= rho]
    for a, b in zip(pts, pts[1:]):
        beta = (a + b) / 2
        bon = 0
        for pi in perms:
            rangp = {p: k for k, p in enumerate(pi)}
            def centre(y):
                return min((p for p in range(n) if D[y][p] <= beta), key=lambda p: rangp[p])
            c0 = centre(x)
            if all(centre(y) == c0 for y in boule):
                bon += 1
        tot += (b - a) * Fr(bon, len(perms))
    return tot / (hi - lo)

def esperance_U(P, D, X, R, Delta):
    """E|U(ψ)| exact pour la partition aléatoire puis l'ordre uniforme des morceaux."""
    n = len(P); ix = {h: i for i, h in enumerate(P)}
    lo, hi = Fr(Delta, 4), Fr(Delta, 2)
    pts = {lo, hi}
    for i in range(n):
        for j in range(n):
            if lo < D[i][j] < hi:
                pts.add(Fr(D[i][j]))
    pts = sorted(pts)
    perms = list(itertools.permutations(range(n)))
    A = {ix[u[0]] for u in X}
    tot = Fr(0)
    for a, b in zip(pts, pts[1:]):
        beta = (a + b) / 2
        s = Fr(0)
        for pi in perms:
            rangp = {p: k for k, p in enumerate(pi)}
            cen = [min((p for p in range(n) if D[y][p] <= beta), key=lambda p: rangp[p]) for y in range(n)]
            for u in X:
                ia, idd = ix[u[0]], ix[u[1]]
                if D[ia][idd] < R:
                    continue
                hit = {cen[y] for y in A if D[idd][y] <= R - 1}
                if cen[ia] in hit:
                    continue
                s += Fr(1, len(hit) + 1)
        tot += (b - a) * s / len(perms)
    return tot / (hi - lo)

def A2():
    print("=== A2 · lemme 13 et théorème 14, probabilités exactes (méthode de l'auditeur)")
    rnd = random.Random(93002)
    nb13 = 0; mini = None; viol13 = []
    nb14 = 0; viol14 = []; min14 = None
    for essai in range(14):
        r = rnd.choice([2, 3]); Q = rnd.choice([6, 8, 10])
        H = list(itertools.product(range(r), repeat=Q))
        N = rnd.choice([3, 4, 5])
        P = rnd.sample(H, N)
        D = [[dist(x, y) for y in P] for x in P]
        for Delta in sorted({max(1, Q // 4), Q // 2, Q}):
            for rho in range(0, Delta // 4 + 1):
                for x in range(N):
                    pr = proba_protection(P, D, x, rho, Delta)
                    g = lambda u: sum(1 for y in range(N) if D[x][y] <= u)
                    b1 = (Fr(g(Fr(Delta, 4) - rho)) / g(Fr(Delta, 2) + rho)) ** 1
                    borne = float(b1) ** (8 * rho / Delta)
                    nb13 += 1
                    if float(pr) < borne - 1e-12 or borne < N ** (-8 * rho / Delta) - 1e-12:
                        viol13.append((P, Delta, rho, x, pr, borne))
                    if rho > 0:
                        q = float(pr) / N ** (-8 * rho / Delta)
                        mini = q if mini is None else min(mini, q)
        # théorème 14
        X = list({(rnd.choice(P), rnd.choice(P)) for _ in range(6)})
        for j in range(1, Q + 1):
            for R in range(1, 1 + j // 4 + 1):
                if 4 * (R - 1) > j:
                    continue
                far = sum(1 for u in X if dist(*u) >= j)
                if far == 0:
                    continue
                E = esperance_U(P, D, X, R, j)
                b = 0.5 * N ** (-8 * (R - 1) / j) * far
                nb14 += 1
                if float(E) < b - 1e-12:
                    viol14.append((P, X, j, R, E, b))
                q = float(E) / b
                min14 = q if min14 is None else min(min14, q)
    ok(not viol13, f"lemme 13 (iii) : P exacte ≥ (g(Δ/4−ρ)/g(Δ/2+ρ))^(8ρ/Δ) ≥ N^(−8ρ/Δ), {nb13} cas ; rapport minimal à N^(−8ρ/Δ) pour ρ > 0 : {mini:.3f}")
    ok(not viol14, f"théorème 14 : E|U(ψ)| exacte (ordre des morceaux en 1/(k+1)) ≥ ½·N^(−8(R−1)/m_s)·|Far_s|, {nb14} cas ; rapport minimal {min14:.3f}")

# ---------------------------------------------------------------- A3
def A3():
    print("=== A3 · constantes")
    l3 = math.log2(3); ln2 = math.log(2)
    for th in (1 - (2 * math.sqrt(2) + 0.01) / 3, 1 - math.sqrt(2) / 3, 1 / 3):
        cth = 0.75 * l3 * th; kap = th / (32 * ln2)
        ok(cth / kap ** 2 > 584 and abs(cth / th - 1.1887) < 1e-3, f"théorème 26, θ = {th:.4f} : c_θ/κ² = {cth / kap ** 2:.1f} > 584 ; c_θ/θ = {cth / th:.4f}")
        # seuil n >= 32Λ/(θ lnΛ)
        l = 2
        while not (2 ** l >= 32 * math.log(2 ** (l + 1)) / (th * math.log(math.log(2 ** (l + 1))))):
            l += 1
        print(f"    θ = {th:.4f} : hypothèse n ≥ 32Λ/(θ ln Λ) vraie à partir de log₂ n = {l} (entiers)")
        # monotonie : vraie pour tout l plus grand ? vérifier jusqu'à 200
        ok(all(2 ** m >= 32 * math.log(2 ** (m + 1)) / (th * math.log(math.log(2 ** (m + 1)))) for m in range(l, 300)), f"    et reste vraie de {l} à 299")
    mx = max((math.log(L) ** 4 / L) for L in [1.0001 + i * 0.01 for i in range(200000)])
    ok(mx < 4.7 and abs(mx - 256 / math.e ** 4) < 1e-3, f"max (ln Λ)⁴/Λ = {mx:.4f} = 256/e⁴ < 4,7")
    mx2 = max((math.log(L) ** 2 / L) for L in [1.0001 + i * 0.01 for i in range(200000)])
    ok(mx2 < 0.55, f"max (ln Λ)²/Λ = {mx2:.4f} < 0,55 (ε_T < θ/2)")
    ok(all(math.sqrt(L) >= math.log(L) for L in [0.01 + i * 0.01 for i in range(100000)]), "√Λ ≥ ln Λ sur ]0, 1000]")
    th = 1 - (2 * math.sqrt(2) + 0.01) / 3
    for l in (16,):
        L = math.log(2) * (l + 1)
        eT = th / (32 * ln2) * math.log(L) ** 2 / L
        ok(abs(eT - 1.254e-3) < 2e-5, f"ε_T(log₂ n = 16, θ ≈ {th:.4f}) = {eT:.4e}")
    L = math.log(2) * (2 ** 16 + 1)
    eT = th / (32 * ln2) * math.log(L) ** 2 / L
    ok(5.5e-6 < eT < 6.5e-6, f"ε_T(log₂ log₂ n = 16) = {eT:.3e}")
    ok(1.5 * l3 >= 2.377, f"théorème 27 : (3/2)·log₂ 3 = {1.5 * l3:.5f} ≥ 2,377")
    m28 = 3 / (4 * math.sqrt(2)) - 0.5
    ok(1 / 34 < m28 and abs(m28 - 1 / 34 - 9e-4) < 1e-4, f"théorème 28 : 1/34 = {1 / 34:.5f} < 3/(4√2) − ½ = {m28:.5f}, marge {m28 - 1 / 34:.2e} ; 1/33 = {1 / 33:.6f}, marge {m28 - 1 / 33:.2e}")
    # théorème 29 : A(16), B(16), kappa1
    lam = 16; ell = 2.0 ** lam
    A = math.sqrt(2 * (2 * ln2 + math.log(12) / lam) * (2 + 4 / lam) * ell / (ell - 2 * lam - 10))
    B = (2 + 4 / lam) / (math.sqrt(ell) * (1 - (2 * lam + 10) / ell))
    k1 = 3 * (A + B)
    ok(k1 < 7.931 and k1 / 2 + 4.505 / 256 < 3.983, f"théorème 29 : A(16) = {A:.5f}, B(16) = {B:.5f}, κ₁ = {k1:.5f}, κ₁/2 + 4,505/256 = {k1 / 2 + 4.505 / 256:.5f}")
    ok(9 / 2 + 3 <= 0.03 * 256, "théorème 29 : 9/N₀ + 3 ≤ 7,5 ≤ 0,03·256 (h ≤ 9,03·n/D)")
    ok(abs(9.03 * 2 / 12 - 1.505) < 1e-12, "théorème 29 : 9,03·2/12 = 1,505 ; 1,505 + 2 + 1 = 4,505")
    ok(abs(2 * math.sqrt(l3 / 3) - 1.4537) < 1e-4, f"proposition 31 : 2·√(2·log₂3/6) = {2 * math.sqrt(l3 / 3):.4f} > 1,45")
    c7 = 4 / (1.1077 * ln2); c8 = 3 * math.sqrt(c7)
    ok(c7 >= 5.209 and c8 > 6.847 and (c8 - 0.0038) / ln2 > 9.8 and abs(9.8 * ln2 ** 2 / 4 - 1.177) < 1e-3,
       f"proposition 32 : 4/(1,1077 ln 2) = {c7:.4f}, 3√· = {c8:.4f}, (·−0,0038)/ln 2 = {(c8 - 0.0038) / ln2:.4f}, 9,8(ln 2)²/4 = {9.8 * ln2 ** 2 / 4:.4f}")
    ok(Fr(9, 104) > Fr(1, 12) and Fr(9, 16) / (3 + Fr(1, 4)) == Fr(9, 52), "proposition 7 : (9/16)/(13/4) = 9/52, 9/104 > 1/12")
    ok(math.ceil(91 / 6) == 16 and math.ceil(90 / 6) == 15, "corollaire 9 : ⌈Q/6⌉ ≥ 16 dès Q ≥ 91, pas pour Q = 90")

# ---------------------------------------------------------------- A4
def A4():
    print("=== A4 · lemme 22 sur le graphe de Heawood (plan de Fano)")
    lignes = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    n = 7; M = 21
    BtB = [[sum(1 for e in lignes if i in e and j in e) for j in range(n)] for i in range(n)]
    ok(all(BtB[i][j] == (3 if i == j else 1) for i in range(n) for j in range(n)), "BᵀB = 2I + J, donc σ₂ = √2, θ = 1 − √2/3")
    s2 = math.sqrt(2); viol = []
    for r in range(2, 8):
        cap = (2 * n) // r
        best = 0
        for col in itertools.product(range(r), repeat=n):
            if max(col.count(g) for g in range(r)) > cap:
                continue
            acc = sum(max(sum(1 for v in e if col[v] == g) for g in range(r)) for e in lignes)
            best = max(best, acc)
        if best > M * (2 / r + s2 / 3) + 1e-9:
            viol.append((r, best))
        print(f"    r = {r} : accord maximal {best} ≤ {M * (2 / r + s2 / 3):.2f}")
    ok(not viol, "accord maximal ≤ M(2/r + σ₂/3) pour r = 2 à 7 (énumération complète)")

# ---------------------------------------------------------------- A5
def A5():
    print("=== A5 · proposition 30 (clauses disjointes)")
    rnd = random.Random(93005); viol = []; Emax = {}
    for n in range(1, 81):
        for essai in range(5):
            vs = list(range(n)); rnd.shuffle(vs)
            groupes = []
            while vs:
                k = rnd.choice([1, 2, 3])
                groupes.append(vs[:k]); vs = vs[k:]
            r = max(2, n // 3)
            charge = [0] * r
            for gr in groupes:
                g = min(range(r), key=lambda i: charge[i])
                charge[g] += len(gr)
            Q = 3 * n + 1; R = 1
            q = (3 * n * R) // Q
            E = math.log2(2 * Q * r) + 2 * n / r
            if not (r >= 2 and max(charge) <= 2 * n / r and q == 0 and 2 * n / r <= 8 and E <= math.log2(2 * (3 * n + 1) * r) + 8 + 1e-12):
                viol.append((n, r, charge))
        Emax[n] = E
    ok(not viol, "n = 1 à 80, 5 partages aléatoires chacun : r ≥ 2, équilibre tenu, q = 0, 2n/r ≤ 8")
    print("    E :", {k: round(Emax[k], 1) for k in (3, 5, 8, 12, 30, 80)})

# ---------------------------------------------------------------- A6
def A6():
    print("=== A6 · théorème 29 : construction gloutonne")
    rnd = random.Random(93006); res = []
    for (r, Q, n, mode) in [(3, 2, 2000, "alea"), (4, 2, 3000, "meme"), (2, 3, 1000, "alea"), (2, 4, 2500, "meme"), (3, 3, 4000, "alea")]:
        H = list(itertools.product(range(r), repeat=Q)); N0 = len(H)
        a = [H[v % N0] for v in range(n)]
        # formule : chaque variable au plus 3 occurrences
        occ = [3] * n; clauses = []
        if mode == "meme":
            for v in range(0, n - 2 * N0, 1):
                if occ[v] and occ[v + N0] and occ[v + 2 * N0]:
                    clauses.append((v, v + N0, v + 2 * N0))
                    for w in clauses[-1]:
                        occ[w] -= 1
        else:
            pool = [v for v in range(n) for _ in range(3)]; rnd.shuffle(pool)
            while pool:
                k = rnd.choice([1, 2, 3]); c = tuple(set(pool[:k])); pool = pool[k:]
                clauses.append(c)
        W = 3 * math.ceil(n / N0); T = (3 * W) // N0 + 1
        charge = {}
        for c in clauses:
            cand = [d for d in H if all(charge.get((a[v], d), 0) <= T - 1 for v in c)]
            if not cand:
                res.append(False); break
            d = cand[0]
            for v in c:
                charge[(a[v], d)] = charge.get((a[v], d), 0) + 1
        h = max(charge.values())
        equi = all(sum(1 for v in range(n) if a[v][t] == g) <= 2 * n / r for t in range(Q) for g in range(r))
        res.append(equi and h <= T + 2)
        print(f"    (r, Q, n) = ({r}, {Q}, {n}), {mode} : équilibre {equi}, h = {h}, T + 2 = {T + 2}")
    ok(all(res), "équilibre tenu et h ≤ T + 2 dans les cinq cas (premier d admissible, ordre adverse)")

# ---------------------------------------------------------------- A7
def A7():
    print("=== A7 · proposition 18 (i) : renumérotation du cube recopié")
    viol = 0; nb = 0
    for k in (2, 3):
        for b in (2, 3):
            cube = list(itertools.product((1, 2), repeat=k))
            rep = {x: tuple(c for c in x for _ in range(b)) for x in cube}
            Q = k * b
            for R in range(1, Q + 1):
                Rp = -(-R // b)
                for x in cube:
                    for y in cube:
                        nb += 1
                        if (dist(rep[x], rep[y]) <= R - 1) != (dist(x, y) <= Rp - 1):
                            viol += 1
    ok(viol == 0, f"dist ≤ R − 1 ⟺ dist_k ≤ ⌈R/b⌉ − 1 sur {nb} couples (k, b ∈ {{2, 3}}, tout R)")

if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]}")
    for f in (A3, A4, A5, A6, A7, A2, A1):
        f()
    print(f"\nBilan : {NB[0]} vérifications, {len(ECHECS)} échec(s) ; durée {time.time() - T0:.1f} s")
