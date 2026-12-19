#!/usr/bin/env python3
"""CYC-0089, explorateur A : test adverse (bibliothèque standard seulement).

Contrôle par calcul exact (Fraction, entiers) ou par énumération :
  A. objets finis : admissibilité et rang exact de I - V0 f(W0) ; acyclicité et taille
     de l'ensemble S_H ; cas R = 1 ; nombre d'indépendance = max |A||D| ;
     certificats d'optimalité de c(r,Q,R) sur de petits cas (ensemble acyclique = construction).
  B. inégalités employées dans les preuves (MacWilliams-Sloane, Taylor pour KL,
     borne par la fonction caractéristique, lemme G).
  C. grille de la question 1 (bornes exactes en probabilités binomiales).
  D. question 2 : racine eps0(l) de l'inégalité finale, comparaison à (log l)^2/sqrt(l),
     et bornes numériques directes (flottants, indicatif).
  E. question 3 : exemples (tranche r = 3, boule r = 2, codes).
Sortie : texte sur la sortie standard. Durée : quelques minutes au plus.
"""
from fractions import Fraction
from itertools import product, combinations
from math import comb, log, log2, sqrt, pi, exp, lgamma, e, floor
import random, sys

random.seed(89)
OK = True
def check(cond, msg):
    global OK
    if not cond:
        OK = False
        print("  ECHEC :", msg)
    return cond

# ---------------------------------------------------------------- outils exacts
def rank_frac(rows):
    """Rang exact sur Q d'une liste de lignes (listes de Fraction ou int)."""
    m = [list(map(Fraction, r)) for r in rows]
    rk, ncol = 0, (len(m[0]) if m else 0)
    for c in range(ncol):
        piv = next((i for i in range(rk, len(m)) if m[i][c] != 0), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][c]
        for i in range(len(m)):
            if i != rk and m[i][c] != 0:
                f = m[i][c] / pv
                m[i] = [a - f * b for a, b in zip(m[i], m[rk])]
        rk += 1
    return rk

def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)

def labels(r, Q):
    W = list(product(range(r), repeat=Q))
    return W, [(a, d) for a in W for d in W]

def is_acyclic(S, arc):
    """S liste de sommets, arc(u,w) bool (u != w). Tri topologique de Kahn."""
    idx = {u: i for i, u in enumerate(S)}
    succ = [[] for _ in S]; indeg = [0] * len(S)
    for i, u in enumerate(S):
        for j, w in enumerate(S):
            if i != j and arc(u, w):
                succ[i].append(j); indeg[j] += 1
    st = [i for i in range(len(S)) if indeg[i] == 0]; seen = 0
    while st:
        i = st.pop(); seen += 1
        for j in succ[i]:
            indeg[j] -= 1
            if indeg[j] == 0:
                st.append(j)
    return seen == len(S)

def binom_pmf(Q, p):
    return [comb(Q, j) * p**j * (1 - p)**(Q - j) for j in range(Q + 1)]

def best_interval_out(Q, p, R):
    """min sur les intervalles de R entiers consécutifs de P[W hors intervalle], W ~ Bin(Q,p) (exact si p Fraction)."""
    pm = binom_pmf(Q, p)
    best = None
    for m in range(-R + 1, Q + 1):
        inside = sum(pm[j] for j in range(max(0, m), min(Q, m + R - 1) + 1))
        out = 1 - inside
        if best is None or out < best:
            best = out
    return best

def diff_tail(Q, p, R):
    """P[X - X' >= R], X, X' iid Bin(Q,p) (exact si p Fraction)."""
    pm = binom_pmf(Q, p)
    return sum(pm[i] * pm[j] for i in range(Q + 1) for j in range(Q + 1) if i - j >= R)

# ================================================================ PARTIE A
print("=== A. Objets finis : construction, ensembles acycliques, cas exacts ===")

