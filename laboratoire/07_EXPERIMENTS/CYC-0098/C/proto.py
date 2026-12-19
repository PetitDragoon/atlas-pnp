# Prototype : e_p(n) = plus petit e tel que Z_11^e soit dans J = (Z_ij (i!=j), Z_ii - Z_jj), en bidegre (e,e).
import sys, itertools
from collections import defaultdict
def comps(total, parts):
    if parts==1: yield (total,); return
    for v in range(total+1):
        for r in comps(total-v, parts-1): yield (v,)+r
def mats(rows, cols, d):
    # all rows x cols matrices with total d, as tuples
    return list(comps(d, rows*cols))
def build(n, e, p):
    m=n+1
    def margA(A): return tuple(sum(A[i*n:(i+1)*n]) for i in range(m)), tuple(sum(A[i*n+k] for i in range(m)) for k in range(n))
    def margB(B): return tuple(sum(B[k*m+j] for k in range(n)) for j in range(m)), tuple(sum(B[k*m:(k+1)*m]) for k in range(n))  # (colsum over j, rowsum over k)
    def group(d):
        GA=defaultdict(list); GB=defaultdict(list)
        for A in mats(m,n,d): GA[margA(A)].append(A)
        for B in mats(n,m,d): GB[margB(B)].append(B)
        return GA,GB
    GA,GB=group(e)
    cols={}
    for key,As in GA.items():
        Bs=GB.get(key,[])
        for A in As:
            for B in Bs: cols[(A,B)]=len(cols)
    GA1,GB1=group(e-1)
    rows=[]
    def Zij_times(A,B,i,j):
        out=[]
        for k in range(n):
            A2=list(A); A2[i*n+k]+=1; B2=list(B); B2[k*m+j]+=1
            out.append(cols[(tuple(A2),tuple(B2))])
        return out
    for (rA,cA),As in GA1.items():
        for (cB,rB),Bs in GB1.items():
            if cA!=rB: continue
            diff=[rA[t]-cB[t] for t in range(m)]
            # need rA + e_i = cB + e_j  => diff = e_j - e_i
            nz=[t for t in range(m) if diff[t]!=0]
            if not nz:
                for A in As:
                    for B in Bs:
                        base=Zij_times(A,B,0,0)
                        for i in range(1,m):
                            r=defaultdict(int)
                            for c in Zij_times(A,B,i,i): r[c]+=1
                            for c in base: r[c]-=1
                            rows.append({c:v%p for c,v in r.items() if v%p})
            elif len(nz)==2 and sorted(diff[t] for t in nz)==[-1,1]:
                j=[t for t in nz if diff[t]==1][0]; i=[t for t in nz if diff[t]==-1][0]
                for A in As:
                    for B in Bs:
                        r=defaultdict(int)
                        for c in Zij_times(A,B,i,j): r[c]+=1
                        rows.append({c:v%p for c,v in r.items() if v%p})
    # target Z_11^e
    tgt=defaultdict(int)
    for ks in itertools.product(range(n),repeat=e):
        A=[0]*(m*n); B=[0]*(n*m)
        for k in ks: A[0*n+k]+=1; B[k*m+0]+=1
        tgt[cols[(tuple(A),tuple(B))]]+=1
    tgt={c:v%p for c,v in tgt.items() if v%p}
    return cols,rows,tgt
def inspan(rows,tgt,p):
    piv={}  # pivot col -> row (dict), normalized
    def reduce(r):
        r=dict(r)
        while r:
            c=max(r)
            if c in piv:
                f=r[c]; pr=piv[c]
                for cc,v in pr.items():
                    nv=(r.get(cc,0)-f*v)%p
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
            else:
                return r,c
        return r,None
    for row in rows:
        r,c=reduce(row)
        if c is None: continue
        inv=pow(r[c],p-2,p) if p>0 else None
        piv[c]={cc:(v*inv)%p for cc,v in r.items()}
    r,c=reduce(tgt)
    return c is None, len(piv)
n=int(sys.argv[1]); p=int(sys.argv[2]); emax=int(sys.argv[3])
for e in range(1,emax+1):
    cols,rows,tgt=build(n,e,p)
    ok,rk=inspan(rows,tgt,p)
    print(f"n={n} p={p} e={e} D={2*e} cols={len(cols)} rows={len(rows)} rank={rk} Z11^e in J: {ok}",flush=True)
    if ok: break
