# Verification independante d'un certificat dans Q = F_p[W,s] : s^e = somme coef * mu * gen.
import sys, itertools
from math import comb
from collections import defaultdict
fn=sys.argv[1]; n,m,p,e=map(int,sys.argv[2:6]); S=n*n
def ek(k):
    P=defaultdict(int)
    for rows in itertools.combinations(range(n),k):
        for perm in itertools.permutations(range(k)):
            sgn=1
            for i in range(k):
                for j in range(i+1,k):
                    if perm[i]>perm[j]: sgn=-sgn
            P[tuple(sorted(rows[t]*n+rows[perm[t]] for t in range(k)))]+=sgn
    return P
acc=defaultdict(int); cnt=0
cache={}
for line in open(fn):
    if line.startswith('#'): continue
    name,mu,c=line.strip().split(';'); mu=tuple(map(int,mu.split(','))) if mu else (); c=int(c); cnt+=1
    parts=name.split()
    if parts[0]=='W2':
        a,b=int(parts[1]),int(parts[2]); g=defaultdict(int)
        for z in range(n): g[tuple(sorted((a*n+z,z*n+b)))]+=1
        g[tuple(sorted((S,a*n+b)))]-=1
    else:
        k=int(parts[1])
        if k not in cache:
            g=ek(k); g[tuple([S]*k)]-=comb(m,k); cache[k]=g
        g=cache[k]
    for mono,v in g.items():
        key=tuple(sorted(mu+mono)); acc[key]=(acc[key]+c*v)%p
acc[tuple([S]*e)]=(acc[tuple([S]*e)]-1)%p
bad=[k for k,v in acc.items() if v%p]
print(f"certificat Q n={n} m={m} p={p} e={e} : {cnt} termes ; identite s^e = somme verifiee : {not bad}")