def build_M0(r, Q, R):
    """M0 = V0 f(W0), f interpolant (-1)^j sur le meilleur intervalle ; renvoie (D, rang(I-M0), admissible?, prédiction)."""
    W, B = labels(r, Q)
    D = len(B); ix = {u: i for i, u in enumerate(B)}
    def swap(u, s):
        a, d = list(u[0]), list(u[1]); a[s], d[s] = d[s], a[s]
        return (tuple(a), tuple(d))
    # W0 = 1/2 sum_s (I - Pi_s) en matrice dense Fraction
    W0 = [[Fraction(0)] * D for _ in range(D)]
    for u in B:
        i = ix[u]
        for s in range(Q):
            W0[i][i] += Fraction(1, 2)
            W0[i][ix[swap(u, s)]] -= Fraction(1, 2)
    p = Fraction(r - 1, 2 * r)
    pm = binom_pmf(Q, p)
    # meilleur intervalle
    best = None
    for m in range(-R + 1, Q + 1):
        out = 1 - sum(pm[j] for j in range(max(0, m), min(Q, m + R - 1) + 1))
        if best is None or out < best[0]:
            best = (out, m)
    m = best[1]; pts = list(range(m, m + R))
    # f en base de Lagrange -> coefficients de f(W0) via produit de (W0 - j I)
    def matmul(X, Y):
        n = len(X)
        Yt = list(zip(*Y))
        return [[sum(a * b for a, b in zip(X[i], Yt[k]) if a) for k in range(n)] for i in range(n)]
    fW = [[Fraction(0)] * D for _ in range(D)]
    for k in pts:
        P = [[Fraction(int(i == j)) for j in range(D)] for i in range(D)]
        den = Fraction(1)
        for j in pts:
            if j != k:
                Wj = [[W0[a][b] - (j if a == b else 0) for b in range(D)] for a in range(D)]
                P = matmul(P, Wj); den *= (k - j)
        c = Fraction((-1) ** (k % 2)) / den
        for a in range(D):
            for b in range(D):
                if P[a][b]:
                    fW[a][b] += c * P[a][b]
    # V0 : échange complet a <-> d
    M = [[Fraction(0)] * D for _ in range(D)]
    for u in B:
        v = (u[1], u[0]); iv = ix[v]
        for b in range(D):
            if fW[iv][b]:
                M[ix[u]][b] += fW[iv][b]
    adm = all(M[ix[u]][ix[w]] == 0 or dist(u[1], w[0]) <= R - 1 for u in B for w in B)
    IM = [[(1 if i == j else 0) - M[i][j] for j in range(D)] for i in range(D)]
    # prédiction exacte : D * P[f(W) != (-1)^W] (au plus D * P[W hors I])
    def fval(j):
        tot = Fraction(0)
        for k in pts:
            t = Fraction((-1) ** (k % 2))
            for jj in pts:
                if jj != k:
                    t *= Fraction(j - jj, k - jj)
            tot += t
        return tot
    exact = sum(pm[j] for j in range(Q + 1) if fval(j) != (-1) ** j) * D
    return D, rank_frac(IM), adm, exact, best[0] * D

for (r, Q, R) in [(2, 1, 1), (2, 2, 1), (2, 2, 2), (3, 1, 1), (2, 3, 2)]:
    D, rk, adm, pred, outI = build_M0(r, Q, R)
    print(f"  M0 (r,Q,R)=({r},{Q},{R}) : D={D}, admissible={adm}, rang(I-M0)={rk}, D*P[f(W)!=(-1)^W]={pred}, D*P[W hors I]={outI}")
    check(adm, "M0 non admissible"); check(rk == pred <= outI, "rang(I-M0) != D*P[f(W)!=(-1)^W]")

def SH_set(r, Q, R):
    """S_H = {(a,d): H(d) - H(a) >= R}, H = nombre de lettres hautes (indices >= r - floor(r/2))."""
    W, B = labels(r, Q); h = r // 2
    H = lambda x: sum(1 for c in x if c >= r - h)
    return [u for u in B if H(u[1]) - H(u[0]) >= R]

