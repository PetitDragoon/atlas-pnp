"""Question 7 : sans carrés dans Z_max (une évaluation identifie a) ; addition non idempotente
dans (N,+,x) (une évaluation lit f entière)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from semirings import indices


def zmax_sans_carres(n):
    K = 2 ** n
    Z = [(-K, -K + 2 ** i) for i in range(n)]
    x = {a: sum(Z[i][a[i]] for i in range(n)) for a in indices(n)}
    H = max(x[a] + x[b] for a in x for b in x if a != b) if n >= 1 else None
    G = {a: max(H, x[a]) for a in x}
    return all(G[a] != H for a in x) and len(set(G.values())) == len(x)


def entiers(n, trials=200):
    random.seed(3)
    Z = [(1, 2 ** (2 ** i)) for i in range(n)]
    x = {a: 1 for a in indices(n)}
    for a in x:
        for i in range(n):
            x[a] *= Z[i][a[i]]
    H = sum(x[a] * x[b] for a in x for b in x if a != b)
    for _ in range(trials):
        f = {a: random.randint(0, 1) for a in x}
        val = H + sum(x[a] ** 2 for a in x if f[a])
        r = val - H
        rec = {a: (r // (x[a] ** 2)) % 4 for a in x}
        if any(rec[a] != f[a] for a in x):
            return False
    return True


if __name__ == '__main__':
    for n in (1, 2, 3, 4, 5):
        print(f"n={n}: Z_max sans carrés, G''_a distincts et != H : {zmax_sans_carres(n)} ; (N,+,x) : f lue en une évaluation : {entiers(n)}")
