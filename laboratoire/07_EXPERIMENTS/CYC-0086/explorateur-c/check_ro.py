#!/usr/bin/env python3
"""Contrôle : à n = N = k+1, les fonctions de E=_k qui lisent les N variables
sont lues une fois, et la loi de r/2^(k-1) coïncide avec celle du calcul
combinatoire (readonce.py). Contrôle aussi la divisibilité par 2^(k-1)."""
import sys
from collections import Counter
import enum_min as E, readonce as R
n = int(sys.argv[1]); k = n - 1
res, known = E.run(n, k, want_rewire=False, verbose=False)
N, FULL, xs = E.setup(n)
def ess(F):
    c = 0
    for i in range(n):
        b = 1 << i
        g = 0
        for x in range(1 << n):
            if (F >> x) & 1 != (F >> (x ^ b)) & 1:
                c += 1; break
    return c
r = res[k]['r']
emp = Counter()
for F, v in r.items():
    if ess(F) == n:
        assert v % (1 << (k - 1)) == 0
        emp[v >> (k - 1)] += 1
At, Xt = R.compute(n)
D = R.add(At[n], Xt[n])
th = Counter({v: 2 * c for v, c in D.items()})
print("enumération :", sorted(emp.items()))
print("formule     :", sorted(th.items()))
print("identiques :", emp == th)