for (r, Q, R) in [(2, 2, 1), (2, 2, 2), (2, 3, 2), (2, 3, 3), (3, 2, 1), (3, 2, 2), (4, 2, 1), (4, 2, 2), (2, 4, 2), (2, 4, 3), (3, 3, 2), (5, 2, 1)]:
    S = SH_set(r, Q, R)
    arc = lambda u, w: dist(u[1], w[0]) <= R - 1
    inB = all(dist(u[0], u[1]) >= R for u in S)
    acyc = is_acyclic(S, arc)
    pred = diff_tail(Q, Fraction(r // 2, r), R) * r ** (2 * Q)
    print(f"  S_H (r,Q,R)=({r},{Q},{R}) : |S|={len(S)}, D*P[X-X'>=R]={pred}, dans B'={inB}, acyclique={acyc}")
    check(inB and acyc and len(S) == pred, "S_H")

# R = 1 : Phi injectif
for (r, Q) in [(2, 2), (3, 2), (2, 3), (4, 1), (5, 1)]:
    W, B = labels(r, Q); N = len(W)
    lam = {x: i for i, x in enumerate(W)}
    S = [u for u in B if lam[u[1]] > lam[u[0]]]
    acyc = is_acyclic(S, lambda u, w: u[1] == w[0])
    # rang de I - V0 calculé par énumération : nombre de 2-cycles de l'échange
    two_cycles = sum(1 for u in B if u[0] != u[1]) // 2
    print(f"  R=1 (r,Q)=({r},{Q}) : |S|={len(S)} acyclique={acyc}, rang(I-V0)={two_cycles}, N(N-1)/2={N*(N-1)//2}")
    check(acyc and len(S) == two_cycles == N * (N - 1) // 2, "R=1")
# rang exact de I - V0 sur Q pour un cas
W, B = labels(2, 2); ix = {u: i for i, u in enumerate(B)}
IV = [[(1 if i == j else 0) - (1 if B[j] == (B[i][1], B[i][0]) else 0) for j in range(16)] for i in range(16)]
check(rank_frac(IV) == 6, "rang(I-V0) r=2,Q=2")

# nombre d'indépendance = max |A||D| (petits cas, énumération complète)
def max_indep(V, arc):
    n = len(V); adj = [[arc(V[i], V[j]) or arc(V[j], V[i]) for j in range(n)] for i in range(n)]
    best = 0
    def rec(i, chosen):
        nonlocal best
        if len(chosen) + (n - i) <= best:
            return
        if i == n:
            best = max(best, len(chosen)); return
        if all(not adj[i][j] for j in chosen):
            rec(i + 1, chosen + [i])
        rec(i + 1, chosen)
    rec(0, []); return best
for (r, Q, R) in [(2, 2, 1), (2, 2, 2), (3, 1, 1), (4, 1, 1)]:
    W, B = labels(r, Q)
    Bp = [u for u in B if dist(u[0], u[1]) >= R]
    a = max_indep(Bp, lambda u, w: dist(u[1], w[0]) <= R - 1)
    bestAD = 0
    for k in range(1, len(W)):
        for A in combinations(W, k):
            far = [d for d in W if all(dist(x, d) >= R for x in A)]
            bestAD = max(bestAD, len(A) * len(far))
    print(f"  alpha(G_R[B']) (r,Q,R)=({r},{Q},{R}) = {a} ; max |A||D| = {bestAD}")
    check(a == bestAD, "alpha != max|A||D|")

# certificats d'optimalité : recherche d'un grand ensemble acyclique (aléatoire + glouton)
def greedy_acyclic(Bp, arc, tries, seed_sets=()):
    best = []
    n = len(Bp)
    out = {u: [w for w in Bp if w != u and arc(u, w)] for u in Bp}
    for t in range(tries):
        order = list(Bp)
        random.shuffle(order)
        # potentiel aléatoire : on ajoute u si aucun cycle n'est créé (test par DFS incrémental)
        S = set()
        for u in order:
            S.add(u)
            # cycle passant par u ?  DFS depuis u dans S
            stack, seen, cyc = [u], {u}, False
            while stack and not cyc:
                x = stack.pop()
                for y in out[x]:
                    if y in S:
                        if y == u:
                            cyc = True; break
                        if y not in seen:
                            seen.add(y); stack.append(y)
            if cyc:
                S.discard(u)
        # recherche locale : retirer 1 sommet, en ajouter 2
        improved = True
        while improved:
            improved = False
            rest = [w for w in Bp if w not in S]
            for x in list(S):
                T = S - {x}
                cand = [w for w in rest if is_acyclic(list(T | {w}), arc_glob)]
                for i1 in range(len(cand)):
                    for i2 in range(i1 + 1, len(cand)):
                        if is_acyclic(list(T | {cand[i1], cand[i2]}), arc_glob):
                            S = T | {cand[i1], cand[i2]}; improved = True; break
                    if improved: break
                if improved: break
        if len(S) > len(best):
            best = list(S)
    return best

print("  Recherche de certificats exacts (ensemble acyclique = borne de construction) :")
for (r, Q, R, tries) in [(2, 3, 2, 20), (3, 2, 2, 20), (2, 4, 3, 3), (3, 2, 1, 1), (2, 4, 2, 1)]:
    W, B = labels(r, Q); D = len(B)
    Bp = [u for u in B if dist(u[0], u[1]) >= R]
    arc = lambda u, w: dist(u[1], w[0]) <= R - 1
    arc_glob = arc
    S = greedy_acyclic(Bp, arc, tries)
    check(is_acyclic(S, arc), "certificat non acyclique")
    up_cons = best_interval_out(Q, Fraction(r - 1, 2 * r), R) * D
    up_cst = min(sum(binom_pmf(Q, Fraction(r - 1, 2 * r))[j] for j in range(Q + 1) if j % 2 == par) for par in (0, 1)) * D
    up_swap = Fraction(len(Bp), 2)
    up = min(up_cons, up_cst, up_swap)
    lowSH = diff_tail(Q, Fraction(r // 2, r), R) * D
    print(f"    (r,Q,R)=({r},{Q},{R}) D={D} |B'|={len(Bp)} : S_H={lowSH}, acyclique trouvé={len(S)} ; "
          f"haut : intervalle={up_cons}, f constant={up_cst}, échange={up_swap} -> c dans [{max(len(S), lowSH)}, {up}]"
          + ("  EXACT" if max(len(S), lowSH) == up else ""))

# ================================================================ PARTIE B
print("\n=== B. Inégalités employées ===")
# B1 MacWilliams-Sloane : C(n,k) >= 2^{n H(k/n)} / sqrt(8 k (n-k)/n)
bad = 0
for n in range(2, 301):
    for k in range(1, n):
        q = k / n; H = -q * log2(q) - (1 - q) * log2(1 - q)
        if log2(comb(n, k)) < n * H - 0.5 * log2(8 * k * (n - k) / n) - 1e-9:
            bad += 1
print(f"  B1 MacWilliams-Sloane, n<=300 : {bad} violation(s)"); check(bad == 0, "B1")
# B2 KL(q||p) <= (q-p)^2 / (2 min_{xi in [p,q]} xi(1-xi)) et >= .../(2 max ...)
bad = 0
for i in range(1, 100):
    for j in range(1, 100):
        p, q = i / 100, j / 100
        kl = q * log(q / p) + (1 - q) * log((1 - q) / (1 - p))
        lo, hi = min(p, q), max(p, q)
        vals = [lo, hi] + ([0.5] if lo < 0.5 < hi else [])
        mx = max(v * (1 - v) for v in vals); mn = min(v * (1 - v) for v in (lo, hi))
        if not ((q - p) ** 2 / (2 * mx) - 1e-12 <= kl <= (q - p) ** 2 / (2 * mn) + 1e-12):
            bad += 1
print(f"  B2 encadrement de KL par Taylor-Lagrange : {bad} violation(s)"); check(bad == 0, "B2")
# B3 max_k P(X - X' = k) <= sqrt(pi)/(4 sqrt(sQ)), s = p(1-p), p = floor(r/2)/r
bad = 0; worst = 0
for r in (2, 3, 4, 5, 7, 10):
    p = (r // 2) / r; s = p * (1 - p)
    for Q in range(1, 160):
        pm = binom_pmf(Q, p)
        p0 = sum(x * x for x in pm)          # P(X - X' = 0) est le maximum
        mx = max(sum(pm[i] * pm[i - k] for i in range(max(0, k), Q + 1) if 0 <= i - k <= Q) for k in range(0, 3))
        bound = sqrt(pi) / (4 * sqrt(s * Q))
        worst = max(worst, mx / bound)
        if mx > bound + 1e-12 or abs(mx - p0) > 1e-12:
            bad += 1
print(f"  B3 point maximal de X-X' <= sqrt(pi)/(4 sqrt(sQ)) et atteint en 0 : {bad} violation(s), rapport max {worst:.3f}"); check(bad == 0, "B3")
# B4 borne d'un terme : P[Bin(2Q,1/2) >= Q+R] >= exp(-x/(1-(R/Q)^2))/(2 sqrt Q), 1 <= R <= Q-1
bad = 0
for Q in range(2, 200):
    pm = binom_pmf(2 * Q, 0.5); tail = [0.0] * (2 * Q + 2)
    for j in range(2 * Q, -1, -1):
        tail[j] = tail[j + 1] + pm[j]
    for R in range(1, Q):
        b = exp(-(R * R / Q) / (1 - (R / Q) ** 2)) / (2 * sqrt(Q))
        if tail[Q + R] < b * (1 - 1e-9):
            bad += 1
print(f"  B4 minoration à un terme (r pair) : {bad} violation(s)"); check(bad == 0, "B4")
# B5 lemme G : P[X - X' >= R] >= exp(-1.8 (R+2)^2/Q)/(2Q) si Q >= 6 et (R/2+1)/Q <= 1/6
bad = 0; cnt = 0
for r in (2, 3, 4, 5, 6, 7, 9, 15, 30):
    p = (r // 2) / r
    for Q in range(6, 150):
        pm = binom_pmf(Q, p); cum = [0.0] * (Q + 2)
        for j in range(Q, -1, -1):
            cum[j] = cum[j + 1] + pm[j]
        for R in range(1, Q + 1):
            if (R / 2 + 1) / Q > 1 / 6:
                break
            t = sum(pm[j] * cum[j + R] for j in range(0, Q + 1 - R))
            cnt += 1
            if t < exp(-1.8 * (R + 2) ** 2 / Q) / (2 * Q) * (1 - 1e-9):
                bad += 1
print(f"  B5 lemme G ({cnt} cas) : {bad} violation(s)"); check(bad == 0, "B5")
# B6 queue petite : P[X-X'>=R] >= (1 - (2R-1) sqrt(pi)/(4 sqrt(sQ)))/2
bad = 0
for r in (2, 3, 5, 8):
    p = (r // 2) / r; s = p * (1 - p)
    for Q in range(1, 120):
        pm = binom_pmf(Q, p); cum = [0.0] * (Q + 2)
        for j in range(Q, -1, -1):
            cum[j] = cum[j + 1] + pm[j]
        for R in range(1, Q + 1):
            t = sum(pm[j] * cum[j + R] for j in range(0, Q + 1 - R))
            if t < (1 - (2 * R - 1) * sqrt(pi) / (4 * sqrt(s * Q))) / 2 - 1e-12:
                bad += 1
print(f"  B6 minoration pour R petit : {bad} violation(s)"); check(bad == 0, "B6")
# B7 queues de Chernoff de la construction : P[|W-Qp|>=R/2] <= exp(-R^2/(8Q s+)) + exp(-R^2/(8Q s))
bad = 0
for r in (2, 3, 4, 6, 11):
    p = (r - 1) / (2 * r); s = p * (1 - p)
    for Q in range(1, 150):
        pm = binom_pmf(Q, p)
        for R in range(1, Q + 1):
            d = R / (2 * Q)
            up = sum(pm[j] for j in range(Q + 1) if j >= Q * p + R / 2 - 1e-12)
            lo = sum(pm[j] for j in range(Q + 1) if j <= Q * p - R / 2 + 1e-12)
            splus = 0.25 if p + d >= 0.5 else (p + d) * (1 - p - d)
            bu = exp(-R * R / (8 * Q * splus)) if p + d <= 1 else 0.0
            bl = exp(-R * R / (8 * Q * s))
            if up > bu + 1e-12 or lo > bl + 1e-12:
                bad += 1
print(f"  B7 queues de Chernoff de W : {bad} violation(s)"); check(bad == 0, "B7")
# B8 C(2m,m)/4^m <= 1/sqrt(pi m)
# exact en entiers : pi > 333/106, donc C^2 * 333 * m <= 106 * 16^m suffit
bad = sum(1 for m in range(1, 1000) if comb(2 * m, m) ** 2 * 333 * m > 106 * 16 ** m)
print(f"  B8 coefficient central : {bad} violation(s)"); check(bad == 0, "B8")

# ================================================================ PARTIE C
print("\n=== C. Question 1 : grille (probabilités exactes, flottants pour les log) ===")
print("  r   Q    R    x=R^2/Q   bas c/D        haut c/D       ln(D/c)/x : [haut->, <-bas]")
for r in (2, 3, 4, 8):
    for Q in (16, 64, 256):
        for R in sorted(set([1, 2, int(sqrt(Q)) // 2, int(sqrt(Q)), 2 * int(sqrt(Q)), 3 * int(sqrt(Q)), Q // 4])):
            if R < 1 or R > Q:
                continue
            p = (r // 2) / r
            low = diff_tail(Q, p, R) if Q <= 64 else None
            if low is None:
                pm = binom_pmf(Q, p); cum = [0.0] * (Q + 2)
                for j in range(Q, -1, -1):
                    cum[j] = cum[j + 1] + pm[j]
                low = sum(pm[j] * cum[j + R] for j in range(0, Q + 1 - R))
            pw = (r - 1) / (2 * r)
            pmw = binom_pmf(Q, pw)
            inter = min(1 - sum(pmw[j] for j in range(max(0, m), min(Q, m + R - 1) + 1)) for m in range(-R + 1, Q + 1))
            cst = min(sum(pmw[j] for j in range(Q + 1) if j % 2 == par) for par in (0, 1))
            pdist = sum(comb(Q, k) * (1 - 1 / r) ** k * (1 / r) ** (Q - k) for k in range(R, Q + 1))
            high = min(inter, cst, pdist / 2)
            x = R * R / Q
            check(low <= high + 1e-15, f"bas > haut en {(r, Q, R)}")
            print(f"  {r:<3} {Q:<4} {R:<4} {x:8.3f}  {low:.3e}      {high:.3e}      "
                  f"[{-log(high) / x:6.3f}, {-log(low) / x:6.3f}]")
print("  Exposants asymptotiques (R=o(Q^(2/3)), x->inf) : construction r^2/(2(r^2-1)) ; S_H : 1 (r pair), r^2/(r^2-1) (r impair)")
for r in (2, 3, 4, 5, 8, 100):
    print(f"    r={r:<4} kappa_construction={r*r/(2*(r*r-1)):.4f}  kappa_S_H={(1.0 if r % 2 == 0 else r*r/(r*r-1)):.4f}")

# ================================================================ PARTIE D
print("\n=== D. Question 2 ===")
def eps0(l):
    """Plus petit eps dans (0,1/8] tel que eps >= 2.5 (L/sqrt l) log2(0.8 sqrt l / L), L = ln(1/eps)."""
    def ok(eps):
        L = log(1 / eps)
        y0 = 2.5 * L / sqrt(l)
        if y0 > 2 / e:
            return False
        return eps >= y0 * log2(2 / y0)
    lo, hi = 1e-300, 1 / 8
    if not ok(hi):
        return 1 / 8
    for _ in range(300):
        mid = sqrt(lo * hi)
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi
print("  l=log2 n      eps0(l)        lambda^2/sqrt(l)   rapport   (asymptote 2.5 ln2/4 = 0.4332)")
for l in (10**2, 10**3, 10**4, 10**5, 10**6, 10**8, 10**10, 10**15, 10**20, 10**30):
    lam = log2(l); ref = lam * lam / sqrt(l); e0 = eps0(l)
    print(f"  {l:<12.0e} {e0:.4e}     {ref:.4e}        {e0 / ref:.4f}")

def g(y):
    return y * log2(2 / y) if y > 0 else 0.0
def log_binom_tail_ge(Q, p, k):
    if k <= 0: return 0.0
    if k > Q: return float('-inf')
    lp = [lgamma(Q + 1) - lgamma(j + 1) - lgamma(Q - j + 1) + j * log(p) + (Q - j) * log(1 - p) for j in range(Q + 1)]
    m = max(lp[k:]); return m + log(sum(exp(v - m) for v in lp[k:]))

def numeric_bounds(l, rmax=400):
    """Bornes numériques (flottants) de E*/n pour n = 2^l.
    bas : min sur (r,Q,R) admissibles de max(2/r, g(3R/Q), 2 r Q log2 r * P[X-X'>=R]) ;
    haut : min sur (r,Q,R) de [y log2(2e/y) + 6 r Q' c_up log2(2D+1)/... + 2/r] avec c_up/D exact."""
    best_lo, best_hi = 1.0, 10.0
    for r in range(2, rmax + 1):
        if 2 / r >= best_lo and 2 / r >= best_hi:
            break
        Qmax = int((l - 2) / (4 * log2(r)))
        if Qmax < 1:
            break
        p = (r // 2) / r; pw = (r - 1) / (2 * r)
        for Q in range(1, Qmax + 1):
            # loi de X (pour X - X'), en log
            lp = [lgamma(Q + 1) - lgamma(j + 1) - lgamma(Q - j + 1) + j * log(p) + (Q - j) * log(1 - p) for j in range(Q + 1)]
            pm = [exp(v) for v in lp]
            cum = [0.0] * (Q + 2)
            for j in range(Q, -1, -1): cum[j] = cum[j + 1] + pm[j]
            def lowc(R):
                return sum(pm[j] * cum[j + R] for j in range(0, Q + 1 - R))
            # bas : max(2/r, g(3R/Q), T3) minimisé en R (g croît, T3 décroît)
            for R in range(1, Q + 1):
                y = min(1.0, 3 * R / Q)
                t2 = g(y) if y < 1 else log2(3)
                t3 = 2 * r * Q * log2(r) * lowc(R)
                v = max(2 / r, t2, t3)
                if v < best_lo: best_lo = v
                if t2 > t3: break
            # haut : construction (intervalle optimal) ou f constant
            lw = [lgamma(Q + 1) - lgamma(j + 1) - lgamma(Q - j + 1) + j * log(pw) + (Q - j) * log(1 - pw) for j in range(Q + 1)]
            pmw = [exp(v) for v in lw]; cw = [0.0]
            for v in pmw: cw.append(cw[-1] + v)
            for R in range(1, Q + 1):
                inter = min(1 - (cw[min(Q, m + R - 1) + 1] - cw[max(0, m)]) for m in range(0, Q - R + 2))
                y = 3 * R / Q
                if y >= 1: break
                t2 = y * log2(2 * e / y)  # log2 C_q <= q log2(2en/q) + O(log n)
                t3 = 6 * r * inter * (2 * Q * log2(r) + 1)  # r h c log2(2D+1)/n avec h <= 6n/D
                v = t2 + t3 + 2 / r
                if v < best_hi: best_hi = v
    return best_lo, best_hi
print("  Bornes numériques directes de E*/n (flottants, indicatif ; bas = toutes M0, haut = construction acquise)")
for l in (256, 1024, 4096):
    lo, hi = numeric_bounds(l)
    lam = log2(l); ref = lam * lam / sqrt(l)
    print(f"    l={l:<6} bas={lo:.4f}  haut={hi:.4f}  haut/bas={hi / lo:.2f}  bas/ref={lo / ref:.3f}  haut/ref={hi / ref:.3f}")

# ================================================================ PARTIE E
print("\n=== E. Question 3 : étiquettes partielles K x K ===")
# E1 tranche r = 3 : K = {x in {0,1}^Q, poids Q/3} (lettres 0,1 ; la lettre 2 jamais employée)
for Q in (3, 6, 9):
    K = [x for x in product(range(2), repeat=Q) if sum(x) == Q // 3]
    bal = all(sum(1 for x in K if x[t] == g_) <= Fraction(2 * len(K), 3) for t in range(Q) for g_ in range(3))
    diam = max(dist(a, b) for a in K for b in K)
    R = diam + 1
    Bp = [(a, d) for a in K for d in K if dist(a, d) >= R]
    lowfull = diff_tail(Q, Fraction(1, 3), R) * 3 ** (2 * Q)
    print(f"  tranche r=3, Q={Q} : |K|={len(K)}, équilibré={bal}, diamètre={diam}=2Q/3 ; pour R={R} : |X∩B'|={len(Bp)} donc c_X=0, "
          f"alors que c(3,{Q},{R}) >= {lowfull}")
    check(bal and diam == 2 * Q // 3 and len(Bp) == 0 and lowfull > 0, "E1")
# E2 r = 2 : boule de rayon floor((R-1)/2) -> c_X = 0
for (Q, R) in [(4, 3), (6, 3), (6, 5)]:
    rho = (R - 1) // 2
    K = [x for x in product(range(2), repeat=Q) if sum(x) <= rho]
    Bp = [(a, d) for a in K for d in K if dist(a, d) >= R]
    print(f"  boule r=2, Q={Q}, R={R} : |K|={len(K)} (équilibre vide pour r=2), |X∩B'|={len(Bp)} -> c_X=0 ; c(2,{Q},{R}) >= {diff_tail(Q, Fraction(1, 2), R) * 4 ** Q}")
    check(len(Bp) == 0, "E2")
# E3 code : mots constants (r lettres, distance Q) : c_X = |K|(|K|-1)/2 pour tout R <= Q
for (r, Q) in [(3, 3), (4, 2), (5, 3)]:
    K = [tuple([g_] * Q) for g_ in range(r)]
    for R in (1, Q):
        Bp = [(a, d) for a in K for d in K if dist(a, d) >= R]
        lam = {x: i for i, x in enumerate(K)}
        S = [u for u in Bp if lam[u[1]] > lam[u[0]]]
        acyc = is_acyclic(S, lambda u, w: dist(u[1], w[0]) <= R - 1)
        print(f"  code constant r={r},Q={Q},R={R} : acyclique {len(S)} (ok={acyc}) = échange |X∩B'|/2 = {len(Bp)//2}")
        check(acyc and len(S) == len(Bp) // 2, "E3")
# E4 borne générale c_X >= |{(a,d) in K^2 : Phi(d)-Phi(a) >= R}| pour Phi 1-lipschitzienne sur K : acyclicité vérifiée
for (r, Q, R) in [(3, 4, 2), (3, 4, 3)]:
    W = list(product(range(r), repeat=Q))
    K = random.sample(W, 30)
    a0 = K[0]
    Phi = {x: dist(x, a0) for x in K}
    S = [(a, d) for a in K for d in K if Phi[d] - Phi[a] >= R]
    print(f"  K aléatoire r={r},Q={Q},R={R}, Phi=dist(.,a0) : |S|={len(S)}, acyclique={is_acyclic(S, lambda u, w: dist(u[1], w[0]) <= R - 1)}")
    check(is_acyclic(S, lambda u, w: dist(u[1], w[0]) <= R - 1), "E4")

print("\nBILAN :", "tous les contrôles passent" if OK else "AU MOINS UN CONTRÔLE ÉCHOUE")
sys.exit(0 if OK else 1)
