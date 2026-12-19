# Anneau Q(n,m,p) = F_p[W,s]/(W^2 - sW, e_k(W) - C(m,k) s^k, k in K), W generique n x n, deg W = deg s = 1.
# Plus petit e tel que s^e soit dans l'ideal ; calcul restreint au poids nul du tore (conjugaison diagonale).
# Usage : qring.py n m p emax [K separes par des virgules, defaut 1..n] [lemme: a,k,c]
import sys, itertools
from math import comb
from collections import defaultdict
n=int(sys.argv[1]); m=int(sys.argv[2]); p=int(sys.argv[3]); emax=int(sys.argv[4])
K=[int(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 and sys.argv[5] else list(range(1,n+1))
S=n*n; NV=S+1
def wt(mono):
    w=[0]*n
    for v in mono:
        if v<S: w[v//n]+=1; w[v%n]-=1
    return tuple(w)
def mono_mul(a,b): return tuple(sorted(a+b))
def ek(k):
    P=defaultdict(int)
    for rows in itertools.combinations(range(n),k):
        for perm in itertools.permutations(range(k)):
            sgn=1
            for i in range(k):
                for j in range(i+1,k):
                    if perm[i]>perm[j]: sgn=-sgn
            mono=tuple(sorted(rows[t]*n+rows[perm[t]] for t in range(k)))
            P[mono]+=sgn
    return {a:v%p for a,v in P.items() if v%p}
gens=[]  # (deg, weight, poly)
for a in range(n):
    for b in range(n):
        g=defaultdict(int)
        for c in range(n): g[tuple(sorted((a*n+c,c*n+b)))]+=1
        g[tuple(sorted((S,a*n+b)))]-=1
        w=[0]*n; w[a]+=1; w[b]-=1
        gens.append((2,tuple(w),{x:v%p for x,v in g.items() if v%p}))
for k in K:
    g=dict(ek(k)); g[tuple([S]*k)]=(g.get(tuple([S]*k),0)-comb(m,k))%p
    gens.append((k,tuple([0]*n),{x:v for x,v in g.items() if v}))
def monos_by_wt(deg):
    D=defaultdict(list)
    for mono in itertools.combinations_with_replacement(range(NV),deg): D[wt(mono)].append(mono)
    return D
def test(e):
    cols={mono:i for i,mono in enumerate(monos_by_wt(e)[tuple([0]*n)])}
    cache={}
    piv={}
    def reduce(r):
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
    for (dg,w,g) in gens:
        if dg>e: continue
        if e-dg not in cache: cache[e-dg]=monos_by_wt(e-dg)
        need=tuple(-x for x in w)
        for mu in cache[e-dg].get(need,[]):
            r={}
            for mm,v in g.items():
                cc=cols[mono_mul(mu,mm)]; r[cc]=(r.get(cc,0)+v)%p
            r={cc:v for cc,v in r.items() if v}
            r,c=reduce(r)
            if c is None: continue
            inv=pow(r[c],p-2,p); piv[c]={cc:v*inv%p for cc,v in r.items()}
    r,c=reduce({cols[tuple([S]*e)]:1})
    return c is None, len(cols)
for e in range(1,emax+1):
    ok,nc=test(e)
    print(f"Q n={n} m={m} p={p} K={K} e={e} colonnes={nc} s^e dans l'ideal: {ok}",flush=True)
    if ok: break
