"""CYC-0098 · expérimentateur · taille de la formulation homogène (bidegré (e, e), poids nul).
Compte les monômes x^A y^B de poids nul (somme des carrés des nombres de tables de contingence
de marges données) et les couples (mu, G). Usage : python3 -I compte.py n N e
"""
import sys
from functools import lru_cache
from itertools import combinations
def comps(t,k):
    if k==1: yield (t,); return
    for v in range(t+1):
        for r in comps(t-v,k-1): yield (v,)+r
@lru_cache(None)
def T(r,c):
    # nb de matrices entières >=0 de marges r (lignes), c (colonnes)
    if not r: return 1 if sum(c)==0 else 0
    r0=r[0]; tot=0
    def rec(i,reste,c2):
        nonlocal tot
        if i==len(c):
            if reste==0: tot+=T(r[1:],tuple(sorted(c2)))
            return
        for v in range(min(reste,c[i])+1):
            rec(i+1,reste-v,c2+[c[i]-v])
    rec(0,r0,[])
    return tot
def count(n,N,e):
    rows=0
    for r in comps(e,N):
        rs=tuple(sorted(x for x in r if x))
        for c in comps(e,n):
            cs=tuple(sorted(x for x in c if x))
            t=T(rs,cs); rows+=t*t
    return rows
def countcols(n,N,e):
    # mu bidegre (e-1,e-1) ; poids exterieur e_j - e_i : A lignes r, B colonnes r' avec r - r' = e_j - e_i
    z=0; off=0
    for r in comps(e-1,N):
        rs=tuple(sorted(x for x in r if x))
        for c in comps(e-1,n):
            cs=tuple(sorted(x for x in c if x))
            tA=T(rs,cs)
            if not tA: continue
            # poids nul
            z+=tA*tA
            # r' = r - e_j + e_i, j != i, r_j >= 1
            for j in range(N):
                if r[j]==0: continue
                for i in range(N):
                    if i==j: continue
                    r2=list(r); r2[j]-=1; r2[i]+=1
                    rs2=tuple(sorted(x for x in r2 if x))
                    off+=tA*T(rs2,cs)
    return z, off
n,N,e=map(int,sys.argv[1:4])
print('lignes (bidegre e,e poids nul):',count(n,N,e))
z,off=countcols(n,N,e)
print('colonnes: poids nul',z,'x',N-1,'+ hors diag',off,'=',z*(N-1)+off)
