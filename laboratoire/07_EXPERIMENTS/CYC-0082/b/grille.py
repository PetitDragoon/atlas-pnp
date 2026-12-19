"""O4 · Grille de couples de blocs (s1, s2) : existe-t-il une symétrie bloc-symétrique pliée idempotente ?
    python3 -B grille.py SMIN SMAX ECART
"""
import sys, time
import blocs as B

if __name__ == "__main__":
    lo, hi, ec = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    for s1 in range(lo, hi + 1):
        VS1 = B.V(s1)
        ligne = []
        for s2 in range(s1, s1 + ec + 1):
            if s1 % 2 == 0 and s2 % 2 == 0:
                ligne.append(f"({s1},{s2}):--")
                continue
            st, g, nc, tr = B.cherche(s1, s2, VS1=VS1)
            ligne.append(f"({s1},{s2}):{'S' if st == 'SAT' else ('U' if st == 'UNSAT' else '?')}")
        print(" ".join(ligne), f"[{time.time() - t0:.0f} s]", flush=True)
