# Certificat etiquete : affiche les multiplicateurs a_ij, b_t (polynomes de bidegre (e-1,e-1)).
import sys, itertools
from collections import defaultdict
def comps(total, parts):
    if parts==1: yield (total,); return
    for v in range(total+1):
        for r in comps(total-v, parts-1): yield (v,)+r
def run(n,m,p,e):
    def margA(A): return tuple(sum(A[i*n:(i+1)*n]) for i in range(m)), tuple(sum(A[i*n+k] for i in range(m)) for k in range(n))
    def margB(B): return tuple(sum(B[k*m+j] for k in range(n)) for j in range(m)), tuple(sum(B[k*m:(k+1)*m]) for k in range(n))
    def group(d):
        GA=defaultdict(list); GB=defaultdict(list)
        for A in comps(d,m*n): GA[margA(A)].append(A)
        for B in comps(d,n*m): GB[margB(B)].append(B)
        return GA,GB
    GA,GB=group(e); cols={}
    for key,As in GA.items():
        for A in As:
            for B in GB.get(key,[]): cols[(A,B)]=len(cols)
    GA1,GB1=group(e-1); rows=[]; labels=[]
    def Zt(A,B,i,j):
        out=[]
        for k in range(n):
            A2=list(A); A2[i*n+k]+=1; B2=list(B); B2[k*m+j]+=1; out.append(cols[(tuple(A2),tuple(B2))])
        return out
    for (rA,cA),As in GA1.items():
        for (cB,rB),Bs in GB1.items():
            if cA!=rB: continue
            diff=[rA[t]-cB[t] for t in range(m)]; nz=[t for t in range(m) if diff[t]]
            for A in As:
                for B in Bs:
                    if not nz:
                        base=Zt(A,B,0,0)
                        for t in range(1,m):
                            r=defaultdict(int)
                            for c in Zt(A,B,t,t): r[c]+=1
                            for c in base: r[c]-=1
                            rows.append({c:v%p for c,v in r.items() if v%p}); labels.append(('b',t,A,B))
                    elif len(nz)==2 and sorted(diff[t] for t in nz)==[-1,1]:
                        j=[t for t in nz if diff[t]==1][0]; i=[t for t in nz if diff[t]==-1][0]
                        r=defaultdict(int)
                        for c in Zt(A,B,i,j): r[c]+=1
                        rows.append({c:v%p for c,v in r.items() if v%p}); labels.append(('a',(i,j),A,B))
    tgt=defaultdict(int)
    for ks in itertools.product(range(n),repeat=e):
        A=[0]*(m*n); B=[0]*(n*m)
        for k in ks: A[k]+=1; B[k*m]+=1
        tgt[cols[(tuple(A),tuple(B))]]+=1
    tgt={c:v%p for c,v in tgt.items() if v%p}
    piv={}
    def reduce(r,cmb):
        r=dict(r); cmb=dict(cmb)
        while r:
            c=max(r)
            if c in piv:
                f=r[c]; pr,pc=piv[c]
                for cc,v in pr.items():
                    nv=(r.get(cc,0)-f*v)%p
                    if nv: r[cc]=nv
                    else: r.pop(cc,None)
                for cc,v in pc.items():
                    nv=(cmb.get(cc,0)-f*v)%p
                    if nv: cmb[cc]=nv
                    else: cmb.pop(cc,None)
            else: return r,c,cmb
        return r,None,cmb
    for idx,row in enumerate(rows):
        r,c,cmb=reduce(row,{idx:1})
        if c is None: continue
        inv=pow(r[c],p-2,p); piv[c]=({cc:v*inv%p for cc,v in r.items()},{cc:v*inv%p for cc,v in cmb.items()})
    r,c,cmb=reduce(tgt,{})
    if c is not None: return None
    # Z11^e = sum cmb[idx]*row[idx]
    return {labels[i]:v for i,v in cmb.items()}, rows, tgt, labels
def mono_str(A,B,n,m):
    s=[]
    for i in range(m):
        for k in range(n):
            if A[i*n+k]: s.append(f"x{i+1}{k+1}"+(f"^{A[i*n+k]}" if A[i*n+k]>1 else ""))
    for k in range(n):
        for j in range(m):
            if B[k*m+j]: s.append(f"y{k+1}{j+1}"+(f"^{B[k*m+j]}" if B[k*m+j]>1 else ""))
    return "*".join(s) if s else "1"
if __name__=="__main__":
    n,m,p,e=map(int,sys.argv[1:5])
    res=run(n,m,p,e)
    if res is None: print("pas de certificat"); sys.exit()
    cert=res[0]
    by=defaultdict(list)
    for (typ,ij,A,B),v in cert.items(): by[(typ,ij)].append((v,mono_str(A,B,n,m)))
    for key in sorted(by): print(key, len(by[key]), " + ".join(f"{v}*{s}" for v,s in by[key][:40]))
