#!/usr/bin/env python3
"""CYC-0089, rédacteur, version 2 : contrôles ajoutés pour la réponse à la critique.

Exécution : python3 -I laboratoire/07_EXPERIMENTS/CYC-0089/experience_v2.py
Bibliothèque standard seulement. Ne remplace pas experience.py (version 1, inchangée).

D1. Corollaire 15 (v2) : choix admissible explicite, contraintes du modèle, majorant E/n <= 4 lambda^2/sqrt(l)
    pour lambda = log2 log2 n dans [16, 400] (grille de pas 1/10), constantes kappa1, A, B.
D2. Paramètres du manuscrit (voie (a)) : vérification de leurs propriétés annoncées, sur une grille.
D3. Théorème 12 (iii) complété : rho >= s^Q, ln(D/c) <= 96.3 x pour R >= Q/8 ; x/4 <= max(ln 2, x/2 - ln 2).
D4. Corps (O3 b) : rang sur F_p (p impair, p >= R) de I - V0 f(W0) <= somme des mult hors fenêtre.
D5. Ordre du certificat (3,2,2) et sens du rangement du théorème 3 (sous-matrice triangulaire inférieure).
"""
import itertools
import math
import sys
import time
from math import comb, log, log2, sqrt, exp, e

T0 = time.time()


def titre(t):
    print()
    print("=" * 78)
    print(t)
    print("=" * 78, flush=True)


# ---------------------------------------------------------------- D1
titre("D1. Majoration de E*(n) dans le modèle (corollaire 15, version 2)")


def A_(lam):
    l = 2 ** lam
    return sqrt(2 * (2 * log(2) + log(12) / lam) * (2 + 4 / lam) * l / (l - 2 * lam - 10))


def B_(lam):
    l = 2 ** lam
    return (2 + 4 / lam) / (sqrt(l) * (1 - (2 * lam + 10) / l))


kappa1 = 3 * (A_(16) + B_(16))
C2 = kappa1 / 2 + 4 / 16 ** 2
print(f"  A(16) = {A_(16):.5f}, B(16) = {B_(16):.6f}, kappa1 = 3(A+B) = {kappa1:.5f} >= 2e = {2 * e:.5f}")
print(f"  C2 = kappa1/2 + 4/16^2 = {C2:.5f} <= 4")
assert kappa1 >= 2 * e and C2 <= 4
assert kappa1 * 16 / 2 ** 8 <= 0.5
grid = [16 + k / 10 for k in range(0, 341)] + list(range(51, 401))
prevA, prevB = 1e9, 1e9
pire = 0.0
for lam in grid:
    a, b = A_(lam), B_(lam)
    assert a <= prevA + 1e-15 and b <= prevB + 1e-15          # décroissance de A et B
    prevA, prevB = a, b
    l = 2 ** lam                                               # entier exact si lambda entier
    r_exp = math.ceil(lam / 2)                                 # log2 r
    r = 2.0 ** r_exp
    assert sqrt(l) <= r < 2 * sqrt(l) + 1e-9
    Q = (l - 6) // (4 * r_exp) if isinstance(l, int) else math.floor((l - 6) / (4 * r_exp))
    assert Q >= 1 and 4 * Q * r_exp <= l - 6                   # D^2 <= n/64, donc 12 D^2 < n <= M
    assert log2(2 * Q) + 2 * r_exp <= l                        # 2 Q r^2 <= n
    R = math.ceil(sqrt(2 * Q * log(12 * l * l)))
    assert 1 <= R <= Q
    y1 = 3 * R / Q
    assert y1 <= kappa1 * lam / sqrt(l) + 1e-12 and y1 <= 0.5
    # T2/n <= 12 r e^{-R^2/(2Q)} (2 Q log2 r + log2 3) ; T3/n = 2/r ; T1/n <= y1 log2(2e/y1) + log2(n+1)/n
    t2 = 12 * r * exp(-R * R / (2 * Q)) * (2 * Q * r_exp + log2(3))
    assert t2 <= 1 / sqrt(l) + 1e-15
    t1 = y1 * log2(2 * e / y1)
    t3 = 2 / r
    tot = t1 + t2 + t3 + 1 / sqrt(l)                           # log2(n+1)/n <= 1/sqrt(l)
    psi = lam * lam / sqrt(l)
    assert tot <= 4 * psi, (lam, tot / psi)
    pire = max(pire, tot / psi)
    if lam in (16, 20, 24, 30, 40, 60, 100, 200, 400):
        print(f"  lambda={lam:5.1f} : log2 r={r_exp}, Q={Q:.4g}, R={R:.4g}, 3R/Q={y1:.4g} ; "
              f"E/n <= {tot:.4g} = {tot / psi:.3f} psi")
print(f"  {len(grid)} valeurs de lambda (pas 1/10 sur [16, 50], entiers de 51 à 400) : contraintes respectées, majorant <= 4 psi (max {pire:.3f})")

