# Temoin dual invariant par S_m x S_n (permutations des indices exterieurs et interieurs).
import sys, itertools
from collections import defaultdict
exec(open('proto.py').read().split("def inspan")[0])
def canon(A,B,n,m):
    best=None
    for pi in itertools.permutations(range(m)):
        for sg in itertools.permutations(range(n)):
            A2=[0]*(m*n); B2=[0]*(n*m)
            for i in range(m):
                for k in range(n):
                    A2[pi[i]*n+sg[k]]=A[i*n+k]
                    B2[sg[k]*m+pi[i]]=B[k*m+i]
            key=(tuple(A2),tuple(B2))
            if best is None or key<best: best=key
    return best
def run(n,p,e):
    cols,rows,tgt=build(n,e,p)
    inv={v:k for k,v in cols.items()}
    orb={}; oid={}
    for c,(A,B) in inv.items():
        key=canon(A,B,n,n+1)
        if key not in oid: oid[key]=len(oid)
        orb[c]=oid[key]
    R=[]
    for r in rows:
        rr=defaultdict(int)
        for c,v in r.items(): rr[orb[c]]+=v
        rr={k:v%p for k,v in rr.items() if v%p}
        if rr: R.append(rr)
    T=defaultdict(int)
    for c,v in tgt.items(): T[orb[c]]+=v
    T={k:v%p for k,v in T.items() if v%p}
    # witness exists iff T not in span of R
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
    for row in R:
        r,c=reduce(row)
        if c is None: continue
        inv_=pow(r[c],p-2,p); piv[c]={cc:v*inv_%p for cc,v in r.items()}
    r,c=reduce(T)
    return len(oid), c is not None
n,p,e=map(int,sys.argv[1:4])
print(n,p,e,run(n,p,e))
