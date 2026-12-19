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
gname=[]
for a in range(n):
    for b in range(n):
        g=defaultdict(int)
        for c in range(n): g[tuple(sorted((a*n+c,c*n+b)))]+=1
        g[tuple(sorted((S,a*n+b)))]-=1
        w=[0]*n; w[a]+=1; w[b]-=1
        gens.append((2,tuple(w),{x:v%p for x,v in g.items() if v%p})); gname.append(f"W2 {a} {b}")
for k in K:
    g=dict(ek(k)); g[tuple([S]*k)]=(g.get(tuple([S]*k),0)-comb(m,k))%p
    gens.append((k,tuple([0]*n),{x:v for x,v in g.items() if v})); gname.append(f"E {k}")
def monos_by_wt(deg):
    D=defaultdict(list)
    for mono in itertools.combinations_with_replacement(range(NV),deg): D[wt(mono)].append(mono)
    return D
def test(e,outfile=None):
    cols={mono:i for i,mono in enumerate(monos_by_wt(e)[tuple([0]*n)])}
    cache={}
    piv={}; comb_={}; labels=[]
    def reduce(r,cm):
        while r:
            c=max(r)
            if c in piv:
                f=r[c]
                for cc,v in piv[c].items():
                    nv=(r.get(cc,0)-f*v)%p
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
                for cc,v in comb_[c].items():
                    nv=(cm.get(cc,0)-f*v)%p
                    if nv: cm[cc]=nv
                    else: cm.pop(cc,None)
            else: return r,c,cm
        return r,None,cm
    for gi,(dg,w,g) in enumerate(gens):
        if dg>e: continue
        if e-dg not in cache: cache[e-dg]=monos_by_wt(e-dg)
        need=tuple(-x for x in w)
        for mu in cache[e-dg].get(need,[]):
            r={}
            for mm,v in g.items():
                cc=cols[mono_mul(mu,mm)]; r[cc]=(r.get(cc,0)+v)%p
            r={cc:v for cc,v in r.items() if v}
            labels.append((gi,mu)); r,c,cm=reduce(r,{len(labels)-1:1})
            if c is None: continue
            inv=pow(r[c],p-2,p); piv[c]={cc:v*inv%p for cc,v in r.items()}; comb_[c]={cc:v*inv%p for cc,v in cm.items()}
    r,c,cm=reduce({cols[tuple([S]*e)]:1},{})
    if c is None and outfile:
        # s^e = sum_l cm[l] * mu_l * gen_l
        with open(outfile,'w') as f:
            f.write(f"# certificat Q n={n} m={m} p={p} e={e} : s^e = somme coef * mu * gen ; variables w_ab -> indice a*n+b, s -> {S} ; gen : 'W2 a b' = (W^2 - sW)_ab, 'E k' = e_k(W) - C(m,k) s^k\n")
            for l,v in cm.items():
                gi,mu=labels[l]
                dg,w,g=gens[gi]
                name=gname[gi]
                f.write(f"{name};{','.join(map(str,mu))};{(-v)%p}\n")
    return c is None, len(cols)
outf=None
import os
if os.environ.get('QCERT'): outf=os.environ['QCERT']
for e in range(1,emax+1):
    ok,nc=test(e,outf if e==emax else None)
    print(f"Q n={n} m={m} p={p} K={K} e={e} colonnes={nc} s^e dans l'ideal: {ok}",flush=True)
    if ok: break
