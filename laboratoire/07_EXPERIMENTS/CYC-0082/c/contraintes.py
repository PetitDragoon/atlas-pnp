"""Codage CNF complet des symétries pliées et idempotentes d'arité n (n ≤ 9), écrit pour ce cycle.
Représentant d'une paire {x, ¬x} : celui dont le bit n-1 est nul ; variable DIMACS x (1 ≤ x < 2^(n-1)).
lit(x) = +x si x < 2^(n-1), -(¬x) sinon ; f(0) = 0, f(1…1) = 1.
Cache : clauses-n{n}.txt dans le dossier de sortie.
"""
import os, sys, pickle
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import A

ICI = os.path.dirname(os.path.abspath(__file__))
CACHE = os.environ.get("CYC82C_CACHE", os.path.join(os.environ.get("TMPDIR", "/tmp"), "cyc0082c"))


def lit(x, n):
    plein = (1 << n) - 1; h = 1 << (n - 1)
    if x == 0: return "F"
    if x == plein: return "V"
    return x if x < h else -(plein ^ x)


def clauses(n):
    os.makedirs(CACHE, exist_ok=True)
    ch = os.path.join(CACHE, f"clauses-n{n}.pkl")
    if os.path.exists(ch):
        with open(ch, "rb") as fh: return pickle.load(fh)
    L = [[lit(x, n) for x in range(1 << n)]]
    # parcours en profondeur : lignes partielles, puis clause
    res = set()
    cols = [tuple(a[j] for j in range(5)) for a in A]
    def rec(i, rows):
        if i == n:
            c = set()
            for r in rows:
                l = L[0][r]
                if l == "V": return
                if l == "F": continue
                if -l in c: return
                c.add(l)
            res.add(tuple(sorted(c)))
            return
        b = 1 << i
        for a in cols:
            rec(i + 1, (rows[0] | (b if a[0] else 0), rows[1] | (b if a[1] else 0), rows[2] | (b if a[2] else 0),
                        rows[3] | (b if a[3] else 0), rows[4] | (b if a[4] else 0)))
    rec(0, (0, 0, 0, 0, 0))
    # suppression des clauses sous-sumées (par taille croissante, test par sous-ensembles)
    res = sorted(res, key=len)
    gardees = []; vu = set()
    import itertools
    for c in res:
        sc = set(c); sub = False
        for k in range(1, len(c)):
            for t in itertools.combinations(c, k):
                if t in vu: sub = True; break
            if sub: break
        if not sub: gardees.append(c); vu.add(c)
    with open(ch, "wb") as fh: pickle.dump(gardees, fh)
    return gardees


def table(vrai, n):
    f = []
    for x in range(1 << n):
        l = lit(x, n)
        f.append(1 if l == "V" else 0 if l == "F" else int((abs(l) in vrai) == (l > 0)))
    return f


if __name__ == "__main__":
    import time
    for n in map(int, sys.argv[1:]):
        t0 = time.time(); c = clauses(n)
        print(f"arité {n} : {len(c)} clauses ({time.time() - t0:.0f} s)", flush=True)
