# Systeme "pigeons" sans axiomes booleens : variables d_ik (i in [m], k in [n]),
# S = F_p[d]/(d_ik d_jk, i != j) (exclusivite par colonne), formes r_i = sum_k d_ik.
# e_PHP = plus petit e avec r_1^e dans (r_i - r_1) dans S, en degre e.
# Borne inferieure : e_p(n) >= e_PHP (ansatz "diagonal" L(x^A y^B) = [B = A^T] l(A)).
import sys, itertools
from math import comb, factorial
from collections import defaultdict
def configs(n,m,e):
    # monomes exclusifs par colonne de degre e : pour chaque colonne (ligne, exposant) ou vide
    res=[]
    def rec(k,rem,cur):
        if k==n:
            if rem==0: res.append(tuple(cur))
            return
        cur.append(None); rec(k+1,rem,cur); cur.pop()
        for i in range(m):
            for a in range(1,rem+1):
                cur.append((i,a)); rec(k+1,rem-a,cur); cur.pop()
    rec(0,e,[])
    return res
def run(n,m,p,e):
    cols={c:i for i,c in enumerate(configs(n,m,e))}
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
    def times(mu,i,k):
        # mu * d_ik dans S (0 si conflit)
        col=mu[k]
        if col is None: new=list(mu); new[k]=(i,1); return tuple(new)
        if col[0]==i: new=list(mu); new[k]=(i,col[1]+1); return tuple(new)
        return None
    for mu in configs(n,m,e-1):
        for i in range(1,m):
            r=defaultdict(int)
            for k in range(n):
                t=times(mu,i,k)
                if t is not None: r[cols[t]]+=1
                t=times(mu,0,k)
                if t is not None: r[cols[t]]-=1
            r={c:v%p for c,v in r.items() if v%p}
            r,c=reduce(r)
            if c is None: continue
            inv=pow(r[c],p-2,p); piv[c]={cc:v*inv%p for cc,v in r.items()}
    tgt=defaultdict(int)
    def rec(k,rem,cur):
        if k==n:
            if rem==0:
                coef=factorial(e)
                for a in cur: coef//=factorial(a)
                conf=tuple(None if a==0 else (0,a) for a in cur)
                tgt[cols[conf]]+=coef
            return
        for a in range(rem+1):
            cur.append(a); rec(k+1,rem-a,cur); cur.pop()
    rec(0,e,[])
    r={c:v%p for c,v in tgt.items() if v%p}
    r,c=reduce(r)
    return c is None, len(cols)
if __name__=="__main__":
    nmax=int(sys.argv[1]); ps=[int(x) for x in sys.argv[2].split(',')]; emax=int(sys.argv[3])
    for n in range(1,nmax+1):
        for p in ps:
            for e in range(1,emax+1):
                ok,nc=run(n,n+1,p,e)
                if ok: break
            print(f"PHP n={n} p={p} e_PHP={e if ok else '>'+str(emax)} (colonnes {nc})",flush=True)
