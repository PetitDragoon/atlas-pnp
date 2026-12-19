#!/usr/bin/env python3
"""CYC-0086 A (variante base des huit types ET, sans XOR) : loi exacte de s(F) = prod (2b-3)!! sous l'uniforme des fonctions de lecture unique
sur N variables etiquetees (toutes essentielles), base B2, par series generatrices exponentielles.
Classes normalisees au signe de sortie pres :
  X = sum_{b>=2} SET_b(L + P)            (racine XOR ; enfants : litteral ou bloc ET, au signe pres)
  P = sum_{b>=2} SET_b(2L + 2X + P)      (racine de type ET : facteurs litteraux signes, XOR signes,
                                            ou negation forcee d'un produit)
Nombre de fonctions sur N variables (N >= 2) : 2 N! [z^N](X + P).
Chaque bloc d'arite b multiplie s par (2b-3)!!.
Sortie : N, |RO_N|, Lambda_RO(N) = TV(uniforme, ponderation par s), E log s, Var log s,
log(s-barre) - E log s, et controle Sum s = 2 * 5^(N-1) (2N-3)!! (= 10^(N-1)(2N-3)!! classes / 2^(N-2)).
"""
import sys, math
from fractions import Fraction
from collections import defaultdict

def dfact(b):
    r = 1
    for j in range(2 * b - 3, 0, -2): r *= j
    return r

def dmul(A, B):
    out = defaultdict(Fraction)
    for s1, a in A.items():
        for s2, b in B.items():
            out[s1 * s2] += a * b
    return out

def dadd(A, B, ca=1, cb=1):
    out = defaultdict(Fraction)
    for s, a in A.items(): out[s] += ca * a
    for s, b in B.items(): out[s] += cb * b
    return out

def run(Nmax):
    L = [dict() for _ in range(Nmax + 1)]; L[1] = {1: Fraction(1)}
    X = [dict() for _ in range(Nmax + 1)]
    P = [dict() for _ in range(Nmax + 1)]
    CX = [dict() for _ in range(Nmax + 1)]; CP = [dict() for _ in range(Nmax + 1)]
    CX[1] = {1: Fraction(1)}; CP[1] = {1: Fraction(2)}
    # QX[b][M], QP[b][M]
    QX = {1: [dict() for _ in range(Nmax + 1)]}; QP = {1: [dict() for _ in range(Nmax + 1)]}
    QX[1][1] = CX[1]; QP[1][1] = CP[1]
    rows = []
    for N in range(2, Nmax + 1):
        for b in range(2, N + 1):
            for Q, C in ((QX, CX), (QP, CP)):
                if b not in Q: Q[b] = [dict() for _ in range(Nmax + 1)]
                acc = defaultdict(Fraction)
                for j in range(1, N - (b - 1) + 1):
                    if C[j] and Q[b - 1][N - j]:
                        for s, v in dmul(C[j], Q[b - 1][N - j]).items(): acc[s] += v
                Q[b][N] = dict(acc)
        xs = defaultdict(Fraction); ps = defaultdict(Fraction)
        for b in range(2, N + 1):
            f = dfact(b); fb = math.factorial(b)
            for s, v in QX[b][N].items(): xs[s * f] += v / fb
            for s, v in QP[b][N].items(): ps[s * f] += v / fb
        X[N] = {}; P[N] = dict(ps)
        CX[N] = dict(P[N]); CP[N] = dict(dadd(X[N], P[N], 0, 1))
        QX[1][N] = CX[N]; QP[1][N] = CP[N]
        tot = dadd(X[N], P[N])
        cnt = {s: 2 * math.factorial(N) * v for s, v in tot.items()}
        assert all(c.denominator == 1 for c in cnt.values())
        cnt = {s: int(c) for s, c in cnt.items()}
        T = sum(cnt.values()); S = sum(s * c for s, c in cnt.items())
        assert S == 2 * 4 ** (N - 1) * dfact(N), (N, S)
        lam = sum(c * max(Fraction(0), Fraction(1, T) - Fraction(s, S)) for s, c in cnt.items())
        Elog = sum(c * math.log(s) for s, c in cnt.items()) / T
        Vlog = sum(c * (math.log(s) - Elog) ** 2 for s, c in cnt.items()) / T
        gap = math.log(S / T) - Elog
        rows.append((N, T, float(lam), Elog, Vlog, gap, len(cnt)))
        print(f"N={N:2d} |RO|={T} Lambda_RO={float(lam):.6f} Elog s={Elog:.4f} Var log s={Vlog:.4f} log sbar - Elog s={gap:.4f} (#valeurs de s : {len(cnt)})", flush=True)
        if N == 3: print("   Lambda_RO(3) =", lam)
    return rows

if __name__ == '__main__':
    run(int(sys.argv[1]))
