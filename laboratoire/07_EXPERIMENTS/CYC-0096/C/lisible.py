#!/usr/bin/env python3
"""Affiche un certificat JSON en notation lisible : mode t -> lettre x,y,z,w ;
colonne 1 en minuscule, colonne 2 en majuscule ; indices 1-based."""
import json, sys
from collections import defaultdict
for fn in sys.argv[1:]:
    D = json.load(open(fn)); var = {int(k): tuple(v) for k, v in D['variables'].items()}
    L = 'xyzw'
    def nm(v):
        t, a, i = var[v]; s = L[t] if i == 0 else L[t].upper(); return s + str(a + 1)
    g = defaultdict(list)
    for it in D['certificat']:
        g[tuple(x + 1 for x in it['a'])].append((it['coef'], '*'.join(nm(v) for v in it['mu']) or '1'))
    print('#', fn, 'corps', D['corps'], 'degre', D['D'])
    for a in sorted(g):
        print('  g', a, '=', ' + '.join('(%s)%s' % (c, m) for c, m in g[a]))
