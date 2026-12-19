#!/usr/bin/env python3
"""Sondage du lead de la route « Accélérer 3-SAT », 9 décembre 2026. Non audité.

Objet : l'inégalité qui porterait un plancher dans le modèle général de Dias et Lima.

Soit N(T) une matrice k x k de polynômes rationnels de degré <= R, avec N(0) = I.
Alors det N est un polynôme non nul de degré <= k R, et pour tout point t :
    multiplicité de t comme racine de det N  >=  k - rang N(t)
(forme de Smith de N sur l'anneau principal Q[T]). Donc, pour des points distincts t_1..t_m :
    somme des (k - rang N(t_i))  <=  k R,
et si rang N(t_i) <= rho pour tout i :  rho >= k (1 - R/m).

Le programme vérifie l'inégalité en arithmétique exacte (fractions) sur trois familles :
 (A) matrices aléatoires N = I + T A_1 + ... + T^R A_R (pas de chute de rang attendue) ;
 (B) produits de facteurs I - (T/t_i) P_i, P_i projecteurs diagonaux dans une même base
     (chutes de rang choisies ; degré = nombre de facteurs) ;
 (C) interpolation de Lagrange : N(t_i) = L_i de rang imposé, N(0) = I (degré = nombre de points).
Il affiche, pour (B) et (C), la valeur de k (1 - R/m) et le plus grand rang observé.
Bibliothèque standard seulement.
"""
from fractions import Fraction as F
import random


