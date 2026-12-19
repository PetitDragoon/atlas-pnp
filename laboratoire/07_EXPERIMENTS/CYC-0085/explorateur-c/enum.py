# Enumere E_j (fonctions distinctes de complexite <= j, base B2, constantes et fils gratuits)
# par recherche en profondeur sur les ensembles de fonctions calculees (dedoublonnes).
import sys, itertools
from collections import Counter
def run(n, J):
    N=1<<n; MASK=(1<<N)-1
    var=[sum(1<<x for x in range(N) if (x>>i)&1) for i in range(n)]
    base=frozenset(var+[0,MASK])
    def gates(a,b):
        out=set()
        for g in range(16):
            # g(a,b) bit pattern: bit (2*av+bv)
            r=0
            for av in (0,1):
                for bv in (0,1):
                    if (g>>(2*av+bv))&1:
                        r |= (a if av else (~a&MASK)) & (b if bv else (~b&MASK))
            out.add(r)
        return out
    best={f:0 for f in base}
    level={frozenset()}  # extra gate-functions sets
    for j in range(1,J+1):
        new=set()
        for S in level:
            nodes=list(base|S)
            for a,b in itertools.combinations_with_replacement(nodes,2):
                for r in gates(a,b):
                    if r in base or r in S: continue
                    T=S|{r}
                    if T in new: continue
                    new.add(T)
                    if r not in best: best[r]=j
        level=new
        print("n",n,"j",j,"etats",len(level),"|E_j|",len(best),file=sys.stderr)
    return best
if __name__=="__main__":
    import pickle
    n=int(sys.argv[1]); J=int(sys.argv[2])
    best=run(n,J)
    pickle.dump(best,open(f"best_n{n}_J{J}.pkl","wb"))
