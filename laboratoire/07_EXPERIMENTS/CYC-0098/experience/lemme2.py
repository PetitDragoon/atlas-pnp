"""CYC-0098 · expérimentateur · contrôle numérique du lemme des discriminants mixtes (lemme 2 de A, E3).

Pour des matrices entières aléatoires X (N × n), Y (n × N), M = XY, U_a = x_{·a} y_{a·}, E = YX,
d_S = det(E_{S,S}), et pour tout S ⊆ [n], tout j >= 1 avec s + j <= N :
  (i)  Φ_{S,j}(M) = sum_{T ⊆ [n] \\ S, |T| = j} d_{S ∪ T}
  (ii) Φ_{S,j}(I) = C(N - s, j) d_S
où Φ_{S,j}(B) = coefficient de prod_{a∈S} t_a dans e_{s+j}(B + sum_{a∈S} (t_a - 1) U_a).
Le coefficient est extrait par inclusion–exclusion sur t ∈ {0,1}^S ; la multi-affinité en t, qui
justifie cette extraction, est elle-même contrôlée (différences secondes nulles, t_a ∈ {0,1,2}).
Arithmétique exacte (fractions). Usage : python3 -I lemme2.py [essais]
"""
import json
import random
import sys
from fractions import Fraction
from itertools import combinations, product
from math import comb


def det(A):
    k = len(A)
    A = [[Fraction(v) for v in r] for r in A]
    d = Fraction(1)
    for i in range(k):
        piv = next((r for r in range(i, k) if A[r][i] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            d = -d
        d *= A[i][i]
        for r in range(i + 1, k):
            f = A[r][i] / A[i][i]
            if f:
                for c in range(i, k):
                    A[r][c] -= f * A[i][c]
    return d


def ek(B, k):
    N = len(B)
    return sum(det([[B[r][c] for c in R] for r in R]) for R in combinations(range(N), k))


def main():
    essais = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    random.seed(98)
    controles = 0
    echecs = 0
    affinite = 0
    for n in (1, 2, 3, 4):
        for N in (n + 1, n + 2):
            for _ in range(essais):
                X = [[random.randint(-3, 3) for _ in range(n)] for _ in range(N)]
                Y = [[random.randint(-3, 3) for _ in range(N)] for _ in range(n)]
                M = [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(N)] for i in range(N)]
                E = [[sum(Y[a][i] * X[i][b] for i in range(N)) for b in range(n)] for a in range(n)]
                I = [[int(i == j) for j in range(N)] for i in range(N)]

                def d(S):
                    S = sorted(S)
                    return det([[E[a][b] for b in S] for a in S]) if S else Fraction(1)

                for s in range(0, n + 1):
                    for S in combinations(range(n), s):
                        for j in range(1, N - s + 1):
                            k = s + j

                            def val(Bm, t):
                                Bt = [[Bm[r][c] + sum((t[q] - 1) * X[r][a] * Y[a][c] for q, a in enumerate(S))
                                       for c in range(N)] for r in range(N)]
                                return ek(Bt, k)

                            def phi(Bm):
                                tot = Fraction(0)
                                for t in product((0, 1), repeat=s):
                                    tot += (-1) ** (s - sum(t)) * val(Bm, t)
                                return tot

                            # multi-affinité : pour chaque a, f(t_a = 2) - 2 f(t_a = 1) + f(t_a = 0) = 0
                            if s and n <= 3:
                                for q in range(s):
                                    base = [random.randint(0, 2) for _ in range(s)]
                                    vals = []
                                    for v in (0, 1, 2):
                                        tt = list(base)
                                        tt[q] = v
                                        vals.append(val(M, tt))
                                    affinite += 1
                                    if vals[2] - 2 * vals[1] + vals[0] != 0:
                                        echecs += 1
                            gauche_i = phi(M)
                            droite_i = sum((d(set(S) | set(T)) for T in combinations([a for a in range(n) if a not in S], j)), Fraction(0))
                            gauche_ii = phi(I)
                            droite_ii = comb(N - s, j) * d(S)
                            controles += 2
                            if gauche_i != droite_i:
                                echecs += 1
                            if gauche_ii != droite_ii:
                                echecs += 1
    print(json.dumps({"controles_i_ii": controles, "controles_affinite": affinite, "echecs": echecs,
                      "verdict": "VERIFIE" if echecs == 0 else "REJETE"}, ensure_ascii=False))


if __name__ == "__main__":
    main()