def rang(M):
    M = [row[:] for row in M]
    r, n, m = 0, len(M), len(M[0])
    for c in range(m):
        p = next((i for i in range(r, n) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(r + 1, n):
            if M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def det(M):
    M = [row[:] for row in M]
    n, d = len(M), F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None:
            return F(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d


def evalue(coeffs, t):
    """coeffs[j] = matrice du coefficient de T^j."""
    k = len(coeffs[0])
    return [[sum(coeffs[j][a][b] * F(t) ** j for j in range(len(coeffs))) for b in range(k)] for a in range(k)]


def polmul(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def det_polynome(coeffs):
    """Déterminant comme polynôme, par évaluation en k R + 1 points et interpolation de Lagrange."""
    k, R = len(coeffs[0]), len(coeffs) - 1
    pts = [F(-(i + 1), 7) for i in range(k * R + 1)]   # points hors des t entiers et de 0
    vals = [det(evalue(coeffs, x)) for x in pts]
    poly = [F(0)]
    for i, xi in enumerate(pts):
        num, den = [F(1)], F(1)
        for j, xj in enumerate(pts):
            if j != i:
                num = polmul(num, [-xj, F(1)])
                den *= xi - xj
        poly = [a + b for a, b in zip(poly + [F(0)] * (len(num) - len(poly)), [c * vals[i] / den for c in num])]
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def multiplicite(poly, t):
    m, p = 0, poly[:]
    while True:
        q, r = [F(0)] * (len(p) - 1), F(0)
        for c in reversed(p):          # division synthétique par (T - t)
            r = c + r * t
            q = [r] + q[:-1] if q else q
        # reste = valeur en t
        val = sum(c * F(t) ** j for j, c in enumerate(p))
        if val != 0 or len(p) == 1:
            return m
        # quotient exact
        quo, acc = [], F(0)
        for c in reversed(p):
            acc = c + acc * t
            quo.append(acc)
        quo = list(reversed(quo[:-1]))
        p, m = quo, m + 1


def controle(nom, coeffs, points):
    k, R = len(coeffs[0]), len(coeffs) - 1
    assert evalue(coeffs, 0) == [[F(int(a == b)) for b in range(k)] for a in range(k)]
    poly = det_polynome(coeffs)
    assert poly[0] == 1 and len(poly) - 1 <= k * R
    somme, rmax = 0, 0
    for t in points:
        rg = rang(evalue(coeffs, t))
        mu = multiplicite(poly, t)
        assert mu >= k - rg, (nom, t, mu, k - rg)
        somme += k - rg
        rmax = max(rmax, rg)
    assert somme <= k * R
    return k, R, len(points), somme, rmax, len(poly) - 1


def identite(k):
    return [[F(int(a == b)) for b in range(k)] for a in range(k)]


def main():
    random.seed(20261209)
    print("famille   k  R  m   somme des chutes  <= k R   plus grand rang   k(1 - R/m)   deg det")
    # (A)
    for k, R in [(3, 1), (4, 2), (5, 2)]:
        coeffs = [identite(k)] + [[[F(random.randint(-3, 3)) for _ in range(k)] for _ in range(k)] for _ in range(R)]
        k_, R_, m, s, rmax, dg = controle("A", coeffs, [1, 2, 3, 4, 5, 6])
        print(f"   A     {k_:2d} {R_:2d} {m:2d}   {s:6d}           {k_ * R_:4d}     {rmax:6d}          {k_ * (1 - R_ / m):6.2f}     {dg:4d}")
    # (B) produit de facteurs diagonaux conjugués par une même base
    for k, rangs_proj in [(4, [2, 3, 1]), (5, [4, 4, 4, 2]), (6, [5, 5, 5, 5, 5])]:
        while True:
            S = [[F(random.randint(-2, 2)) for _ in range(k)] for _ in range(k)]
            if det(S) != 0:
                break
        # inverse de S par Gauss-Jordan
        A = [S[i][:] + identite(k)[i] for i in range(k)]
        for c in range(k):
            p = next(i for i in range(c, k) if A[i][c] != 0)
            A[c], A[p] = A[p], A[c]
            A[c] = [x / A[c][c] for x in A[c]]
            for i in range(k):
                if i != c and A[i][c] != 0:
                    A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[c])]
        Sinv = [row[k:] for row in A]
        mult = lambda X, Y: [[sum(X[a][c] * Y[c][b] for c in range(k)) for b in range(k)] for a in range(k)]
        coeffs = [identite(k)]
        for i, d in enumerate(rangs_proj):
            t = i + 1
            diag = random.sample(range(k), d)
            P = mult(mult(S, [[F(int(a == b and a in diag)) for b in range(k)] for a in range(k)]), Sinv)
            # multiplier le polynôme matriciel par (I - (T/t) P)
            nouveau = [[[F(0)] * k for _ in range(k)] for _ in range(len(coeffs) + 1)]
            for j, Cj in enumerate(coeffs):
                for a in range(k):
                    for b in range(k):
                        nouveau[j][a][b] += Cj[a][b]
                CP = mult(Cj, P)
                for a in range(k):
                    for b in range(k):
                        nouveau[j + 1][a][b] -= CP[a][b] / t
            coeffs = nouveau
        pts = list(range(1, len(rangs_proj) + 1))
        k_, R_, m, s, rmax, dg = controle("B", coeffs, pts)
        print(f"   B     {k_:2d} {R_:2d} {m:2d}   {s:6d}           {k_ * R_:4d}     {rmax:6d}          {k_ * (1 - R_ / m):6.2f}     {dg:4d}")
    # (C) Lagrange : N(t_i) = L_i de rang rho, N(0) = I
    for k, m, rho in [(4, 3, 1), (5, 4, 2), (6, 3, 0)]:
        pts = list(range(1, m + 1))
        noeuds = [0] + pts
        cibles = [identite(k)]
        for _ in pts:
            U = [[F(random.randint(-2, 2)) for _ in range(rho)] for _ in range(k)]
            V = [[F(random.randint(-2, 2)) for _ in range(k)] for _ in range(rho)]
            cibles.append([[sum(U[a][c] * V[c][b] for c in range(rho)) for b in range(k)] for a in range(k)])
        coeffs = [[[F(0)] * k for _ in range(k)] for _ in range(m + 1)]
        for i, xi in enumerate(noeuds):
            num, den = [F(1)], F(1)
            for j, xj in enumerate(noeuds):
                if j != i:
                    num = polmul(num, [F(-xj), F(1)])
                    den *= F(xi - xj)
            for j, c in enumerate(num):
                for a in range(k):
                    for b in range(k):
                        coeffs[j][a][b] += cibles[i][a][b] * c / den
        k_, R_, m_, s, rmax, dg = controle("C", coeffs, pts)
        print(f"   C     {k_:2d} {R_:2d} {m_:2d}   {s:6d}           {k_ * R_:4d}     {rmax:6d}          {k_ * (1 - R_ / m_):6.2f}     {dg:4d}")
    print()
    print("Toutes les assertions passent : la multiplicité de chaque racine du déterminant est au moins la chute de rang,")
    print("et la somme des chutes de rang ne dépasse jamais k R. Dans (C), le degré vaut le nombre de points : la borne")
    print("k (1 - R/m) y est nulle, comme il se doit ; on ne peut pas forcer un petit rang en plus de R points.")


if __name__ == "__main__":
    main()
