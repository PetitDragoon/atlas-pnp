"""O2/O3/O5 · Requêtes ciblées aux arités 8 et 9 (CYC-0082, explorateur B).
    python3 -B cibles.py minmax n K      # existe-t-il une symétrie à influences uniformes toutes <= K/2^{n-2} ?
    python3 -B cibles.py maxtot n T      # existe-t-il une symétrie d'influence uniforme totale >= T/2^{n-2} ?
"""
import sys, time
import extremes as E

if __name__ == "__main__":
    mode, n, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    inst = E.instance_minmax(n, K) if mode == "minmax" else E.instance_maxtot(n, K)
    st, t, tr, nc = E.resout_cegar(n, inst, temps=1500, journal=lambda s: print(s, flush=True))
    print(f"{mode} n={n} borne={K}/{1 << (n - 2)} = {K / (1 << (n - 2)):.4f} : {st} ({tr} tours, {time.time() - t0:.0f} s)")
    if t:
        print(E.rapport(t, n, "   témoin :"))
