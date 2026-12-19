# CYC-0086 · rédacteur · v2 (réponse à la critique, objection 5) : Λ_RO(N) pondéré par les classes normalisées et par les programmes ordonnés.
# Λ_RO(N) avec deux pondérations : classes normalisées (s) et programmes ordonnés (Σ e(Γ), e = k!/∏ tailles)
from fractions import Fraction
from itertools import combinations
from math import factorial
import sys
def run(N, base):
    M = 1 << N; FULL = (1 << M) - 1
    var = [sum(1 << x for x in range(M) if x >> i & 1) for i in range(N)]
    def ops(u, v):
        L = [u & v, u & (FULL ^ v), (FULL ^ u) & v, u | v]
        if base == 'B2': L.append(u ^ v)
        return L
    memo = {}
    def forms(S):  # S : tuple trié de variables ; renvoie dict tt -> liste de (k, prod)
        if S in memo: return memo[S]
        if len(S) == 1:
            res = {var[S[0]]: [(0, 1)]}
        else:
            res = {}
            first = S[0]; rest = S[1:]
            for r in range(0, len(rest)):
                for extra in combinations(rest, r):
                    A = (first,) + extra
                    B = tuple(x for x in S if x not in A)
                    if not B: continue
                    FA, FB = forms(A), forms(B)
                    for u, la in FA.items():
                        for v, lb in FB.items():
                            for w in ops(u, v):
                                lst = res.setdefault(w, [])
                                for (k1, p1) in la:
                                    for (k2, p2) in lb:
                                        k = k1 + k2 + 1
                                        lst.append((k, p1 * p2 * k))
        memo[S] = res
        return res
    F = forms(tuple(range(N)))
    k = N - 1
    s = [len(l) for l in F.values()]
    o = [sum(Fraction(factorial(k), p) for (_, p) in l) for l in F.values()]
    def lam(w):
        n = len(w); tot = sum(w); bar = Fraction(tot, n)
        return sum(max(Fraction(0), 1 - Fraction(x) / bar) for x in w) / n
    return len(F), sum(s), lam(s), lam(o)
for base in ('B2', 'ET'):
    for N in (3, 4, 5):
        nf, ss, l1, l2 = run(N, base)
        print(base, N, 'fonctions normales', nf, 'Σs', ss, 'Λ(s)=%.4f' % float(l1), 'Λ(ord)=%.4f' % float(l2), l2 if N < 5 else '')
