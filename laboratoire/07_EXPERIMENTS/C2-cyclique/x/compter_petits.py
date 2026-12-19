"""Programme X (C2-cyclique) : énumère toutes les fonctions pliées, idempotentes et cycliques d'arité 3, 5, 7
et compte celles qui sont des symétries (contrôle par énumération élaguée de verifier_temoin.py)."""
import itertools, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from verifier_temoin import symetrie_enumeration

for n in (3, 5, 7):
    plein = (1 << n) - 1
    rep = lambda x: min(((x << k) | (x >> (n - k))) & plein for k in range(n))
    paires = [x for x in range(1, plein) if rep(x) == x and x < rep(plein ^ x)]
    sym = []
    for bits in itertools.product((0, 1), repeat=len(paires)):
        val = dict(zip(paires, bits))
        f = [0] * (1 << n); f[plein] = 1
        for y in range(1, plein):
            r, rc = rep(y), rep(plein ^ y)
            f[y] = val[r] if r < rc else 1 - val[rc]
        if symetrie_enumeration(f, n):
            sym.append(f)
    majs = [all(f[x] == int(2 * bin(x).count("1") > n) for x in range(1 << n)) for f in sym]
    print(f"arité {n} : {2 ** len(paires)} fonctions pliées, idempotentes et cycliques ; {len(sym)} symétries ; majorité parmi elles : {any(majs)}")
