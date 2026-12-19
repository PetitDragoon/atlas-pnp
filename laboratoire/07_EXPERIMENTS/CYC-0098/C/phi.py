# Cherche Phi (fonction centrale de degre n de B, polynome en p_1..p_n) avec D_j Phi = 0 pour tout j,
# ou D_j = sum_k k p_{k-2-j} d/dp_k + sum_{a+b=j+2} a b d^2/dp_a dp_b  (p_0 = n),
# puis evalue T^n Phi, T = sum_k k p_{k-1} d/dp_k.
import sys
from fractions import Fraction
from collections import defaultdict
def partitions(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for k in range(min(n,maxp),0,-1):
        for r in partitions(n-k,k): yield (k,)+r
def mono_mul(a,b): return tuple(sorted(a+b,reverse=True))
def deriv(lam,k):
    # d/dp_k of p_lam : returns (coef, lam') 
    c=lam.count(k)
    if c==0: return 0,None
    l=list(lam); l.remove(k); return c,tuple(l)
def apply_D(P,j,n):
    out=defaultdict(Fraction)
    for lam,c in P.items():
        for k in set(lam):
            cc,lr=deriv(lam,k)
            q=k-2-j
            if q<0: continue
            if q==0: out[lr]+=c*cc*k*n
            else: out[mono_mul(lr,(q,))]+=c*cc*k
        for a in set(lam):
            ca,la=deriv(lam,a)
            for b in set(la):
                if a+b!=j+2: continue
                cb,lb=deriv(la,b)
                out[lb]+=c*ca*cb*a*b
    return {k:v for k,v in out.items() if v}
def apply_T(P,n):
    out=defaultdict(Fraction)
    for lam,c in P.items():
        for k in set(lam):
            cc,lr=deriv(lam,k)
            if k-1==0: out[lr]+=c*cc*k*n
            else: out[mono_mul(lr,(k-1,))]+=c*cc*k
    return {k:v for k,v in out.items() if v}
def solve(n):
    basis=list(partitions(n))
    # equations : for each j, D_j Phi = 0 ; linear in c_lam
    eqs=defaultdict(dict)
    for i,lam in enumerate(basis):
        for j in range(0,n-1):
            for mu,v in apply_D({lam:Fraction(1)},j,n).items():
                eqs[(j,mu)][i]=v
    # nullspace by Gaussian elimination over Q
    rows=[dict(r) for r in eqs.values()]
    N=len(basis); piv={}
    for r in rows:
        r=dict(r)
        for c in sorted(piv):
            if c in r:
                f=r[c]
                for cc,v in piv[c].items(): r[cc]=r.get(cc,0)-f*v
                r={k:v for k,v in r.items() if v}
        if not r: continue
        c=min(r); f=r[c]; r={k:v/f for k,v in r.items()}
        for c2 in list(piv):
            if c in piv[c2]:
                g=piv[c2][c]
                for cc,v in r.items(): piv[c2][cc]=piv[c2].get(cc,0)-g*v
                piv[c2]={k:v for k,v in piv[c2].items() if v}
        piv[c]=r
    free=[i for i in range(N) if i not in piv]
    sols=[]
    for f in free:
        x={f:Fraction(1)}
        for c,r in piv.items(): x[c]=-r.get(f,0)
        sols.append({basis[i]:v for i,v in x.items() if v})
    return basis,sols
if __name__=="__main__":
    n=int(sys.argv[1])
    basis,sols=solve(n)
    print("n=",n,"dim solutions:",len(sols))
    for S in sols:
        P=dict(S)
        for _ in range(n): P=apply_T(P,n)
        print("  Phi =",{k:str(v) for k,v in S.items()}, " T^n Phi =",P)
