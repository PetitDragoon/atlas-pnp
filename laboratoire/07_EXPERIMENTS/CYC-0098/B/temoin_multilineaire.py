"""CYC-0098 · B · témoin multilinéaire de L2, écrit par sa formule.

L(1) = 1 ; pour S partie de [n] de taille s et des lignes a_k, b_k (k dans S) :
  L( prod_{k in S} x_{a_k,k} y_{k,b_k} ) = c_s * prod_{k in S} delta(a_k, b_k),  c_s = (n-s)!/n! ;
L = 0 sur tout autre monôme. Défini dès que n! est inversible (p = 0 ou p > n).
Il annule m f_{ij} pour deg m <= 2n - 2, donc aucun certificat de degré <= 2n : D >= 2(n+1).
Sur Q, on écrit n! L (valeurs entières (n-s)!) ; modulo p, les valeurs c_s mod p.
Usage : python3 -I temoin_multilineaire.py n p sortie.txt
"""
import sys
from math import factorial
from itertools import combinations, product

n, p = int(sys.argv[1]), int(sys.argv[2])
N = n + 1
assert p == 0 or p > n
lignes = []
for s in range(n + 1):
    if p == 0:
        val = factorial(n - s)  # n! * c_s
    else:
        val = factorial(n - s) * pow(factorial(n) % p, p - 2, p) % p
    for S in combinations(range(n), s):
        for a in product(range(N), repeat=s):
            mon = []
            for k, ak in zip(S, a):
                mon.append(ak * n + k)
                mon.append(N * n + k * N + ak)
            lignes.append((val, sorted(mon)))
with open(sys.argv[3], "w") as fh:
    fh.write(f"{n} {p} {2 * n - 2} {len(lignes)}\n")
    for v, m in lignes:
        fh.write(f"{v} {len(m)} " + " ".join(map(str, m)) + "\n")
print(f"{sys.argv[3]} : n={n} p={p} support {len(lignes)} ; Dm = {2*n-2}")
