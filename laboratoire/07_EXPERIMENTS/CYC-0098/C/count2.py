# nombre de monomes de poids nul en bidegre (e,e): somme sur les marges de T(r,c)^2
import sys
from functools import lru_cache
from collections import Counter
def comps(total, parts):
    if parts==1: yield (total,); return
    for v in range(total+1):
        for r in comps(total-v, parts-1): yield (v,)+r
def count_tables(r,c):
    # number of nonneg integer matrices with row sums r, col sums c
    @lru_cache(None)
    def f(i, cols):
        if i==len(r): return 1 if all(x==0 for x in cols) else 0
        tot=0
        for row in comps(r[i], len(cols)):
            if all(row[k]<=cols[k] for k in range(len(cols))):
                tot+=f(i+1, tuple(cols[k]-row[k] for k in range(len(cols))))
        return tot
    return f(0,tuple(c))
n=int(sys.argv[1]); m=n+1
for e in range(1,int(sys.argv[2])+1):
    s=0
    for r in comps(e,m):
        for c in comps(e,n):
            t=count_tables(r,c); s+=t*t
    print(n,e,s,flush=True)
