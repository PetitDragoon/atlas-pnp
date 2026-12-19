# Vérification indépendante de l'identité du tableau 9 de Xie 2026 (données recopiées du tableau).
import sympy as sp
a={(r,k):sp.Symbol(f"a{r}{k}") for r in (1,2) for k in (0,1)}
b={(r,k):sp.Symbol(f"b{r}{k}") for r in (1,2) for k in (0,1)}
c={(r,k):sp.Symbol(f"c{r}{k}") for r in (1,2) for k in (0,1)}
def mono(s,r):
    # s : chaîne comme "a1b0c1^2" codée en liste de (lettre, indice, exposant)
    e=sp.Integer(1)
    for (L,k,m) in s:
        e*= {'a':a,'b':b,'c':c}[L][(r,k)]**m
    return e
def P(txt):
    if txt=="1": return []
    out=[];i=0
    while i<len(txt):
        L=txt[i];k=int(txt[i+1]);i+=2;m=1
        if i<len(txt) and txt[i]=='^': m=int(txt[i+1]);i+=2
        out.append((L,k,m))
    return out
S={(al,i,j):0 for al in (0,1) for i in (0,1) for j in (0,1)}
for i in (0,1): S[(0,i,i)]=1
S[(1,0,1)]=1
def F(al,i,j):
    return sum(a[(r,al)]*b[(r,i)]*c[(r,j)] for r in (1,2))-S[(al,i,j)]
rows=[(-1,"1","1",(1,0,1)),(4,"1","a1b1c1",(0,0,1)),(-2,"1","a1b0c1",(0,1,1)),
(2,"1","a0a1b0b1c1^2",(1,0,1)),(-2,"1","a0a1b0^2c1^2",(0,1,0)),(2,"1","a0a1b0^2c1^2",(1,0,0)),
(-2,"1","a0a1b0^2c1^2",(1,1,1)),(2,"1","a0a1b0^2c0c1",(0,1,1)),(-2,"1","a0a1b0^2c0c1",(1,0,1)),
(4,"1","a0^2b0^2c1^2",(1,1,0)),(-4,"1","a0^2b0^2c0c1",(1,1,1)),(2,"a1b1c1","a1b0c1",(0,0,1)),
(4,"a1b1c1","a0b0c1",(0,0,0)),(-4,"a1b1c0","a0b0c1",(0,0,1)),(2,"a1b0c1","a1b0c1",(0,0,0)),
(-2,"a1b0c1","a1b0c1",(0,1,1)),(-2,"a1b0c1","a1b0c0",(0,0,1)),(-2,"a1b0c1","a0b1c1",(0,0,0)),
(2,"a1b0c1","a0b1c0",(0,0,1))]
tot=0; maxdeg=0
for k,p,q,idx in rows:
    pp,qq=P(p),P(q)
    A=sp.Rational(1,2)*(mono(pp,1)*mono(qq,2)+mono(pp,2)*mono(qq,1))
    mult=sp.expand(k*A)
    # coefficients entiers ?
    assert all(cf.is_integer for cf in sp.Poly(mult,*a.values(),*b.values(),*c.values()).coeffs()) if mult.free_symbols else mult.is_integer
    term=sp.expand(mult*F(*idx)); tot+=term
    maxdeg=max(maxdeg,sp.Poly(term,*a.values(),*b.values(),*c.values()).total_degree())
print("somme =",sp.expand(tot)," ; degré max produit =",maxdeg)
