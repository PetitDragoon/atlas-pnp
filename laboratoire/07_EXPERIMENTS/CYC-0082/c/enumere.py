"""Énumération complète des symétries pliées et idempotentes d'arité n (n ≤ 6) par retour arrière,
à partir des clauses de contraintes.py. Écrit les tables (bits) dans un fichier si demandé.

    python3 -B enumere.py 6
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contraintes as K


def enumere(n):
    cl = K.clauses(n); nv = (1 << (n - 1)) - 1
    par_max = [[] for _ in range(nv + 1)]
    for c in cl: par_max[max(abs(l) for l in c)].append(c)
    val = [None] * (nv + 1); sols = []
    def ok(v):
        for c in par_max[v]:
            if not any((val[abs(l)] == 1) == (l > 0) for l in c): return False
        return True
    def rec(v):
        if v > nv:
            sols.append(K.table({u for u in range(1, nv + 1) if val[u]}, n)); return
        for b in (0, 1):
            val[v] = b
            if ok(v): rec(v + 1)
        val[v] = None
    rec(1)
    return sols


if __name__ == "__main__":
    n = int(sys.argv[1]); t0 = time.time()
    s = enumere(n)
    from noyau import unate
    print(f"arité {n} : {len(s)} symétries, dont {sum(unate(f, n) for f in s)} unates ({time.time() - t0:.0f} s)")
