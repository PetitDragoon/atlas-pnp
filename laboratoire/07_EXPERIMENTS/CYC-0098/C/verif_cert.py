# Verification independante d'un certificat homogene :
#   Z_11^e = somme_l coef_l * mu_l * G_{i_l j_l}  (mod p),  G_ij = Z_ij (i != j), G_tt = Z_tt - Z_11,
# avec Z = XY, X de taille m x n (x_ik), Y de taille n x m (y_kj).
# Puis verification (optionnelle, petits cas) du certificat non homogene : sum g_ij f_ij = 1, f_ij = Z_ij - delta_ij,
#   g_ij = a_ij (i != j), g_tt = b_t (t >= 2), g_11 = -(1 + Z_11 + ... + Z_11^{e-1}) - sum_t b_t.
# Usage : python3 -I verif_cert.py fichier n m p e [nonhomogene]
import sys
from collections import defaultdict
fn=sys.argv[1]; n,m,p,e=map(int,sys.argv[2:6]); full=len(sys.argv)>6
NA=m*n
def mono_from(A,B): return tuple(A)+tuple(B)
def Zterms(i,j):
    # termes de Z_ij : liste de (indice x, indice y)
    return [(i*n+k, NA+k*m+j) for k in range(n)]
acc=defaultdict(int)
def addmono(base,extra,c):
    v=list(base)
    for idx in extra: v[idx]+=1
    acc[tuple(v)]=(acc[tuple(v)]+c)%p
cert=[]
for line in open(fn):
    if line.startswith('#'): continue
    A,B,i,j,c=line.strip().split(';')
    A=list(map(int,A.split(','))); B=list(map(int,B.split(','))); i=int(i); j=int(j); c=int(c)
    cert.append((A,B,i,j,c))
    base=A+B
    if i!=j:
        for (a,b) in Zterms(i,j): addmono(base,(a,b),c)
    else:
        for (a,b) in Zterms(i,i): addmono(base,(a,b),c)
        for (a,b) in Zterms(0,0): addmono(base,(a,b),-c)
# soustraire Z_11^e
import itertools
from math import factorial
def comps(t,k):
    if k==1: yield (t,); return
    for v in range(t+1):
        for r in comps(t-v,k-1): yield (v,)+r
for ks in comps(e,n):
    coef=factorial(e)
    for a in ks: coef//=factorial(a)
    v=[0]*(2*m*n)
    for k,a in enumerate(ks): v[0*n+k]+=a; v[NA+k*m+0]+=a
    acc[tuple(v)]=(acc[tuple(v)]-coef)%p
bad=[k for k,v in acc.items() if v%p]
print(f"certificat homogene n={n} m={m} p={p} e={e} : {len(cert)} termes ; identite verifiee : {not bad}")
if full and not bad:
    # polynomes non homogenes : dict monome->coef ; monome = tuple d'exposants (longueur 2mn)
    NV=2*m*n
    def padd(P,Q,c=1):
        for k,v in Q.items(): P[k]=(P.get(k,0)+c*v)%p
    def pmul(P,Q):
        R=defaultdict(int)
        for a,u in P.items():
            for b,v in Q.items():
                R[tuple(x+y for x,y in zip(a,b))]=(R[tuple(x+y for x,y in zip(a,b))]+u*v)%p
        return {k:v for k,v in R.items() if v}
    one=tuple([0]*NV)
    def Zpoly(i,j):
        P={}
        for (a,b) in Zterms(i,j):
            v=[0]*NV; v[a]+=1; v[b]+=1; P[tuple(v)]=1
        return P
    g=defaultdict(dict)
    for (A,B,i,j,c) in cert:
        padd(g[(i,j)],{tuple(A+B):c})
    Z11=Zpoly(0,0); geo={one:1}; powk={one:1}
    for _ in range(e-1): powk=pmul(powk,Z11); padd(geo,powk)
    g11={}; padd(g11,geo,-1)
    for t in range(1,m): padd(g11,g.get((t,t),{}),-1)
    g[(0,0)]=g11
    tot={}
    degmax=0
    for i in range(m):
        for j in range(m):
            gi=g.get((i,j),{})
            if not gi: continue
            f=Zpoly(i,j)
            if i==j: f[one]=(f.get(one,0)-1)%p
            prod=pmul(gi,f); padd(tot,prod)
            degmax=max(degmax,max(sum(k) for k in prod) if prod else 0)
    tot={k:v for k,v in tot.items() if v%p}
    print(f"certificat non homogene : somme g_ij f_ij = 1 : {tot=={one:1}} ; degre max de g_ij f_ij = {degmax}")
