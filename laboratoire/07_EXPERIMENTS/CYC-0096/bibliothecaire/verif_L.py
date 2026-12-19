# Contrôle du lemme A.1 de Xie 2026 (fonctionnelle à étiquettes distinctes), n = 3, R = 2, tenseur W.
from fractions import Fraction
from itertools import combinations_with_replacement, product
n,R,dim=3,2,2
V=[(r,t,a) for r in range(R) for t in range(n) for a in range(dim)]
def W(J): return 1 if sum(J)==1 else 0          # W = somme des e1 en une position
def L(mon):  # mon : tuple de variables (avec répétitions)
    occ={}
    for (r,t,a) in mon: occ.setdefault(r,[]).append((t,a))
    val=Fraction(1); k=0
    for r,lst in occ.items():
        modes=sorted(lst)
        if [t for t,_ in modes]!=list(range(n)): return Fraction(0)
        val*=W(tuple(a for _,a in modes)); k+=1
    ff=1
    for i in range(k): ff*=(R-i)
    return val/ff
bad=0; tot=0
for deg in range(0,n*R):            # deg h <= nR-1 = 5
    for h in combinations_with_replacement(V,deg):
        for J in product(range(dim),repeat=n):
            s=sum(L(h+tuple((r,t,J[t]) for t in range(n))) for r in range(R)) - W(J)*L(h)
            tot+=1; bad+= (s!=0)
print("L(1) =",L(()),"; paires (h,J) testées :",tot,"; violations :",bad)
