# Vérification indépendante (arithmétique exacte maison) de l'identité du tableau 9 de Xie 2026.
from fractions import Fraction
from collections import defaultdict
# variable = (lettre, label r, indice k) ; monôme = tuple trié de (var, exposant)
def mul(P,Q):
    R=defaultdict(Fraction)
    for m1,c1 in P.items():
        for m2,c2 in Q.items():
            d=dict(m1)
            for v,e in m2: d[v]=d.get(v,0)+e
            R[tuple(sorted(d.items()))]+=c1*c2
    return {m:c for m,c in R.items() if c!=0}
def add(P,Q,s=1):
    R=defaultdict(Fraction,P)
    for m,c in Q.items(): R[m]+=s*c
    return {m:c for m,c in R.items() if c!=0}
def const(c): return {():Fraction(c)} if c else {}
def var(L,r,k): return {(((L,r,k),1),):Fraction(1)}
def parse(txt):
    if txt=="1": return []
    out=[];i=0
    while i<len(txt):
        L=txt[i];k=int(txt[i+1]);i+=2;m=1
        if i<len(txt) and txt[i]=='^': m=int(txt[i+1]);i+=2
        out.append((L,k,m))
    return out
def mono(s,r):
    P=const(1)
    for L,k,m in s:
        for _ in range(m): P=mul(P,var(L,r,k))
    return P
S={(al,i,j):0 for al in (0,1) for i in (0,1) for j in (0,1)}
for i in (0,1): S[(0,i,i)]=1
S[(1,0,1)]=1
def F(al,i,j):
    P={}
    for r in (1,2): P=add(P,mul(mul(var('a',r,al),var('b',r,i)),var('c',r,j)))
    return add(P,const(S[(al,i,j)]),-1)
rows=[(-1,"1","1",(1,0,1)),(4,"1","a1b1c1",(0,0,1)),(-2,"1","a1b0c1",(0,1,1)),
(2,"1","a0a1b0b1c1^2",(1,0,1)),(-2,"1","a0a1b0^2c1^2",(0,1,0)),(2,"1","a0a1b0^2c1^2",(1,0,0)),
(-2,"1","a0a1b0^2c1^2",(1,1,1)),(2,"1","a0a1b0^2c0c1",(0,1,1)),(-2,"1","a0a1b0^2c0c1",(1,0,1)),
(4,"1","a0^2b0^2c1^2",(1,1,0)),(-4,"1","a0^2b0^2c0c1",(1,1,1)),(2,"a1b1c1","a1b0c1",(0,0,1)),
(4,"a1b1c1","a0b0c1",(0,0,0)),(-4,"a1b1c0","a0b0c1",(0,0,1)),(2,"a1b0c1","a1b0c1",(0,0,0)),
(-2,"a1b0c1","a1b0c1",(0,1,1)),(-2,"a1b0c1","a1b0c0",(0,0,1)),(-2,"a1b0c1","a0b1c1",(0,0,0)),
(2,"a1b0c1","a0b1c0",(0,0,1))]
tot={}; maxdeg=0; entiers=True
for k,p,q,idx in rows:
    pp,qq=parse(p),parse(q)
    A=add(mul(mono(pp,1),mono(qq,2)),mul(mono(pp,2),mono(qq,1)))
    mult={m:c*Fraction(k,2) for m,c in A.items()}
    entiers &= all(c.denominator==1 for c in mult.values())
    t=mul(mult,F(*idx)); tot=add(tot,t)
    maxdeg=max(maxdeg,max(sum(e for _,e in m) for m in t))
print("somme =",tot,"; degré max des produits =",maxdeg,"; multiplicateurs à coefficients entiers :",entiers)
