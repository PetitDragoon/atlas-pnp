# Test de l'image « seules les fonctions degenerees ecartent le profil de l'uniforme » :
# D = {F : il existe i avec deg(D_i F) <= 1}. Compare TV(nu_pi,U), nu(D), et TV de la loi conditionnee a non-D.
import pickle,sys,itertools
from fractions import Fraction
from collections import Counter
n=int(sys.argv[1]); best=pickle.load(open(sys.argv[2],"rb")); N=1<<n
def anf(f):
    a=[(f>>x)&1 for x in range(N)]
    for i in range(n):
        for x in range(N):
            if (x>>i)&1: a[x]^=a[x^(1<<i)]
    return a
coords=[s for s in range(N) if bin(s).count("1") in (2,3)]; L=len(coords)
def degDi(a,i):  # degre de D_i F = max |S|-1 sur S contenant i avec a_S=1
    return max([bin(s).count("1")-1 for s in range(N) if (s>>i)&1 and a[s]]+[-1])
def tv(cnt,tot):
    return sum(abs(Fraction(cnt.get(y,0),tot)-Fraction(1,2**L)) for y in itertools.product((0,1),repeat=L))/2
for j in range(1,max(best.values())+1):
    E=[f for f,c in best.items() if c<=j]; A=[anf(f) for f in E]
    P=[tuple(a[s] for s in coords) for a in A]
    D=[any(degDi(a,i)<=1 for i in range(n)) for a in A]
    nD=sum(D); c_all=Counter(P); c_nd=Counter(p for p,d in zip(P,D) if not d)
    t_all=tv(c_all,len(E)); t_nd=tv(c_nd,len(E)-nD) if len(E)>nD else None
    print(f"n={n} j={j} |E|={len(E)} nu(D)={nD/len(E):.4f} TV={float(t_all):.4f} TV(sachant non-D)={float(t_nd) if t_nd is not None else None}")