# ---------------------------------------------------------------- D2
titre("D2. Paramètres du manuscrit (voie a) : propriétés annoncées, et seuil")
first_ok = None
for lam0 in range(8, 201):
    l0 = 2 ** lam0                                            # lambda_0 = ceil(log2 n), ici puissance de 2
    nu = math.ceil(log2(l0))
    r = math.floor(sqrt(l0) / nu ** 2)
    Q = math.floor(l0 / (128 * nu))
    R = 4 * math.ceil(sqrt(l0))
    if r < 2 or Q < 1:
        continue
    ok = (2 * Q * log2(r) <= l0 / 128) and R >= 32 and 6 * R <= Q and R * R / (8 * Q) >= 256 * nu
    if ok and first_ok is None:
        first_ok = lam0
    if lam0 in (20, 28, 30, 31, 32, 40, 60):
        print(f"  log2 lambda0={lam0}: r={r}, Q={Q:.3g}, R={R:.3g}, 2Q log2 r <= l0/128 : "
              f"{2 * Q * log2(r) <= l0 / 128}, 6R <= Q : {6 * R <= Q}, R^2/(8Q) >= 256 nu : {R * R / (8 * Q) >= 256 * nu}, "
              f"3R/Q = {3 * R / Q:.3g}")
print(f"  toutes les propriétés tiennent à partir de log2 lambda0 = {first_ok} (grille de puissances de 2)")

# ---------------------------------------------------------------- D3
titre("D3. Théorème 12 (iii) complété : R >= Q/8 et constante absolue")


def compte_potentiel(r, Q, R):
    h = r // 2
    w = [comb(Q, x) * h ** x * (r - h) ** (Q - x) for x in range(Q + 1)]
    suff = [0] * (Q + 2)
    for x in range(Q, -1, -1):
        suff[x] = suff[x + 1] + w[x]
    return sum(w[xp] * suff[xp + R] for xp in range(Q + 1) if xp + R <= Q)


n3 = 0
for r in range(2, 10):
    h = r // 2
    for Q in range(1, 161):
        for R in range(1, Q + 1):
            x = R * R / Q
            cnt = compte_potentiel(r, Q, R)
            lnDc = 2 * Q * log(r) - log(cnt)                    # ln(D / (D rho)) >= ln(D/c)
            if 8 * R >= Q:
                assert cnt >= (h * (r - h)) ** Q                   # rho >= s^Q
                assert lnDc <= 96.3 * x + 1e-9
                n3 += 1
            if R * R >= Q:
                assert lnDc <= 96.3 * x + log(16) + 1e-9
                assert max(log(2), x / 2 - log(2)) >= x / 4 - 1e-12
assert 64 * log(4.5) <= 96.3 and 67.5 + log(16) <= 96.3
print(f"  {n3} triplets (r <= 9, Q <= 160, R >= Q/8) : rho >= s^Q et ln(D/(D rho)) <= 96.3 x ;")
print("  pour sqrt Q <= R <= Q : ln(D/(D rho)) <= 96.3 x + ln 16 ; max(ln 2, x/2 - ln 2) >= x/4")

# ---------------------------------------------------------------- D4
titre("D4. Corps : rang sur F_p de I - V0 f(W0), p impair >= R")


def rang_mod(rows, p):
    A = [[x % p for x in row] for row in rows]
    n = len(A)
    m = len(A[0])
    rk = 0
    for col in range(m):
        piv = next((i for i in range(rk, n) if A[i][col]), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][col], p - 2, p)
        for i in range(n):
            if i != rk and A[i][col]:
                f = A[i][col] * inv % p
                A[i] = [(u - f * v) % p for u, v in zip(A[i], A[rk])]
        rk += 1
    return rk


