"""Obstruction « à une orbite » aux symétries cycliques d'arité m : un mot x tel qu'une matrice à colonnes
dans A ait ses cinq lignes parmi les rotations de x, et une autre ses cinq lignes parmi les rotations de ¬x.
Alors une symétrie cyclique f vérifierait f(x) = 1 et f(¬x) = 1, contre le pliage.

    python3 -B orbite.py MMIN MMAX
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import A

PREF = [set() for _ in range(6)]
for a in A:
    for j in range(6): PREF[j].add(a[:j])


def decalages(x, m):
    """Un 5-uplet (s_1 = 0, s_2, ..., s_5) tel que la colonne i = (x[i - s_1], ..., x[i - s_5]) soit dans A pour tout i, ou None."""
    def rec(s):
        j = len(s)
        cols_ok = all(tuple(x[(i - t) % m] for t in s) in PREF[j] for i in range(m))
        if not cols_ok: return None
        if j == 5: return tuple(s)
        for t in range(m):
            r = rec(s + [t])
            if r: return r
        return None
    return rec([0])


def obstruction(m):
    vus = set()
    for v in range(1 << m):
        x = tuple((v >> i) & 1 for i in range(m))
        if x in vus: continue
        for k in range(m): vus.add(x[k:] + x[:k])
        w = sum(x)
        if not (4 * m <= 9 * w <= 5 * m): continue   # nécessaire : (3,2,2,1,1)·a ≥ 4 pour a ∈ A
        s = decalages(x, m)
        if not s: continue
        nx = tuple(1 - b for b in x)
        s2 = decalages(nx, m)
        if s2: return x, s, s2
    return None


if __name__ == "__main__":
    for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        r = obstruction(m)
        if r:
            x, s, s2 = r
            print(f"m = {m} : x = {''.join(map(str, x))}, décalages pour x {s}, pour ¬x {s2}", flush=True)
        else:
            print(f"m = {m} : pas d'obstruction à une orbite", flush=True)
