"""CYC-0085, explorateur B : coûts exacts à n = 5 jusqu'au coût L+1.

Réutilise couts.py du cycle 84 (copie non modifiée) : parcours en largeur des
ensembles de fonctions normales, réduction par le groupe des permutations et
translations des entrées. Les coûts trouvés sont exacts jusqu'à L+1 (états
stockés jusqu'au niveau L). Sortie : couts_n5_L{L}.txt, une ligne
« table_hex cout » par fonction F (pas seulement normale) de coût <= L+1.
Usage : python3 -B ej5.py L
"""
import sys
import time
from couts import couts_exacts

def main(L):
    n = 5
    t0 = time.time()
    M, cout, _ = couts_exacts(n, L)
    FULL = M.FULL
    out = {}
    for g, c in cout.items():
        out[g] = c
        out[g ^ FULL] = c
    out[FULL] = 0
    for x in M.X:
        out[x ^ FULL] = 1
    hist = {}
    with open(f"couts_n5_L{L}.txt", "w") as fh:
        for f in sorted(out):
            fh.write(f"{f:x} {out[f]}\n")
            hist[out[f]] = hist.get(out[f], 0) + 1
    print("n=5 histogramme des couts exacts <=", L + 1, sorted(hist.items()),
          f"{time.time()-t0:.0f}s", flush=True)

if __name__ == "__main__":
    main(int(sys.argv[1]))
