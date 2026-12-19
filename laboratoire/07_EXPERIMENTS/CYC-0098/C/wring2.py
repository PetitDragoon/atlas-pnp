# Anneau Q = k[W,s]/(W^2 - sW, e_k(W) - C(m,k) s^k), W generique n x n, deg W = deg s = 1.
# Teste si s^e est dans l'ideal (en degre e).
import sys, itertools
from math import comb
from collections import defaultdict
n=int(sys.argv[1]); p=int(sys.argv[2]); emax=int(sys.argv[3]); m=int(sys.argv[4]); K=[int(x) for x in sys.argv[5].split(',') if x]
NV=n*n+1  # variables w_ab index a*n+b, s index n*n
S=n*n
def mono_mul(a,b):
    return tuple(sorted(a+b))
def padd(P,Q,c=1):
    R=dict(P)
    for k,v in Q.items():
        R[k]=(R.get(k,0)+c*v)%p
        if R[k]==0: del R[k]
    return R
def pmul(P,Q):
    R=defaultdict(int)
    for a,u in P.items():
        for b,v in Q.items():
            R[mono_mul(a,b)]=(R[mono_mul(a,b)]+u*v)%p
    return {k:v for k,v in R.items() if v}
def var(i): return {(i,):1}
def ek(k):
    # sum of principal k-minors of W
    P={}
    for rows in itertools.combinations(range(n),k):
        for perm in itertools.permutations(rows):
            sgn=1
            pl=list(perm)
            # sign of permutation rows->perm
            idx=[rows.index(x) for x in pl]
            for i in range(k):
                for j in range(i+1,k):
                    if idx[i]>idx[j]: sgn=-sgn
            mono=tuple(sorted(rows[t]*n+pl[t] for t in range(k)))
            P[mono]=(P.get(mono,0)+sgn)%p
    return {k:v for k,v in P.items() if v}
gens=[]
for a in range(n):
    for b in range(n):
        g={}
        for c in range(n): g=padd(g,{tuple(sorted((a*n+c,c*n+b))):1})
        g=padd(g,{(S,a*n+b) if S<a*n+b else (a*n+b,S):1},-1)
        gens.append((2,g))
for k in K:
    g=padd(ek(k),{tuple([S]*k):1},-comb(m,k))
    gens.append((k,g))
def monos(deg):
    return list(itertools.combinations_with_replacement(range(NV),deg))
for e in range(1,emax+1):
    cols={mm:i for i,mm in enumerate(monos(e))}
    rows=[]
    for (dg,g) in gens:
        if dg>e: continue
        for mu in monos(e-dg):
            r={}
            for mm,v in g.items():
                c=cols[mono_mul(mu,mm)]; r[c]=(r.get(c,0)+v)%p
            r={c:v for c,v in r.items() if v}
            if r: rows.append(r)
    piv={}
    def reduce(r):
        r=dict(r)
        while r:
            c=max(r)
            if c in piv:
                f=r[c]
                for cc,v in piv[c].items():
                    nv=(r.get(cc,0)-f*v)%p
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
            else: return r,c
        return r,None
    for row in rows:
        r,c=reduce(row)
        if c is None: continue
        inv=pow(r[c],p-2,p); piv[c]={cc:v*inv%p for cc,v in r.items()}
    r,c=reduce({cols[tuple([S]*e)]:1})
    print(f"n={n} m={m} p={p} e={e} s^e in Q-ideal: {c is None}",flush=True)
    if c is None: break
