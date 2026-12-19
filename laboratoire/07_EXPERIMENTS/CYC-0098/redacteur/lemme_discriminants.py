# Contrôle numérique exact du lemme des discriminants mixtes (rédacteur, CYC-0098).
# Phi_{S,j}(B) = coefficient de prod_{a in S} t_a dans e_{s+j}(B + sum_{a in S} (t_a - 1) U_a),
# U_a = x_{.,a} y_{a,.}. Le polynôme est affine en chaque t_a (U_a est de rang un), donc
# Phi = somme_{T ⊆ S} (-1)^{|S \ T|} e_{s+j}(B + sum_{a in S \ T} (-1) U_a).
# On vérifie, sur des matrices entières aléatoires :
#   (i)  Phi_{S,j}(XY) = somme_{R ⊇ S, |R| = s+j} d_R,       d_R = det((YX)_{R,R}) ;
#   (ii) Phi_{S,j}(sigma I) = C(N - s, j) sigma^j d_S        pour un scalaire sigma ;
# puis l'identité de la retenue : somme_{S ⊆ A} (-1)^{|S|} Phi_{S,K-|S|}(XY) = 0 quand |A| = c, K = N - c > n - c.
# Usage : python3 -I lemme_discriminants.py
import random
from fractions import Fraction
from itertools import combinations
from math import comb

def det(M):
    M = [list(map(Fraction, r)) for r in M]; k = len(M); d = Fraction(1)
    for c in range(k):
        piv = next((r for r in range(c, k) if M[r][c] != 0), None)
        if piv is None: return Fraction(0)
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, k):
            f = M[r][c] / M[c][c]
            for cc in range(c, k): M[r][cc] -= f * M[c][cc]
    return d

def ek(B, k):
    n = len(B)
    if k == 0: return Fraction(1)
    return sum(det([[B[i][j] for j in P] for i in P]) for P in combinations(range(n), k))

def mul(A, B):
    return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]

def phi(B, S, j, X, Y):
    N = len(B); s = len(S); tot = Fraction(0)
    for r in range(s + 1):
        for T0 in combinations(S, r):           # T0 = les a avec t_a = 0
            Bt = [row[:] for row in B]
            for a in T0:
                for i in range(N):
                    for l in range(N):
                        Bt[i][l] -= X[i][a] * Y[a][l]
            tot += (-1) ** r * ek(Bt, s + j)
    return tot

random.seed(98)
ok = True; nb = 0
for (N, n) in ((4, 3), (5, 4), (6, 4)):
    X = [[random.randint(-3, 3) for _ in range(n)] for _ in range(N)]
    Y = [[random.randint(-3, 3) for _ in range(N)] for _ in range(n)]
    M = mul(X, Y); W = mul(Y, X)
    d = lambda R: det([[W[a][b] for b in R] for a in R]) if R else Fraction(1)
    sigma = Fraction(random.randint(2, 7))
    sI = [[sigma if i == l else Fraction(0) for l in range(N)] for i in range(N)]
    for s in range(0, n + 1):
        for S in combinations(range(n), s):
            for j in range(1, N - s + 1):
                g1 = phi(M, S, j, X, Y)
                d1 = sum((d(tuple(sorted(S + R))) for R in combinations([a for a in range(n) if a not in S], j)), Fraction(0))
                g2 = phi(sI, S, j, X, Y)
                d2 = comb(N - s, j) * sigma ** j * d(S)
                nb += 1
                if g1 != d1 or g2 != d2:
                    ok = False; print("échec", N, n, S, j, g1, d1, g2, d2)
    # identité de la retenue, pour chaque c admissible
    for c in range(1, n + 1):
        K = N - c
        if not (n - c < K): continue
        A = tuple(range(c))
        tot = sum(((-1) ** len(S) * phi(M, S, K - len(S), X, Y) for r in range(c + 1) for S in combinations(A, r)), Fraction(0))
        nb += 1
        if tot != 0:
            ok = False; print("échec retenue", N, n, c, tot)
print(f"lemme des discriminants mixtes : {nb} identités contrôlées, {'toutes exactes' if ok else 'ÉCHEC'}")
