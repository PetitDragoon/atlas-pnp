# Enroulement du cycle impair Gamma_{st} (fenetre de deux colonnes + z) selon le cote de s.
import sys
from colonnes import bipartition, etats
from collections import Counter
def pas(a,b): return 1 if (b-a)%3==1 else -1
def gamma(s,t,r):
    # z, t_r, s_{r-1}, t_{r-2}, ..., niveau 0 ..., remontee
    down1=[]; cols=[t,s]
    for i in range(r,-1,-1):
        down1.append(cols[(r-i)%2][i])
    down2=[]
    cols2=[s,t]
    for i in range(r,-1,-1):
        down2.append(cols2[(r-i)%2][i])
    seq=[3]+down1+list(reversed(down2))+[3]
    return seq
for r in range(1,int(sys.argv[1])+1):
    cote,adj=bipartition(r)
    c=Counter()
    for s in etats(r):
        for t in adj[s]:
            seq=gamma(s,t,r)
            assert all(a!=b for a,b in zip(seq,seq[1:])), (s,t,seq)
            S=sum(pas(a,b) for a,b in zip(seq,seq[1:]))
            c[(cote[s],S)]+=1
    print(r,sorted(c.items()))
