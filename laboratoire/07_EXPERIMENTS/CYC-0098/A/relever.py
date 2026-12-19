"""CYC-0098 · explorateur A : relève un témoin du système (n, n+1) vers (n+t, n+t+1).

Substitution sigma (monotonicité) : pour l = 1..t, x[n+l][n-1+l] = 1, y[n-1+l][n+l] = 1, et 0
pour les autres variables de la ligne n+l de X, de la colonne n+l de Y, de la colonne n-1+l de X
et de la ligne n-1+l de Y. Alors f_ij devient f'_ij (i, j <= n) ou 0, et L'(u) = L(sigma(u)) :
L'(m f_ij) = L(sigma(m) sigma(f_ij)) = 0. Le support de L' est celui de L multiplié par des
puissances des variables fixées à 1, jusqu'au degré exclu D.
Usage : python3 -I relever.py temoin.json t sortie.json
"""
import json, sys
from itertools import combinations_with_replacement
d = json.load(open(sys.argv[1])); t = int(sys.argv[2])
n, D = d["n"], d["D"]
def norm(v):
    if "." in v: return v
    return f"{v[0]}{v[1]}.{v[2]}"
uns = []
for l in range(1, t + 1):
    uns += [f"x{n + l}.{n - 1 + l}", f"y{n - 1 + l}.{n + l}"]
L = {}
for mono, c in d["temoin"]:
    u = tuple(sorted(norm(v) for v in mono))
    for e in range(D - len(u) + 1):
        for extra in combinations_with_replacement(uns, e):
            L[tuple(sorted(u + extra))] = c
json.dump({"n": n + t, "N": n + t + 1, "p": d["p"], "D": D, "construction": f"relèvement de {sys.argv[1]}",
           "temoin": [[list(u), c] for u, c in L.items()]}, open(sys.argv[3], "w"))
print(f"relevé : n={n+t}, support {len(L)}")
