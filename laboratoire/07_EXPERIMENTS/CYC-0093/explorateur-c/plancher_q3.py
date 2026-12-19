"""Evalue numeriquement la borne inferieure demontree de E*_libre (question 3)
pour une formule dont le graphe des variables a un trou spectral lambda (r >= 3)."""
import math
def log2C(n,k):
    k=max(0,min(k,n)); return (math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1))/math.log(2)
def borne(n, lam, pas=20000):
    mu=lam/18; s=mu/4; best=float('inf')
    for i in range(pas+1):
        th=i/pas/8
        f1=1.54*math.sqrt(mu)*n*(8*n)**(-4*th)
        f2=log2C(n, math.floor(3*n*s*th))
        best=min(best,max(f1,f2))
    best=min(best, log2C(n, math.floor(3*n*s/8)))
    return best
for e in (2**10, 2**20, 2**40, 2**80, 2**160):
    n=float(e); L=math.log2(n); L2=math.log2(L)
    # log2C pour grand n : utiliser lgamma sur flottants
    b=borne(n, 0.5)
    print(f"log2 n={L:.0f}: borne={b:.4g}  n(loglog)^2/log={n*L2*L2/L:.4g}  ratio={b/(n*L2*L2/L):.4f}  n(loglog)^2/sqrt(log)={n*L2*L2/math.sqrt(L):.4g}")
