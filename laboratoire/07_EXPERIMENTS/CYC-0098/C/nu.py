# nu_p(n) = plus petit nu tel que (tr A)^nu soit dans l'ideal engendre par les coefficients de A^2 (A n x n generique), sur F_p.
# On se restreint au poids nul pour le tore (conjugaison diagonale).
import sys, itertools
from collections import defaultdict
def run(n,p,nu):
    V=[(a,b) for a in range(n) for b in range(n)]
    def wt(mono):
        w=[0]*n
        for v in mono: a,b=V[v]; w[a]+=1; w[b]-=1
        return tuple(w)
    # colonnes : monomes de degre nu de poids nul
    cols={}
    for mono in itertools.combinations_with_replacement(range(n*n),nu):
        if not any(wt(mono)): cols[mono]=len(cols)
    rows=[]
    # generateurs (A^2)_{ab} de poids e_a - e_b ; multiplicateurs de degre nu-2 et poids e_b - e_a
    mults=defaultdict(list)
    for mono in (itertools.combinations_with_replacement(range(n*n),nu-2) if nu>=2 else []):
        mults[wt(mono)].append(mono)
    for a in range(n):
        for b in range(n):
            w=[0]*n; w[a]-=1; w[b]+=1
            for mu in mults.get(tuple(w),[]):
                r=defaultdict(int)
                for c in range(n):
                    m=tuple(sorted(mu+(a*n+c,c*n+b))); r[cols[m]]+=1
                rows.append({k:v%p for k,v in r.items() if v%p})
    tgt=defaultdict(int)
    for ks in itertools.product(range(n),repeat=nu):
        m=tuple(sorted(k*n+k for k in ks)); tgt[cols[m]]+=1
    tgt={k:v%p for k,v in tgt.items() if v%p}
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
    r,c=reduce(tgt)
    return c is None, len(cols)
for n in range(1,int(sys.argv[1])+1):
    for p in [2,3,5,7,11,13]:
        for nu in range(1,n+2):
            ok,nc=run(n,p,nu)
            if ok: break
        print(f"n={n} p={p} nu={nu}",flush=True)
