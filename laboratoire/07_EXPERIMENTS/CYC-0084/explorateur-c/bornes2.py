import math
from math import comb, lgamma, log2, log
from bornes import params, U
def h2(x): return -x*log2(x)-(1-x)*log2(1-x)
def lb_binom(N,H):
    # minorant prouve de log2 C(N,H) : max(H log2(N/H), N h2(H/N) - log2(N+1))
    if H==0: return 0.0
    if H>=N: return 0.0
    return max(H*log2(N/H), N*h2(H/N)-log2(N+1))
def gain(n,c,beta):
    m,p,d=params(n,c,beta)
    if m<d: return None
    N=2**n; u=U(n,m-d); best=0.0
    hs=set()
    for H in (u,u*log(2),u*2,N/4,N/2):
        h=max(1,math.ceil(H/p))
        for dh in range(-2,3): hs.add(max(1,h+dh))
    for h in hs:
        if h*p<N: best=max(best,(lb_binom(N,h*p)-u)/h)
    return m,d,u,best
if __name__=='__main__':
    for (c,beta) in [(1,0.25),(1,0.5),(1,0.9),(1,1.0),(2,1.0),(1000,0.25)]:
        first=next(n for n in range(2,400) if gain(n,c,beta))
        bad=[n for n in range(first,400) if gain(n,c,beta) and gain(n,c,beta)[3]<=2]
        print('c=%g beta=%g premier n=%d ; n dans [premier,400) ou la borne donne theta>1/4 : %s'%(c,beta,first,bad[:5]+(['...',bad[-1]] if len(bad)>5 else [])))
        for n in [first,first+1,first+5,first+20,first+60,first+150]:
            r=gain(n,c,beta)
            m,d,u,b=r
            print('   n=%d m=%d d=%d log2|E_{m-d}|<=%.4g  log2(1/theta)>=%.5g   (1-beta)n^3/2=%.4g'%(n,m,d,u,b,(1-beta)*n**3/2))
    # beta>1 : theta=1 des que m-d >= 2^(n+1)-3
    for (c,beta) in [(1,1.25),(1,1.01),(100,1.1)]:
        n1=next(n for n in range(2,3000) if params(n,c,beta)[0]-params(n,c,beta)[2]>=2**(n+1)-3 and all(params(k,c,beta)[0]-params(k,c,beta)[2]>=2**(k+1)-3 for k in range(n,n+50)))
        print('c=%g beta=%g : theta_n=1 pour tout n>=%d (verifie jusqu a n+50)'%(c,beta,n1))
