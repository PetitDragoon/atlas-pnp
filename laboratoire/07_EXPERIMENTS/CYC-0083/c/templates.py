"""Contrôle, pour chaque arité impaire n d'un intervalle, des trois gabarits uniformes du rapport :
  E (lemme 2)  : si 2 est dans T (donc T = pairs), contradiction avec 3 clauses ;
  B (lemme 3)  : si f s'annule sur les intervalles de longueurs 4, 6, k+2, k+3 (n = 2k+7), contradiction avec 8 clauses ;
  H (lemme 4)  : si f s'annule sur 4, 6, k, k+1, k+2 et vaut 1 sur l'intervalle k+3, contradiction avec 6 clauses.
Domaines : E pour n >= 7, B pour n >= 13, H pour n >= 15 (à n = 13, k+3 = 6 et les hypothèses de H se contredisent).
Chaque clause est recalculée à partir de son mot cyclique explicite (lignes = mots binaires, colliers par rotation minimale),
puis l'insatisfiabilité de (clauses + hypothèses sur les intervalles) est vérifiée par énumération exhaustive des
variables restantes (au plus une dizaine)."""
import sys,itertools
A=['00111','01011','01100','01101','10001','10010']
SEQ={'S1':(1,3,2),'S2':(1,6,5,2,3),'S3':(1,6,5,3,2),'S4':(1,6,3,4,2)}
def neck(b):
    n=len(b); s=b+b; return min(s[i:i+n] for i in range(n))
def comp(b): return ''.join('1' if c=='0' else '0' for c in b)
def clause(n,seq,L):
    assert all(x>=1 for x in L) and sum(L)==n, (seq,L)
    word=[]
    for t,l in zip(SEQ[seq],L): word+=[t]*l
    lits=[]
    for r in range(5):
        b=''.join(A[t-1][r] for t in word)
        if '1' not in b: continue
        if '0' not in b: return None   # clause triviale
        lits.append(b)
    return lits
def interval(n,m): return '1'*m+'0'*(n-m)
def refute(n,clauses,hyp):
    # hyp: dict interval length -> value. Variables = colliers (paire collier/complément).
    canon={}
    def key(b):
        c=neck(b); cc=neck(comp(b))
        return (min(c,cc), c<cc)   # (représentant, signe: True si b est le représentant)
    fixed={}
    for m,v in hyp.items():
        r,s=key(interval(n,m)); val=v if s else (not v)
        if r in fixed and fixed[r]!=val: return 'hypotheses incoherentes'
        fixed[r]=val
    cls=[]
    for c in clauses:
        if c is None: return 'clause triviale'
        cls.append([key(b) for b in c])
    free=sorted(set(r for c in cls for r,_ in c if r not in fixed))
    for bits in itertools.product([False,True],repeat=len(free)):
        val=dict(fixed); val.update(zip(free,bits))
        if all(any(val[r]==s for r,s in c) for c in cls): return 'SATISFIABLE'
    return 'OK(%d variables libres)'%len(free)
def E(n):
    cl=[clause(n,'S4',(n-4,1,1,1,1)),clause(n,'S4',(1,3,1,1,n-6)),clause(n,'S3',(1,2,n-6,1,2))]
    hyp={m:(m%2==0) for m in range(1,n)}
    return refute(n,cl,hyp)
def B(n):
    k=(n-7)//2
    U=[('S2',(k-1,3,3,k-1,3)),('S2',(1,2,k+1,1,k+2)),('S2',(2,1,k+2,1,k+1)),('S2',(k,1,3,k,3)),
       ('S3',(1,1,k+2,3,k)),('S3',(1,k,3,k+1,2)),('S3',(2,k-1,3,k+2,1)),('S3',(3,1,k+1,3,k-1))]
    cl=[clause(n,s,L) for s,L in U]
    return refute(n,cl,{4:False,6:False,k+2:False,k+3:False})
def H(n):
    k=(n-7)//2
    U=[('S2',(k-1,3,3,k-1,3)),('S2',(2,1,k,2,k+2)),('S2',(k-1,1,k+3,1,3)),
       ('S3',(1,2,k+2,3,k-1)),('S3',(1,k-1,3,k+2,2)),('S4',(3,k,3,k,1))]
    cl=[clause(n,s,L) for s,L in U]
    return refute(n,cl,{4:False,6:False,k:False,k+1:False,k+2:False,k+3:True})
if __name__=='__main__':
    lo,hi=int(sys.argv[1]),int(sys.argv[2])
    bad=0
    for n in range(lo,hi+1,2):
        r=(E(n) if n>=7 else 'OK(hors domaine)', B(n) if n>=13 else 'OK(hors domaine)', H(n) if n>=15 else 'OK(hors domaine)')
        if not all(x.startswith('OK') for x in r): bad+=1; print(n,r)
    print('arites %d..%d controlees, anomalies: %d'%(lo,hi,bad))
