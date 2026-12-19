# Releve d'un temoin "pigeons" l (sur les configurations exclusives par colonne, degre e) en un temoin dual L
# pour XY = s I_m en bidegre (e,e) :  L(x^A y^B) = [B = A^T] * l(A).
# Verifie L(mu * G) = 0 pour toutes les relations mu*Z_ij (i != j) et mu*(Z_tt - Z_11) de bidegre (e,e),
# et L(Z_11^e) != 0 (mod p).
# Mode "complet" : enumere TOUS les monomes mu de bidegre (e-1,e-1) aux bons poids (petits cas).
# Mode "voisinage" : n'enumere que les mu pour lesquels un terme de mu*G peut etre un produit diagonal
#   (les autres relations sont nulles terme a terme, puisque L s'annule hors des produits diagonaux).
# Temoin : fichier php (une ligne par configuration : 'i:a' par colonne, i de 1 a m, 0:0 si vide ; valeur),
#   ou 'formule' : l(A) = 1 si A a exactement un 1 par colonne (e = n), 0 sinon.
import sys, itertools
from math import factorial
from collections import defaultdict
wf=sys.argv[1]; n,m,p,e=map(int,sys.argv[2:6]); mode=sys.argv[6] if len(sys.argv)>6 else 'voisinage'
if p==0: p=10**40  # caracteristique 0 : arithmetique entiere exacte (valeurs bornees)
NA=m*n
ell={}
if wf=='formule':
    assert e==n
    for f in itertools.product(range(m),repeat=n):
        A=[0]*NA
        for k,i in enumerate(f): A[i*n+k]=1
        ell[tuple(A)]=1
else:
    for line in open(wf):
        if line.startswith('#'): continue
        conf,val=line.split(); A=[0]*NA
        for k,c in enumerate(conf.split(',')):
            i,a=map(int,c.split(':'))
            if i: A[(i-1)*n+k]=a
        ell[tuple(A)]=int(val)%p
def L(A,B):
    # B est n x m (y_kj a l'indice k*m+j) ; B = A^T ssi B[k*m+i] = A[i*n+k]
    for i in range(m):
        for k in range(n):
            if B[k*m+i]!=A[i*n+k]: return 0
    return ell.get(tuple(A),0)
def relation_value(A,B,i,j):
    # valeur de L(mu*G_ij), mu = x^A y^B
    tot=0
    for k in range(n):
        A2=list(A); A2[i*n+k]+=1; B2=list(B); B2[k*m+j]+=1; tot+=L(A2,B2)
        if i==j and i!=0:
            A3=list(A); A3[0*n+k]+=1; B3=list(B); B3[k*m+0]+=1; tot-=L(A3,B3)
    return tot%p
nrel=0; bad=0
if mode=='complet':
    def comps(t,k):
        if k==1: yield (t,); return
        for v in range(t+1):
            for r in comps(t-v,k-1): yield (v,)+r
    As=list(comps(e-1,NA)); Bs=list(comps(e-1,NA))
    def margA(A): return tuple(sum(A[i*n:(i+1)*n]) for i in range(m)), tuple(sum(A[i*n+k] for i in range(m)) for k in range(n))
    def margB(B): return tuple(sum(B[k*m+j] for k in range(n)) for j in range(m)), tuple(sum(B[k*m:(k+1)*m]) for k in range(n))
    GB=defaultdict(list)
    for B in Bs: GB[margB(B)].append(B)
    for A in As:
        rA,cA=margA(A)
        for i in range(m):
            for j in range(m):
                if i==j and i==0: continue
                if i!=j or True:
                    cB=list(rA); cB[i]+=1; cB[j]-=1
                    if min(cB)<0: continue
                    if i==j and i!=0: cB=list(rA)
                    for B in GB.get((tuple(cB),cA),[]):
                        if i==j and i==0: continue
                        nrel+=1
                        if relation_value(A,B,i,j): bad+=1
elif mode=='support':
    # exact : seuls les mu = x^{A'} y^{B'} avec A' + E_ik dans le support de l pour un (i,k) peuvent donner un terme non nul.
    N=set()
    for A2,v in ell.items():
        if not v: continue
        for idx in range(NA):
            if A2[idx]>=1:
                A=list(A2); A[idx]-=1; N.add(tuple(A))
    for A in N:
        AT=[0]*(n*m)
        for i in range(m):
            for k in range(n): AT[k*m+i]=A[i*n+k]
        for t in range(1,m):
            nrel+=1
            if relation_value(A,AT,t,t): bad+=1
        for i in range(m):
            for j in range(m):
                if i==j: continue
                for k in range(n):
                    if A[j*n+k]<1: continue
                    B=list(AT); B[k*m+i]+=1; B[k*m+j]-=1
                    nrel+=1
                    if relation_value(A,B,i,j): bad+=1
else:
    # voisinage : mu = x^{A'} y^{B'} avec B' = A'^T (relations diagonales) ou B' = A'^T + E_ki - E_kj (i != j)
    # A' parcourt tous les supports de degre e-1 qui sont des produits diagonaux possibles : on prend A' quelconque
    # de degre e-1 (seuls ceux-la peuvent donner des termes non nuls).
    def comps(t,k):
        if k==1: yield (t,); return
        for v in range(t+1):
            for r in comps(t-v,k-1): yield (v,)+r
    for A in comps(e-1,NA):
        AT=[0]*(n*m)
        for i in range(m):
            for k in range(n): AT[k*m+i]=A[i*n+k]
        for t in range(1,m):
            nrel+=1
            if relation_value(A,AT,t,t): bad+=1
        for i in range(m):
            for j in range(m):
                if i==j: continue
                for k in range(n):
                    if A[j*n+k]<1: continue
                    B=list(AT); B[k*m+i]+=1; B[k*m+j]-=1
                    nrel+=1
                    if relation_value(A,B,i,j): bad+=1
# valeur sur la cible Z_11^e
tv=0
def comps2(t,k):
    if k==1: yield (t,); return
    for v in range(t+1):
        for r in comps2(t-v,k-1): yield (v,)+r
for ks in comps2(e,n):
    coef=factorial(e)
    for a in ks: coef//=factorial(a)
    A=[0]*NA; B=[0]*(n*m)
    for k,a in enumerate(ks): A[k]=a; B[k*m]=a
    tv+=coef*L(A,B)
print(f"temoin releve n={n} m={m} p={p} e={e} mode={mode} : relations testees {nrel}, non nulles {bad}, L(Z11^e) = {tv%p} (mod {p})")
