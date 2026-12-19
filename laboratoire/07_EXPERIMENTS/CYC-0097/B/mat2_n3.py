# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B mat2_n3.py > sortie_mat2_n3.txt
"""Mat2(B), non commutatif : βc = 3. Peut-on atteindre |D(z)| = 3 pour n = 3 ?
Recherche aléatoire (non exhaustive : 16^6 points), graine fixée."""
import os
import random
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from semianneaux import MAT2, us, H, Dset

random.seed(97)
S = MAT2
for n, essais in ((3, 200000),):
    best, ex = 0, None
    for _ in range(essais):
        z = tuple(random.choice(S.elems) for _ in range(2 * n))
        U = us(S, z, n)
        D = Dset(S, U, H(S, U))
        if len(D) > best:
            best, ex = len(D), (z, sorted(D))
    print(f"n={n} essais={essais} max|D| trouvé={best} exemple={ex}")
