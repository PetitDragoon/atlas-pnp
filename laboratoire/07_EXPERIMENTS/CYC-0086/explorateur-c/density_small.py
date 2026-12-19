#!/usr/bin/env python3
"""Cas finis exacts : loi du déséquilibre |d(F) - 1/2| sous ν=_k (n = 4, 5),
comparée à l'uniforme sur toutes les fonctions ; corrélation entre log r et
le déséquilibre (le poids r dépend-il du profil ?)."""
import sys, math
import enum_min as E
n = int(sys.argv[1]); K = int(sys.argv[2])
res, known = E.run(n, K, want_rewire=False, verbose=False)
N = 1 << n
# uniforme : |Bin(N,1/2) - N/2|
def unif_tail(th):
    return sum(math.comb(N, w) for w in range(N + 1) if abs(w / N - .5) >= th) / 2 ** N
for k in range(2, K + 1):
    r = res[k]['r']
    for th in (0.25, 0.375):
        nu = sum(1 for F in r if abs(bin(F).count('1') / N - .5) >= th) / len(r)
        rho = sum(v for F, v in r.items() if abs(bin(F).count('1') / N - .5) >= th) / sum(r.values())
        print(f"n={n} k={k} seuil {th}: ν=_k {nu:.3f}  ρ_k {rho:.3f}  uniforme {unif_tail(th):.4f}")
