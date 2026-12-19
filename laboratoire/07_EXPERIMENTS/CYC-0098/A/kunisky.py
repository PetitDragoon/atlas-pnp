"""CYC-0098 · explorateur A : témoin de Kunisky et Yu (forme L_q), relevé par substitution.

Petit système : q termes, q + 1 lignes. L(1) = q!, et pour S ⊆ [q] de taille k <= kmax, i_a, j_a :
  L( prod_{a in S} x[i_a][a] y[a][j_a] ) = (q - k)! * prod_a delta(i_a, j_a),   0 ailleurs.
(C'est q! fois la forme L_q de Kunisky et Yu 2026, prop. 4.1 ; entière, donc valable sur Z
et sur tout F_p.) Elle exclut les certificats de degré <= 2(kmax) dès que (q)_{kmax} est
inversible, c.-à-d. sur Q pour kmax = q, et sur F_p pour kmax <= p - 1 avec q = p - 1.

Relèvement au système (n, N = n + 1), n >= q : pour l = 1..n-q, on pose x[q+l][q-1+l] = 1,
y[q-1+l][q+l] = 1, et 0 pour les autres variables de la ligne q+l de X, de la colonne q+l de Y,
de la colonne q-1+l de X et de la ligne q-1+l de Y. Alors XY = diag(X'Y', 1, ..., 1) et
L'(u) = L(sigma(u)) est un témoin pour le grand système au même degré.

Usage : python3 -I kunisky.py p q n D --sortie fichier.json   (p = 0 : entiers)
  D = degré exclu (pair), D <= 2q.
"""
import json
import sys
from itertools import combinations, product, combinations_with_replacement
from math import factorial

p, q, n, D = map(int, sys.argv[1:5])
ch = sys.argv[sys.argv.index("--sortie") + 1]
N = n + 1
kmax = D // 2
L = {}
for k in range(kmax + 1):
    for S in combinations(range(q), k):
        for iis in product(range(q + 1), repeat=k):
            mono = [f"x{i}.{a}" for i, a in zip(iis, S)] + [f"y{a}.{i}" for i, a in zip(iis, S)]
            L[tuple(sorted(mono))] = factorial(q - k)
# relèvement : multiplier par des puissances des variables fixées à 1
uns = []
for l in range(1, n - q + 1):
    uns += [f"x{q + l}.{q - 1 + l}", f"y{q - 1 + l}.{q + l}"]
Lr = {}
for u, v in L.items():
    reste = D - len(u)
    for e in range(reste + 1):
        for extra in combinations_with_replacement(uns, e):
            Lr[tuple(sorted(u + extra))] = v
if p:
    Lr = {u: v % p for u, v in Lr.items() if v % p}
json.dump({"n": n, "N": N, "p": p, "D": D, "construction": f"L_{q} de Kunisky-Yu relevée",
           "temoin": [[list(u), v] for u, v in Lr.items()]}, open(ch, "w"))
print(f"p={p} q={q} n={n} D={D} : support {len(Lr)}")
