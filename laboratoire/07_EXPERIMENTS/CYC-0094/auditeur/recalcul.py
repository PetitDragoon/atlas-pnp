#!/usr/bin/env python3
"""CYC-0094 · recalcul indépendant de l'auditeur (phase 8), 11 décembre 2026.

Écrit sans réutiliser le code du rédacteur, des explorateurs ni du contradicteur.
Bibliothèque standard seulement ; lancer avec  python3 -I -B recalcul.py
Sortie déterministe (graine fixe) ; la durée mesurée va sur la sortie d'erreur.

A. Lemme B pour D > n : P = f_n + (élément de l'idéal du cube) de degré <= D ;
   justesse sur tout le cube, sommes de support = c_x, identité (B0) pour P quelconque,
   somme des sommes de support des composantes homogènes n..D (lemme 4, partie polynomiale).
B. Théorème 0 : poids w_m et système (*), pliage Q_k calculé par substitutions à 0 et 1,
   en p = 2, 3, 5 ; témoin à k+1 blocs en excès ; borne de taille de P3 et inégalité finale.
C. Budget : seuil de la longueur chargée (l. 1074-1078) en rationnels exacts, puis contrôle
   direct avec T = floor(tau*log2 n) pour de très grands n (en logarithmes) ; seuil gamma < 1/22 ;
   récurrence d'époque normalisée ; marges des autres postes de la table du § 6.2.
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction as Fr

T0 = time.perf_counter()
rng = random.Random(9408)
ECHECS = []
NB = [0]


def ok(cond, msg):
    NB[0] += 1
    if not cond:
        ECHECS.append(msg)


# ---------------------------------------------------------------- polynômes
# Variables Z_(i,b) à la position 2i+b, i = 0..n-1. Polynôme : dict {exposants: coefficient mod p}.

def padd(P, Q, p, s=1):
    R = dict(P)
    for e, c in Q.items():
        R[e] = (R.get(e, 0) + s * c) % p
    return {e: c for e, c in R.items() if c}


def pmul(P, Q, p):
    R = {}
    for e1, c1 in P.items():
        for e2, c2 in Q.items():
            e = tuple(a + b for a, b in zip(e1, e2))
            R[e] = (R.get(e, 0) + c1 * c2) % p
    return {e: c for e, c in R.items() if c}


def pscal(P, c, p):
    return {e: (c * v) % p for e, v in P.items() if (c * v) % p}


def peval(P, a, p):
    tot = 0
    for e, c in P.items():
        v = c
        for ai, ei in zip(a, e):
            if ei:
                v = v * pow(ai, ei, p) % p
                if v == 0:
                    break
        tot += v
    return tot % p


def subst_bloc(P, i, u, v, p):
    """P|_(i <- (u,v)) avec u, v dans {0,1} : convention 0^0 = 1."""
    R = {}
    for e, c in P.items():
        a, b = e[2 * i], e[2 * i + 1]
        f = (u ** a) * (v ** b)
        if f == 0:
            continue
        e2 = list(e)
        e2[2 * i] = 0
        e2[2 * i + 1] = 0
        e2 = tuple(e2)
        R[e2] = (R.get(e2, 0) + c * f) % p
    return {e: c for e, c in R.items() if c}


def mul_var(P, j, N):
    R = {}
    for e, c in P.items():
        e2 = list(e)
        e2[j] += 1
        R[tuple(e2)] = c
    return R


def phi(P, i, n, p):
    """Phi_i(P) = Z_(i,0)(P|10 - P|00) + Z_(i,1)(P|01 - P|00)."""
    N = 2 * n
    P00 = subst_bloc(P, i, 0, 0, p)
    A = padd(subst_bloc(P, i, 1, 0, p), P00, p, -1)
    B = padd(subst_bloc(P, i, 0, 1, p), P00, p, -1)
    return padd(mul_var(A, 2 * i, N), mul_var(B, 2 * i + 1, N), p)


def binom(a, b):
    return math.comb(a, b) if 0 <= b <= a else 0


def poids(n, k):
    return [sum((-1) ** i * binom(n - m, i) for i in range(k - m + 1)) for m in range(k + 1)]


def Qk(P, n, k, p):
    w = poids(n, k)
    tot = {}
    # parcourt les J par taille, en réutilisant Phi_J pour les sur-ensembles
    for m in range(k + 1):
        for J in itertools.combinations(range(n), m):
            Q = P
            for i in J:
                Q = phi(Q, i, n, p)
                if not Q:
                    break
            if Q:
                tot = padd(tot, pscal(Q, w[m] % p, p), p)
    return tot


def m_x(x):
    e = []
    for xi in x:
        e += [1, 0] if xi == 0 else [0, 1]
    return tuple(e)


def supp(e):
    return tuple(1 if a else 0 for a in e)


def S_x(x):
    return supp(m_x(x))


def somme_support(P, x, p, degre=None):
    s = S_x(x)
    return sum(c for e, c in P.items() if supp(e) == s and (degre is None or sum(e) == degre)) % p


def cible(n, c, p):
    return {m_x(x): c[x] % p for x in itertools.product((0, 1), repeat=n) if c[x] % p}


def monome_aleatoire(N, deg):
    e = [0] * N
    for _ in range(deg):
        e[rng.randrange(N)] += 1
    return tuple(e)


def element_ideal(n, D, p, nb):
    """Somme de nb termes g * (Z_v^2 - Z_v), de degré <= D, dont certains de support S_x
    avec exposants >= 2 (adversaires de la lecture au motif)."""
    N = 2 * n
    I = {}
    for t in range(nb):
        v = rng.randrange(N)
        if t % 2 == 0:
            # terme adverse : m_x * Z_v avec v dans S_x, puis on monte encore des exposants
            x = tuple(rng.randrange(2) for _ in range(n))
            base = list(m_x(x))
            sup = [j for j in range(N) if base[j]]
            v = rng.choice(sup)
            extra = rng.randrange(0, max(1, D - n - 1) + 1)
            for _ in range(extra):
                base[rng.choice(sup)] += 1
            g = tuple(base)
            if sum(g) + 1 > D:
                g = m_x(x)
            # g * (Z_v^2 - Z_v) : degré sum(g)+1 ; on retire un Z_v pour garder le support
            g = list(g)
            if g[v] >= 1:
                g[v] -= 1
            g = tuple(g)
        else:
            g = monome_aleatoire(N, rng.randrange(0, D - 1))
        if sum(g) + 2 > D:
            continue
        cst = rng.randrange(1, p)
        e2 = list(g); e2[v] += 2
        e1 = list(g); e1[v] += 1
        I = padd(I, {tuple(e2): cst, tuple(e1): (-cst) % p}, p)
    return I


def cube(N):
    return itertools.product((0, 1), repeat=N)


# ---------------------------------------------------------------- A. lemme B, D > n
print("A · lemme B et lemme 4 (partie polynomiale) pour D > n")
for p in (2, 3, 5):
    for n, D in ((2, 3), (2, 4), (3, 4), (3, 6), (3, 8), (4, 6), (4, 8)):
        nb_P = 0
        nb_faux_motif = 0
        for essai in range(4):
            c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
            f = cible(n, c, p)
            P = padd(f, element_ideal(n, D, p, 10 + 4 * n), p)
            ok(max((sum(e) for e in P), default=0) <= D, f"deg P > D p={p} n={n} D={D}")
            juste = all(peval(P, a, p) == peval(f, a, p) for a in cube(2 * n))
            ok(juste, f"P non juste sur le cube p={p} n={n} D={D}")
            for x in itertools.product((0, 1), repeat=n):
                sx = somme_support(P, x, p)
                ok(sx == c[x] % p, f"lemme B faux p={p} n={n} D={D} x={x}")
                # lemme 4 : somme sur k = n..D des sommes de support de hom_k
                s4 = sum(somme_support(P, x, p, degre=k) for k in range(n, D + 1)) % p
                ok(s4 == c[x] % p, f"lemme 4 faux p={p} n={n} D={D} x={x}")
                if P.get(m_x(x), 0) != c[x] % p:
                    nb_faux_motif += 1
            nb_P += 1
            # (B0) sur un polynôme quelconque (non juste sur le cube), de degré <= D
            Pq = {}
            for _ in range(12):
                Pq = padd(Pq, {monome_aleatoire(2 * n, rng.randrange(0, D + 1)): rng.randrange(1, p)}, p)
            for x in itertools.product((0, 1), repeat=n):
                tot = 0
                for T in itertools.product((0, 1), repeat=n):
                    a = [0] * (2 * n)
                    for i in range(n):
                        if T[i]:
                            a[2 * i + x[i]] = 1
                    tot += (-1) ** (n - sum(T)) * peval(Pq, a, p)
                ok(tot % p == somme_support(Pq, x, p), f"(B0) faux p={p} n={n} D={D} x={x}")
        print(f"  p={p} n={n} D={D} : {nb_P} polynômes justes sur le cube ; sommes de support et lemme 4 justes ;"
              f" cases du motif fausses (lecture de degré n) : {nb_faux_motif}/{nb_P * 2 ** n}")

# ---------------------------------------------------------------- B. théorème 0
print("B · théorème 0 : poids, pliage tronqué par substitutions, témoin, taille")
nb_star = 0
for n in range(0, 41):
    for k in range(0, n + 1):
        w = poids(n, k)
        for j in range(k + 1):
            ok(sum(binom(n - j, m - j) * w[m] for m in range(j, k + 1)) == 1, f"(*) faux n={n} k={k} j={j}")
            nb_star += 1
print(f"  (*) sur Z, n <= 40 : {nb_star} égalités contrôlées")

for p in (2, 3, 5):
    for n, k in ((2, 1), (3, 1), (3, 2), (4, 1), (4, 2), (4, 3)):
        justes = 0
        tot = 0
        for essai in range(3):
            c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
            f = cible(n, c, p)
            P = padd(f, element_ideal(n, n + k, p, 8 + 3 * n), p)
            ok(max(sum(e) for e in P) <= n + k, "deg")
            ok(all(peval(P, a, p) == peval(f, a, p) for a in cube(2 * n)), "cube")
            Q = Qk(P, n, k, p)
            for x in itertools.product((0, 1), repeat=n):
                tot += 1
                v = Q.get(m_x(x), 0)
                hn = sum(cc for e, cc in Q.items() if e == m_x(x) and sum(e) == n) % p
                if v == c[x] % p and hn == v:
                    justes += 1
                ok(v == c[x] % p, f"Q_k faux p={p} n={n} k={k} x={x}")
        # témoin à k+1 blocs en excès (k < n)
        c = {x: rng.randrange(p) for x in itertools.product((0, 1), repeat=n)}
        f = cible(n, c, p)
        W = dict(f)
        if k + 1 <= n:
            prod = {tuple([0] * (2 * n)): 1}
            for i in range(n):
                if i <= k:
                    e2 = [0] * (2 * n); e2[2 * i] = 2
                    e1 = [0] * (2 * n); e1[2 * i] = 1
                    prod = pmul(prod, {tuple(e2): 1, tuple(e1): p - 1}, p)
                else:
                    e1 = [0] * (2 * n); e1[2 * i] = 1
                    prod = pmul(prod, {tuple(e1): 1}, p)
            W = padd(W, prod, p)
            ok(all(peval(W, a, p) == peval(f, a, p) for a in cube(2 * n)), "témoin non juste")
            QW = Qk(W, n, k, p)
            z = tuple([0] * n)
            lu = QW.get(m_x(z), 0)
            ok(lu == (c[z] - 1) % p, f"témoin : Q_k ne lit pas c-1 p={p} n={n} k={k}")
            ok(all(QW.get(m_x(x), 0) == c[x] % p for x in itertools.product((0, 1), repeat=n) if x != z),
               "témoin : autres cases")
            # Q_(k+1) relit juste
            if k + 1 <= n:
                QW1 = Qk(W, n, k + 1, p)
                ok(QW1.get(m_x(z), 0) == c[z] % p, "témoin : Q_(k+1)")
        print(f"  p={p} n={n} k={k} : cases justes {justes}/{tot} ; témoin à k+1 blocs lu c_0 - 1 et relu juste par Q_(k+1)")

# f_n(Z^2), D = 2n, p = 2 : Q_n juste, Q_(n-1) nul
for p in (2, 3):
    for n in (2, 3):
        c = {x: rng.randrange(1, p) for x in itertools.product((0, 1), repeat=n)}
        f = cible(n, c, p)
        Fsq = {tuple(2 * a for a in e): v for e, v in f.items()}
        ok(all(peval(Fsq, a, p) == peval(f, a, p) for a in cube(2 * n)), "f(Z^2) juste")
        Qn = Qk(Fsq, n, n, p)
        Qn1 = Qk(Fsq, n, n - 1, p)
        ok(all(Qn.get(m_x(x), 0) == c[x] % p for x in c), "Q_n sur f(Z^2)")
        ok(all(Qn1.get(m_x(x), 0) == 0 for x in c), "Q_(n-1) sur f(Z^2)")
        ok(all(Fsq.get(m_x(x), 0) == 0 for x in c), "motif nul f(Z^2)")
print("  f_n(Z^2), p = 2, 3, n = 2, 3 : motif nul, Q_n juste, Q_(n-1) nul sur toutes les cases")

# Taille de P3 : nombre de termes et majoration
for n in range(1, 30):
    for k in range(0, n + 1):
        exact = sum(binom(n, m) * 3 ** m for m in range(k + 1))
        ok(exact <= (k + 1) * (3 * n) ** k, f"P3 majoration n={n} k={k}")


# Inégalité finale du théorème 0, en logarithmes, avec n = 2^L
def seuil_theoreme0(sigma, sigmap, cc, Lmax):
    """Dernier L = log2 n (par pas de 1, L <= Lmax) où log2(c0 * s' * n^2) >= n^sigma, avec
    s' = 2(k+1)(3n)^k(s+3k+2), s = 2^(n^sigma'), k = floor(cc n^sigma / log2(3n)),
    c0 = 2^10 (constante de C' prise large). Calcul en logarithmes (n n'est jamais formé)."""
    dernier_faux = None
    for L in range(10, Lmax + 1):
        ns, nsp = 2.0 ** (sigma * L), 2.0 ** (sigmap * L)
        l3n = L + math.log2(3)
        k = math.floor(cc * ns / l3n)
        log_sp = 1 + math.log2(k + 1) + k * l3n + nsp + math.log2(1 + (3 * k + 2) / 2 ** min(nsp, 1000))
        if not 10 + log_sp + 2 * L < ns:
            dernier_faux = L
    return dernier_faux


for sigma, sigmap, cc in ((Fr(1, 2), Fr(2, 5), Fr(9, 10)), (Fr(1, 10), Fr(1, 20), Fr(1, 2)), (Fr(1, 20), Fr(1, 40), Fr(99, 100))):
    Lmax = min(3999, int(1000 / float(sigma)))
    Lf = seuil_theoreme0(float(sigma), float(sigmap), float(cc), Lmax)
    ok(Lf is not None and Lf < Lmax - 100, "théorème 0 : inégalité jamais vraie")
    print(f"  taille du théorème 0 (sigma={sigma}, sigma'={sigmap}, c={cc}) : l'inégalité log2(O(s' n^2)) < n^sigma"
          f" tient pour tout log2 n > {Lf} (contrôlé jusqu'à {Lmax})")

# ---------------------------------------------------------------- C. budget
print("C · budget : longueur chargée et autres postes (rationnels exacts)")


def seuil_B9(tau, kappa):
    # premier terme : 2^(-T) * r * n^(1+eps+kappa), 2^T >= n^tau/2 ; contre gamma * r * n^(1-tau/3)
    # exposant : 1 + eps + kappa - tau < 1 - tau/3  <=>  eps < 2 tau/3 - kappa
    return Fr(2, 3) * tau - kappa


for tau in (Fr(1, 10 ** 7), Fr(1, 1000), Fr(1, 100)):
    xi = tau / 3
    for nom, kappa in (("kappa = xi/100 (lecture littérale)", xi / 100), ("kappa -> 0 (rho après eps)", Fr(0))):
        s = seuil_B9(tau, kappa)
        print(f"  tau={tau} {nom} : B9 eps* = {s} = {s / tau} tau")
        if kappa == 0:
            ok(s == Fr(2, 3) * tau, "B9 2tau/3")
        else:
            ok(s == Fr(199, 300) * tau, "B9 199tau/300")

# Contrôle direct, sans exposants asymptotiques : n = 2^L, T = floor(tau L) (log en base 2, l. 213),
# rapport log2[(2^(-T) n^(1+eps+kappa)) / (n^(1-tau/3)/22)], au seuil +- delta.
print("  contrôle direct de B9 avec T = floor(tau log2 n), n = 2^L, tau = 1e-7, rho après eps (kappa = 0) :")
tau = Fr(1, 10 ** 7)
for delta_sign, label in ((-1, "eps = 2tau/3 - tau/100"), (+1, "eps = 2tau/3 + tau/100")):
    eps = Fr(2, 3) * tau + delta_sign * tau / 100
    ligne = []
    for L in (10 ** 9, 10 ** 10, 10 ** 11, 10 ** 12):
        T = math.floor(tau * L)
        log_rapport = -T + (1 + eps) * L - (1 - tau / 3) * L + math.log2(22)
        ligne.append(f"L={L:.0e}: {float(log_rapport):+.3g}")
        if L >= 10 ** 11:
            ok((log_rapport < 0) == (delta_sign < 0), f"B9 direct L={L} signe")
    print(f"    {label} : log2(premier terme / (X0/22)) -> " + " ; ".join(ligne))

# gamma < 1/22 : (11/12)(1+2 gamma) < 1
g = Fr(1, 22)
ok(Fr(11, 12) * (1 + 2 * g) == 1, "gamma = 1/22 frontière")
ok(Fr(11, 12) * (1 + 2 * (g - Fr(1, 10 ** 6))) < 1, "gamma < 1/22")
ok(Fr(11, 12) * (1 + 2 * (g + Fr(1, 10 ** 6))) > 1, "gamma > 1/22")
print("  l. 1165-1172, 1228 : charge par paire (11/12)(1 + 2 gamma) X0/R < X0/R  <=>  gamma < 1/22 (exact)")

# Récurrence d'époque : Phi_(j+1) = K0 (Phi_j/2 + c V), normalisée par R = K0^T
pire = Fr(0)
for K0 in (2, 3, 8, 64):
    for T in range(1, 41):
        Phi0, V, cst = Fr(10 ** 6), Fr(1), Fr(1)
        Phi = Phi0
        for _ in range(T):
            Phi = K0 * (Phi / 2 + cst * V)
        norm = Phi / Fr(K0) ** T
        reste = norm - Phi0 / Fr(2) ** T
        ok(reste <= 2 * cst * V, f"récurrence K0={K0} T={T}")
        pire = max(pire, reste / (cst * V))
print(f"  récurrence d'époque normalisée : 2^(-T) Phi0 + reste, reste <= {float(pire):.4f} * cV <= 2cV"
      " (K0 in {2,3,8,64}, T <= 40) : le second terme est O(V0), comme à la l. 1077")

# Autres postes, D = n^(1+eps), exposants de n (r en facteur commun), constantes du texte
print("  autres postes (tau = 1e-7, kappa -> 0 ; R, C_*^T, 2^T <= n^(1e-7), l. 836) :")
tau = Fr(1, 10 ** 7)
xi = tau / 3
lgR = Fr(1, 10 ** 7)
postes = [
    ("B10 l. 1072-1078, second terme O(V0) = r n^(0,8+eps)", Fr(1) - xi - Fr(8, 10)),
    ("B13 l. 1088, reconstruction r n^(0,82+eps) <= r n^0,95 (prudent)", Fr(95, 100) - Fr(82, 100)),
    ("B13 fin : R T V0 C_*^T = r n^(0,8+eps+2e-7) <= r n^0,95", Fr(95, 100) - Fr(8, 10) - 2 * lgR),
    ("B14 l. 1093-1095, 1216, profils r n^(0,82+eps) <= r n^0,90", Fr(90, 100) - Fr(82, 100)),
    ("B15 l. 1121, étiquetage R^128 n^0,003 V0 <= r n^0,95", Fr(95, 100) - Fr(803, 1000) - 128 * lgR),
    ("B20 l. 1242-1248, descripteurs V0 n^0,001 <= r n^0,95 (partie en D)", Fr(95, 100) - Fr(801, 1000)),
]
attendus = {"B10": Fr(1, 5) - tau / 3, "B14": Fr(2, 25), "B15": Fr(147, 1000) - Fr(128, 10 ** 7)}
for nom, s in postes:
    print(f"    {nom} : eps* = {float(s):.7g} ; marge à eps = 0 : n^{float(s):.4g}")
    ok(s > 1000 * Fr(2, 3) * tau, f"poste {nom} mord avant B9")
    for cle, val in attendus.items():
        if nom.startswith(cle):
            ok(s == val, f"{cle} valeur")
# B21 : terme O~(X0) sous r n^(1-xi/2)/2 : kappa < xi/2, indépendant de eps
print(f"    B21 l. 1271 : O~(X0) < r n^(1-xi/2)/2  <=>  kappa < xi/2 = {xi / 2} : indépendant de eps")
# B20, terme O(X0) : ne tient PAS sous r n^0,95 ; il relève du terme O~(X0) de la l. 1271
ok(Fr(1) - xi > Fr(95, 100), "X0 > r n^0,95")
print("    B20, terme O(X0) des bits entre cellules : 1 - xi > 0,95, il ne tient pas sous r n^0,95 ;"
      " il entre dans le terme O~(X0) de la l. 1271 (réserve d'écriture)")
# B2, B1 : sans seuil pour D polynomial
for L in (10 ** 3, 10 ** 6, 10 ** 9):
    rho = Fr(1, 100)
    # B2 : log2(R (2D-1)) <= log2 r = n^rho ; ici eps = 1e-7
    gauche = float(lgR) * L + 1 + (1 + 1e-7) * L
    droite = 2.0 ** (float(rho) * L) if float(rho) * L < 1000 else float("inf")
    if L >= 10 ** 6:
        ok(gauche < droite, "B2")
print("    B2 l. 316, 1292 : log2(R(2D-1)) = O(log n) <= n^rho = log2 r pour n grand (marge exponentielle)")
print("    B1 l. 290-296 : log2(c0 s (D+1)^2) = n^sigma' + O(log n) < n^sigma pour tout sigma' < sigma")
# Portée de la remarque « croissance polynomiale de degré ~1,1 en t » (§ 1, (E)) :
# vraie pour une croissance en t/r = n^(0,8+eps) (part par processeur), fausse en t lui-même,
# car t >= r = 2^(n^rho) : t^(1+delta) dépasse r n^0,95 pour n grand, même à eps = 0.
rho = 0.01
for delta in (0.1, 0.01):
    L = 10 ** 6
    nr = 2.0 ** (rho * L) if rho * L < 1000 else None
    # log2(t^(1+delta)) >= (1+delta) n^rho  contre  log2(r n^0,95) = n^rho + 0,95 L
    if nr is None:
        nr_log = rho * L  # log2(n^rho) ; on compare en log de log
        ok(math.log2(delta) + rho * L > math.log2(0.95 * L), "t^(1+delta) > r n^0,95")
print("  (E), remarque « degré ~1,1 en t » : une croissance t^(1+delta), delta > 0, dépasse r n^0,95 dès que"
      " delta n^rho > 0,95 log2 n (t >= r = 2^(n^rho)) ; la remarque ne vaut que pour la part par processeur t/r"
      f" (0,90/0,82 = {0.90 / 0.82:.4f}, 0,95/0,8 = {0.95 / 0.8:.4f})")
# Valeurs explicites
eps_max = Fr(2, 3) * Fr(1, 10 ** 7)
ok(float(eps_max) < 6.7e-8, "6,7e-8")
print(f"  2tau/3 <= {float(eps_max):.4g} ; n^eps > 2 seulement pour log2 n > {float(1 / eps_max):.4g}")
# Contrefactuel logarithme naturel
ln2 = Fr(math.log(2)).limit_denominator(10 ** 12)
for nom, kappa in (("kappa = xi/100", Fr(1, 300)), ("kappa -> 0", Fr(0))):
    print(f"  contrefactuel T = floor(tau ln n) ({nom}) : eps < {float(ln2 - Fr(1, 3) - kappa):.4f} tau")
# Cible D = 2n : rapport (premier terme)/X0 <= 4 n^(kappa - 2tau/3)
for L in (10 ** 9, 10 ** 12):
    T = math.floor(Fr(1, 10 ** 7) * L)
    rapport_log = 1 - T + float(Fr(1, 3 * 10 ** 7)) * L  # log2(2n * n^0 / 2^T / n^(1 - tau/3) * n)
    borne_log = 2 - float(Fr(2, 3 * 10 ** 7)) * L
    ok(rapport_log <= borne_log + 1e-9, "D = 2n borne 4 n^(-2tau/3)")
print("  cible D = 2n : log2[(2^(-T) 2n r)/X0] <= log2[4 n^(-2tau/3)] contrôlé pour log2 n = 1e9, 1e12")

print(f"BILAN : {NB[0]} contrôles, {len(ECHECS)} échecs")
for e in ECHECS[:20]:
    print("  ÉCHEC :", e)
print(f"durée mesurée : {time.perf_counter() - T0:.2f} s", file=sys.stderr)
sys.exit(1 if ECHECS else 0)
