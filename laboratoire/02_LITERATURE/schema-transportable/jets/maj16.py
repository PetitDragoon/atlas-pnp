import itertools
from fractions import Fraction as F
A=["00111","01011","01100","01101","10001","10010"]
A=[[int(c) for c in w] for w in A]
# MAJ_n polymorphism test for odd n: exists multiset of n rows with every column sum < n/2 ?
def maj_fails(n):
    for comb in itertools.combinations_with_replacement(range(6),n):
        cols=[sum(A[i][j] for i in comb) for j in range(5)]
        if all(2*c<n for c in cols): return comb
    return None
for n in (1,3,5,7,9,11,13,15):
    print(n, maj_fails(n))
# min-max marginal on grid
best=None
D=60
for c in itertools.product(range(D+1),repeat=5):
    s=sum(c)
    if s>D: continue
    p=list(c)+[D-s]
    m=max(sum(p[i]*A[i][j] for i in range(6)) for j in range(5))
    if best is None or m<best[0]: best=(m,p)
print("minmax",F(best[0],D),best[1])
