"""CYC-0089, explorateur B : recherche numerique (reels, flottants) d'une completion
de rang k de I - M sur B' (moindres carres alternes).  Sert d'oracle : un residu
nul suggere qu'une matrice admissible de rang k existe ; ce n'est PAS un certificat.
Usage : python3 als_minrank.py r Q R k [essais]
"""
import random
import sys
from commun import etiquettes, graphe


def resoudre(A, b):
    n = len(A)
    M = [row[:] + [bb] for row, bb in zip(A, b)]
    for c in range(n):
        p = max(range(c, n), key=lambda i: abs(M[i][c]))
        M[c], M[p] = M[p], M[c]
        if abs(M[c][c]) < 1e-14:
            M[c][c] = 1e-14
        for i in range(n):
            if i != c:
                f = M[i][c] / M[c][c]
                if f:
                    for j in range(c, n + 1):
                        M[i][j] -= f * M[c][j]
    return [M[i][n] / M[i][i] for i in range(n)]


def als(fix, n, k, iters=400, lam=1e-9, graine=0):
    rnd = random.Random(graine)
    U = [[rnd.gauss(0, 1) for _ in range(k)] for _ in range(n)]
    V = [[rnd.gauss(0, 1) for _ in range(k)] for _ in range(n)]
    fixT = [[] for _ in range(n)]
    for i in range(n):
        for j in fix[i]:
            fixT[j].append(i)
    def etape(U, V, F):
        for i in range(n):
            A = [[lam * (a == b) for b in range(k)] for a in range(k)]
            bvec = [0.0] * k
            for j in F[i]:
                vj = V[j]
                t = 1.0 if i == j else 0.0
                for a in range(k):
                    va = vj[a]
                    bvec[a] += va * t
                    Aa = A[a]
                    for b in range(k):
                        Aa[b] += va * vj[b]
            U[i] = resoudre(A, bvec)
    res = None
    for it in range(iters):
        etape(U, V, fix)
        etape(V, U, fixT)
        if it % 50 == 49 or it == iters - 1:
            res = sum((sum(U[i][a] * V[j][a] for a in range(k)) - (1.0 if i == j else 0.0)) ** 2
                      for i in range(n) for j in fix[i])
            if res < 1e-20:
                break
    return res, U, V


def main():
    r, Q, R, k = map(int, sys.argv[1:5])
    essais = int(sys.argv[5]) if len(sys.argv) > 5 else 5
    lab = etiquettes(r, Q)
    Bp, succ = graphe(lab, R)
    n = len(Bp)
    fix = [[j for j in range(n) if not (succ[i] >> j & 1)] for i in range(n)]
    for g in range(essais):
        res, U, V = als(fix, n, k, graine=g)
        print(f"r={r} Q={Q} R={R} |B'|={n} rang cible k={k} essai {g}: residu {res:.3e}")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
