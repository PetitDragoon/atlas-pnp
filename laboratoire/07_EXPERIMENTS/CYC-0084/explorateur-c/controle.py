# Controles finis de l'argument de Plunnecke-Ruzsa (n = 2, 3 exact ; n = 4 pour j <= 4)
import itertools, math, pickle, ej
from math import comb
def Elist(n):
    if n==4: return [set(e) for e in pickle.load(open('E4.pkl','rb'))]
    return ej.levels(n,10)
def delta_T_circuit(n,T):
    # construit explicitement delta_T avec t(n-1)+(t-1) portes, renvoie (table, nb portes)
    N,full,B=ej.base(n); xs=B[2:]; gates=0; acc=None
    for x in T:
        lit=[xs[i] if (x>>i)&1 else full^xs[i] for i in range(n)]
        g=lit[0]
        for l in lit[1:]: g=g&l; gates+=1   # porte de B2 (litteraux absorbes)
        if acc is None: acc=g
        else: acc=acc^g; gates+=1
    return acc,gates
def logbound(n,s):
    # log2 de la borne de Shannon raffinee |E_s| <= n+2+sum_r r(16(n+r+2)^2)^r/r!
    tot=n+2
    for r in range(1,s+1): tot+= r*(16*(n+r+2)**2)**r/math.factorial(r)
    return math.log2(tot)
ok=True
for n in (2,3,4):
    E=Elist(n); N=1<<n; full=(1<<N)-1; J=len(E)-1
    sizes=[len(e) for e in E]; print('n=%d |E_j| ='%n,sizes)
    # (e) borne de Shannon
    for s in range(J+1):
        if math.log2(sizes[s])>logbound(n,s)+1e-9: ok=False; print('ECHEC Shannon',n,s)
    # (c) cout de delta_T
    for t in (1,2,3):
        for T in itertools.islice(itertools.combinations(range(N),t),50):
            f,g=delta_T_circuit(n,T)
            if f!=sum(1<<x for x in T) or g!=t*(n-1)+t-1: ok=False; print('ECHEC delta',n,T)
    # (a)(b) inegalite et Plunnecke
    for t in range(1,N+1):
        G=[sum(1<<x for x in T) for T in itertools.combinations(range(N),t)]
        for s in range(J+1):
            if s+t*n>J and len(E[J])<(1<<N): continue
            A=E[s]; Ebig=E[min(s+t*n,J)]
            AG={a^g for a in A for g in G}
            if not AG<=Ebig: ok=False; print('ECHEC inclusion',n,s,t)
            K=len(AG)/len(A)
            hG={0}
            for h in range(1,N//t+1):
                hG={x^g for x in hG for g in G}
                if len(hG)>K**h*len(A)*(1+1e-12): ok=False; print('ECHEC Plunnecke',n,s,t,h)
                rhs=(len(A)/comb(N,h*t))**(1/h)
                lhs=len(A)/len(Ebig)
                if lhs>rhs*(1+1e-12): ok=False; print('ECHEC borne',n,s,t,h,lhs,rhs)
            print('  s=%d t=%d K_exact=%.3f |E_s|/|E_{s+tn}|=%.4f meilleure borne=%.4f'%(s,t,K,len(A)/len(Ebig),
                  min((len(A)/comb(N,h*t))**(1/h) for h in range(1,N//t+1))))
print('TOUS LES CONTROLES PASSENT' if ok else 'ECHEC')
