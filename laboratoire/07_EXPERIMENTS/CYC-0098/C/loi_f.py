# (1) Conjecture F : e_p(n) = 1 + max { sum c_j p^j : 0 <= c_j <= p-1, sum c_j (2 p^j - 1) <= n }.
# (2) Borne inferieure prouvee par blocs : e(n1+n2) >= N_p(e(n1), e(n2)),
#     N_p(a,b) = 1 + max { k : exists i <= a-1, k-i <= b-1, C(k,i) != 0 mod p }.
#     Bases : e(n) >= min(p, n+1) (theoreme) et les valeurs verifiees par calcul (temoins exacts).
# Usage : python3 -I loi_f.py p nmax
import sys
from math import comb
p=int(sys.argv[1]); nmax=int(sys.argv[2])
def F(n):
    best=0
    def rec(j,rest,acc):
        nonlocal best
        size=2*p**j-1
        if size>rest:
            best=max(best,acc); return
        for c in range(p):
            if c*size>rest: break
            rec(j+1,rest-c*size,acc+c*p**j)
    rec(0,n,0); return 1+best
def N(a,b):
    k=a+b-2
    while k>=0:
        if any(comb(k,i)%p for i in range(max(0,k-b+1),min(a-1,k)+1)): return k+1
        k-=1
    return 1
base={2:{2:2,3:3,4:4,5:4,6:4,7:5},3:{2:3,3:3,4:3,5:4,6:5},5:{2:3,3:4,4:5,5:5,6:5},7:{}}.get(p,{})
low={0:1,1:2}
for n in range(1,nmax+1):
    v=max(min(p,n+1), base.get(n,0))
    for n1 in range(1,n):
        v=max(v,N(low[n1],low[n-n1]))
    low[n]=v
up={}
for n in range(1,nmax+1):
    up[n]=n if n%p==0 else n+1
for n in range(nmax,0,-1):
    if n+1 in up: up[n]=min(up[n],up[n+1])
print(f"p={p}")
print(" n : F(n) | borne inf prouvee | borne sup prouvee (det, Cayley-Hamilton, monotonie)  [degre D = 2e]")
for n in range(1,nmax+1):
    print(f"{n:2d} : {F(n):2d} | {low[n]:2d} | {up[n]:2d}")
