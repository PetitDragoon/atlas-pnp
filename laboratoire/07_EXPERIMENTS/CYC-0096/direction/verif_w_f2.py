from itertools import product
from collections import defaultdict
# polynômes sur F2 : dict monôme(tuple trié de variables) -> 1
def mul(p,q):
    r=defaultdict(int)
    for a in p:
        for b in q: r[tuple(sorted(a+b))]^=1
    return {k for k,v in r.items() if v}
def add(*ps):
    r=set()
    for p in ps: r^=set(p)
    return r
X=lambda t,a,i:{((t,a,i),)}
one={()}
def mono(*vs):
    m=one
    for v in vs: m=mul(m,X(*v))
    return m
T={(1,1,2):1,(1,2,1):1,(2,1,1):1}
def f(J):
    p=add(mono(*[(t+1,J[t],1) for t in range(3)]),mono(*[(t+1,J[t],2) for t in range(3)]))
    return add(p,one) if T.get(J) else p
M=lambda *l: mono(*l)
g={(1,1,1):add(M((1,1,2),(2,2,2),(3,2,2)),M((1,2,2),(2,1,2),(3,2,2)),M((1,2,2),(2,2,2),(3,1,2))),
 (1,1,2):add(M((1,1,1),(2,2,1),(3,1,1)),M((1,2,1),(2,1,1),(3,1,1))),
 (1,2,1):add(one,M((1,1,2),(2,1,2),(3,2,2)),M((1,2,1),(2,1,1),(3,1,1))),
 (1,2,2):M((1,1,1),(2,1,1),(3,1,1)),(2,1,2):M((1,1,1),(2,1,1),(3,1,1)),(2,2,1):M((1,1,1),(2,1,1),(3,1,1)),
 (2,1,1):add(M((1,1,2),(2,1,2),(3,2,2)),M((1,1,2),(2,2,2),(3,1,2))),(2,2,2):set()}
s=add(*[mul(g[J],f(J)) for J in g])
print("somme =", s, "; degré max =", max(len(m) for J in g for m in mul(g[J],f(J))))
