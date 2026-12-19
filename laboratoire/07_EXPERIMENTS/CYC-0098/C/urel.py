# Dans k[W,s] (W n x n), teste si P appartient a l'ideal (T - a s, W^2 - sW) en degre d, avec multiplicateurs
# optionnellement restreints aux fonctions centrales (invariantes).
import sys, itertools
from collections import defaultdict
src=open('wring.py').read().split("gens=[]")[0]
src=src.replace("n=int(sys.argv[1]); p=int(sys.argv[2]); emax=int(sys.argv[3]); m=int(sys.argv[4]) if len(sys.argv)>4 else n+1","n=int(sys.argv[1]); p=int(sys.argv[2]); a=int(sys.argv[3]); k=int(sys.argv[4]); c=int(sys.argv[5])")
exec(src)
# generators
gens=[]
for x in range(n):
    for y in range(n):
        g={}
        for z in range(n): g=padd(g,{tuple(sorted((x*n+z,z*n+y))):1})
        g=padd(g,{tuple(sorted((S,x*n+y))):1},-1)
        gens.append((2,g))
T={}
for x in range(n): T=padd(T,{(x*n+x,):1})
T=padd(T,{(S,):1},-a)
gens.append((1,T))
def monos(deg): return list(itertools.combinations_with_replacement(range(NV),deg))
d=k
cols={mm:i for i,mm in enumerate(monos(d))}
rows=[]
for (dg,g) in gens:
    for mu in monos(d-dg):
        r={}
        for mm,v in g.items():
            cc=cols[mono_mul(mu,mm)]; r[cc]=(r.get(cc,0)+v)%p
        r={cc:v for cc,v in r.items() if v}
        if r: rows.append(r)
P=padd(ek(k),{tuple([S]*k):1},-c)
piv={}
def reduce(r):
    r=dict(r)
    while r:
        cc=max(r)
        if cc in piv:
            f=r[cc]
            for c2,v in piv[cc].items():
                nv=(r.get(c2,0)-f*v)%p
                if nv: r[c2]=nv
                else: r.pop(c2,None)
        else: return r,cc
    return r,None
for row in rows:
    r,cc=reduce(row)
    if cc is None: continue
    inv=pow(r[cc],p-2,p); piv[cc]={c2:v*inv%p for c2,v in r.items()}
r,cc=reduce({cols[mm]:v for mm,v in P.items()})
print(f"n={n} p={p}: e_{k}(W) - {c} s^{k} dans (T - {a} s, W^2 - sW) : {cc is None}")
