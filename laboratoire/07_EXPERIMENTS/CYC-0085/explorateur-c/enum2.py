# Enumeration exacte de E_j par ensembles de fonctions de portes ; le dernier niveau n'est pas stocke.
import sys, itertools, pickle
def run(n, J):
    N=1<<n; MASK=(1<<N)-1
    var=[sum(1<<x for x in range(N) if (x>>i)&1) for i in range(n)]
    base=frozenset(var+[0,MASK])
    def gates(a,b):
        na=~a&MASK; nb=~b&MASK
        m=[na&nb, na&b, a&nb, a&b]
        out=set()
        for g in range(16):
            r=0
            for k in range(4):
                if (g>>k)&1: r|=m[k]
            out.add(r)
        return out
    best={f:0 for f in base}
    level=[frozenset()]
    for j in range(1,J+1):
        last=(j==J); new=set()
        for S in level:
            nodes=list(base|S)
            for a,b in itertools.combinations(nodes,2):
                for r in gates(a,b):
                    if r in base or r in S: continue
                    if r not in best: best[r]=j
                    if not last: new.add(S|{r})
        level=list(new)
        print("n",n,"j",j,"etats",len(level),"|E_j|",len(best),file=sys.stderr,flush=True)
    return best
if __name__=="__main__":
    n=int(sys.argv[1]); J=int(sys.argv[2])
    best=run(n,J)
    pickle.dump(best,open(f"best_n{n}_J{J}.pkl","wb"))
