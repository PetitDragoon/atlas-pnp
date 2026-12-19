# Valeurs du majorant theta_n <= min_h (2^U / C(N, h p))^(1/h), en log2, pour les parametres du cycle
import math
from math import comb, lgamma, log2, log
def params(n,c,beta):
    a=math.floor(2**(beta*n)/(c*n)) if beta*n<1000 else None
    m=a-n-1; p=n*(n-1)//2; d=2*p+3*comb(n,3); assert d==n*p
    return m,p,d
def U(n,s):
    # log2(n+2+sum_{r<=s} r(16(n+r+2)^2)^r/r!) : borne par le terme r=s (croissant) fois s
    if s==0: return log2(n+2)
    lt=log2(s)+s*log2(16*(n+s+2)**2)-lgamma(s+1)/log(2)
    return log2(n+2+0)+0 if False else lt+log2(s)+1e-9 + log2(1+ (n+2)/2**min(lt,1000))
def U_ferme(n,c,beta):
    m=2**(beta*n)/(c*n)
    return m*(beta*n+5.443)+5*n+7
def log2binom(N,H):
    return (lgamma(N+1)-lgamma(H+1)-lgamma(N-H+1))/log(2)
def majorant(n,c,beta):
    m,p,d=params(n,c,beta)
    if m<d: return None
    N=2**n; u=U(n,m-d)
    best=0.0  # log2(1/theta) >= max_h (log2 C(N,hp) - u)/h
    # h autour de u/p, et H ~ N/2
    cands=set()
    for H in (u, u*log(2), N/2):
        h=max(1,int(H//p))
        for dh in range(-3,4): cands.add(max(1,h+dh))
    for h in cands:
        if h*p<=N: best=max(best,(log2binom(N,h*p)-u)/h)
    simple=p*(1-log2(2*(u+p)))+p*n if 2*(u+p)<N else None   # log2(1/(2(U+p)/N)^p)
    return m,d,u,best,simple
if __name__=="__main__":
 for (c,beta) in [(1,0.25),(1,0.5),(1,0.9),(1,1.0),(2,1.0),(1000,0.25),(1,1.25)]:
    first=None
    for n in range(2,400):
        r=majorant(n,c,beta)
        if r: first=n; break
    print('c=%g beta=%g : premier n avec m>=d : %s'%(c,beta,first))
    for n in [first,first+1,first+5,first+20,first+60]:
        r=majorant(n,c,beta)
        if r:
            m,d,u,best,simple=r
            print('   n=%d m=%d d=%d log2|E_{m-d}|<=%.4g  log2(1/theta)>=%.4g  (forme (2(U+p)/N)^p : %s)  (1-beta)n^3/2=%.4g'%(n,m,d,u,best,('%.4g'%simple) if simple else 'inutile',(1-beta)*n**3/2))
