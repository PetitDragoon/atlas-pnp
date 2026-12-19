# w(Gamma_{t',s}) + w(Gamma_{s,t}) sur les colorations propres de trois colonnes consecutives (t', s, t) + z.
import sys
from collections import Counter
from colonnes import bipartition, etats
from winding_fenetre import gamma, pas
for r in range(1, int(sys.argv[1]) + 1):
    cote, adj = bipartition(r)
    c = Counter()
    for s in etats(r):
        for t in adj[s]:
            for tp in adj[s]:
                a = sum(pas(x, y) for x, y in zip(gamma(tp, s, r), gamma(tp, s, r)[1:]))
                b = sum(pas(x, y) for x, y in zip(gamma(s, t, r), gamma(s, t, r)[1:]))
                c[(a + b) // 3] += 1
    print('r =', r, ': valeurs de w(G_{t\',s}) + w(G_{s,t}) :', dict(sorted(c.items())))