def mult(r, Q, j):
    return comb(Q, j) * (r * (r - 1) // 2) ** j * (r * (r + 1) // 2) ** (Q - j)


def lagrange_mod(pts, p):
    """coefficients mod p du polynôme passant par (j, (-1)^j), j dans pts"""
    coef = [0] * len(pts)
    for jj in pts:
        num = [1]
        den = 1
        for kk in pts:
            if kk == jj:
                continue
            nouv = [0] * (len(num) + 1)
            for t, c in enumerate(num):
                nouv[t + 1] = (nouv[t + 1] + c) % p
                nouv[t] = (nouv[t] - kk * c) % p
            num = nouv
            den = den * (jj - kk) % p
        s = (1 if jj % 2 == 0 else p - 1) * pow(den, p - 2, p) % p
        for t, c in enumerate(num):
            coef[t] = (coef[t] + c * s) % p
    return coef


def matrices(r, Q, p):
    W = list(itertools.product(range(r), repeat=Q))
    lab = [(a, d) for a in W for d in W]
    idx = {u: i for i, u in enumerate(lab)}
    D = len(lab)
    inv2 = pow(2, p - 2, p)
    W0 = [[0] * D for _ in range(D)]
    for i, (a, d) in enumerate(lab):
        for s in range(Q):
            a2, d2 = list(a), list(d)
            a2[s], d2[s] = d2[s], a2[s]
            k = idx[(tuple(a2), tuple(d2))]
            W0[i][i] = (W0[i][i] + inv2) % p
            W0[i][k] = (W0[i][k] - inv2) % p
    swap = [idx[(d, a)] for (a, d) in lab]
    return lab, W0, swap


def matmul(A, B, p):
    Bt = list(zip(*B))
    return [[sum(x * y for x, y in zip(row, col)) % p for col in Bt] for row in A]


n4 = 0
for r, Q, p in [(2, 2, 3), (2, 3, 3), (2, 3, 5), (3, 2, 3), (3, 2, 5)]:
    lab, W0, swap = matrices(r, Q, p)
    D = len(lab)
    for R in range(1, min(Q, p) + 1):
        for s0 in range(0, Q + 2 - R):
            pts = list(range(s0, s0 + R))
            coef = lagrange_mod(pts, p)
            # F = f(W0) par Horner
            Fm = [[(coef[-1] if i == j else 0) for j in range(D)] for i in range(D)]
            for c in reversed(coef[:-1]):
                Fm = matmul(Fm, W0, p)
                for i in range(D):
                    Fm[i][i] = (Fm[i][i] + c) % p
            M = [Fm[swap[i]] for i in range(D)]
            for i in range(D):
                for k in range(D):
                    if M[i][k]:
                        assert sum(1 for a, b in zip(lab[i][1], lab[k][0]) if a != b) <= R - 1
            IM = [[((1 if i == k else 0) - M[i][k]) % p for k in range(D)] for i in range(D)]
            borne = D - sum(mult(r, Q, j) for j in pts if 0 <= j <= Q)
            assert rang_mod(IM, p) <= borne
            n4 += 1
print(f"  {n4} cas (r,Q,p) in (2,2,3),(2,3,3),(2,3,5),(3,2,3),(3,2,5), R <= p, toutes les fenêtres :")
print("  admissible et rang sur F_p <= D - somme des mult de la fenêtre")

# ---------------------------------------------------------------- D5
titre("D5. Ordres des certificats (convention : aucun arc de u_i vers u_j pour i < j)")


def dist(x, y):
    return sum(1 for s, t in zip(x, y) if s != t)


def lire(ch):
    a, d = ch.split("|")
    return tuple(map(int, a)), tuple(map(int, d))


ORDRES = {
    (2, 3, 2): ['000|110', '001|110', '011|110', '101|110', '000|101', '011|101', '000|011', '000|111'],
    (2, 4, 3): ['0000|1110', '0001|1110', '0011|1110', '0101|1110', '1001|1110', '0000|1101', '0011|1101',
                '0000|0111', '0000|1011', '0000|1111'],
    (3, 2, 2): ['11|22', '10|22', '01|22', '00|22', '01|12', '00|12', '00|21', '00|11'],
}
for (r, Q, R), L in ORDRES.items():
    U = [lire(c) for c in L]
    assert len(set(U)) == len(U)
    for a, d in U:
        assert dist(a, d) >= R
    for i, u in enumerate(U):
        for w in U[i + 1:]:
            assert dist(u[1], w[0]) >= R                          # pas d'arc u_i -> u_j, i < j
    print(f"  ({r},{Q},{R}) : ordre de {len(U)} étiquettes vérifié : {L}")
# l'ordre écrit en version 1 pour (3,2,2) n'en est pas un
v1 = [lire(c) for c in ['00|11', '00|12', '00|21', '00|22', '01|12', '01|22', '10|22', '11|22']]
montants = sum(1 for i, u in enumerate(v1) for w in v1[i + 1:] if dist(u[1], w[0]) <= 1)
assert montants > 0
print(f"  l'énumération de la version 1 pour (3,2,2) a {montants} arcs vers l'avant : ce n'était pas un ordre")
# sens du rangement du théorème 3 : tri par H(a) décroissant => triangulaire inférieure
for r, Q, R in [(2, 3, 2), (2, 4, 2), (3, 2, 1), (3, 3, 2), (4, 2, 2)]:
    hh = r // 2
    H = lambda x: sum(1 for c in x if c >= r - hh)
    W = list(itertools.product(range(r), repeat=Q))
    S = sorted([(a, d) for a in W for d in W if H(d) - H(a) >= R], key=lambda u: -H(u[0]))
    for i, u in enumerate(S):
        for w in S[i + 1:]:
            assert dist(u[1], w[0]) >= R
print("  théorème 3 : rangé par H(a) décroissant, aucun arc vers l'avant (5 cas)")

titre("Fin")
print(f"  tous les contrôles passent ; durée {time.time() - T0:.1f} s ; Python {sys.version.split()[0]}")
