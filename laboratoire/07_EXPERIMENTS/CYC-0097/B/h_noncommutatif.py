# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B h_noncommutatif.py > sortie_h_noncommutatif.txt
"""Circuit de H en O(n) sans commutativité :
H = ⊕_i ⊕_{c≠c'} (S_<i Z_{i,c} S_>i)(S_<i Z_{i,c'} S_>i), avec S_<i = ∏_{j<i}(Z_{j,0}⊕Z_{j,1}).
Contrôle exhaustif dans Mat2(B) pour n = 1, 2 et aléatoire pour n = 3, 4 (graine 5)."""
import os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import MAT2 as S, us, H, points

def circuit(z, n):
    s = [S.add(z[2*i], z[2*i+1]) for i in range(n)]
    tot = S.zero
    for i in range(n):
        g, d = S.prod(s[:i]), S.prod(s[i+1:])
        for c in (0, 1):
            tot = S.add(tot, S.mul(S.mul(S.mul(g, z[2*i+c]), d), S.mul(S.mul(g, z[2*i+1-c]), d)))
    return tot

random.seed(5)
for n in (1, 2, 3, 4):
    pts = points(S, n) if n <= 2 else (tuple(random.choice(S.elems) for _ in range(2*n)) for _ in range(3000))
    tot = ec = 0
    for z in pts:
        tot += 1
        ec += circuit(z, n) != H(S, us(S, z, n))
    print(f"n={n} points={tot} écarts={ec}")
