import sys, itertools
sys.path.insert(0, "/local/Desktop/PNP/laboratoire/07_EXPERIMENTS/promesses")
import cas16 as C
for n in (3,4,5):
    cl = C.clauses_polymorphisme(n)
    plein=(1<<n)-1
    vars_=[p for p in range(2,plein,2)]
    idx={v:k for k,v in enumerate(vars_)}
    cnt=0; unate=0; maxtot=0; mininfmax=9; sym=0
    for bits in range(1<<len(vars_)):
        sol={v:(bits>>idx[v])&1 for v in vars_}
        if not all(any(sol[v]==b for v,b in c) for c in cl): continue
        cnt+=1
        f=[C.valeur(sol,p,n) for p in range(plein+1)]
        inf=[]; un=True
        for i in range(n):
            up=dn=False; k=0
            for p in range(plein+1):
                if not p>>i&1:
                    a,b=f[p],f[p|1<<i]
                    if a<b: up=True
                    if a>b: dn=True
                    if a!=b: k+=1
            if up and dn: un=False
            inf.append(k/2**(n-1))
        unate+=un; maxtot=max(maxtot,sum(inf)); mininfmax=min(mininfmax,max(inf))
        if all(f[p]==f[q] for p in range(plein+1) for q in range(plein+1) if bin(p).count('1')==bin(q).count('1')): sym+=1
    print(n,"polymorphismes",cnt,"unates",unate,"symetriques",sym,"influence totale max",round(maxtot,3),"min du max d'influence",round(mininfmax,3),flush=True)
