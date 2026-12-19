import itertools, sys
from functools import lru_cache
from collections import Counter
def tables(m,n,d):
    # count tables by margins
    cells=m*n
    cnt=Counter()
    def rec(idx,rem,cur):
        if idx==cells-1:
            cur.append(rem); yield tuple(cur); cur.pop(); return
        for v in range(rem+1):
            cur.append(v); yield from rec(idx+1,rem-v,cur); cur.pop()
    for t in rec(0,d,[]):
        r=tuple(sum(t[i*n:(i+1)*n]) for i in range(m)); c=tuple(sum(t[i*n+k] for i in range(m)) for k in range(n))
        cnt[(r,c)]+=1
    return cnt
n=int(sys.argv[1]); m=n+1
tot=0
for d in range(0,int(sys.argv[2])+1):
    c=tables(m,n,d); s=sum(v*v for v in c.values()); tot+=s
    print(d,s,tot,flush=True)
