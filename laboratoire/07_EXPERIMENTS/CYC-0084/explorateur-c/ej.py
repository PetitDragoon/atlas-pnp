# Calcul exact de |E_j| aux petites longueurs (base B2, constantes et projections gratuites)
import sys, itertools, math
def base(n):
    N=1<<n; full=(1<<N)-1
    xs=[]
    for i in range(n):
        t=0
        for a in range(N):
            if (a>>i)&1: t|=1<<a
        xs.append(t)
    return N,full,[0,full]+xs
def ops(a,b,full):
    # les 16 fonctions binaires appliquees bit a bit
    na=full^a; nb=full^b
    return {0,full,a,b,na,nb,a&b,a&nb,na&b,na&nb,a|b,a|nb,na|b,na|nb,a^b,full^(a^b)}
def levels(n,jmax,limit=3_000_000):
    N,full,B=base(n)
    Bs=frozenset(B)
    E=[set(Bs)]
    states={frozenset()}
    seen=set(Bs)
    for j in range(1,jmax+1):
        new=set()
        for st in states:
            wires=list(Bs|st)
            cand=set()
            for a,b in itertools.combinations_with_replacement(wires,2):
                cand|=ops(a,b,full)
            for f in cand:
                if f in Bs or f in st: continue
                new.add(st|{f})
            if len(new)>limit: print('limite',file=sys.stderr); return E
        states=new
        cur=set(E[-1])
        for st in states: cur|=st
        E.append(cur)
        print(n,j,len(cur),len(states),flush=True)
        if len(cur)==1<<N: break
    return E
if __name__=='__main__':
    n=int(sys.argv[1]); j=int(sys.argv[2])
    E=levels(n,j)
    print([len(e) for e in E])
