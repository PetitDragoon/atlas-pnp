# independent check: build f on {0,1}^9 from model (necklace pair vars), verify folded, cyclic, f(0)=1, and polymorphism by brute force
import itertools,sys
n=9; full=(1<<n)-1
vm={int(a):int(b) for a,b in (l.split() for l in open('varmap_ni9.txt'))}
val={}
for l in open('model_ni9.txt'):
    x=int(l); val[abs(x)]=(x>0)
def rot(x): return ((x<<1)|(x>>(n-1)))&full
def can(x):
    m=x;y=x
    for _ in range(n): y=rot(y); m=min(m,y)
    return m
rep2v={vm[v]:v for v in vm}
f=[None]*(1<<n)
for x in range(1<<n):
    if x==0: f[x]=1; continue
    if x==full: f[x]=0; continue
    c=can(x)
    if c in rep2v: f[x]=1 if val[rep2v[c]] else 0
    else: f[x]=0 if val[rep2v[can(full^x)]] else 1
assert all(f[x]!=f[full^x] for x in range(1<<n))
assert all(f[x]==f[rot(x)] for x in range(1<<n))
A=['00111','01011','01100','01101','10001','10010']
cols=[[int(c) for c in s] for s in A]
bad=0
for w in itertools.product(range(6),repeat=n):
    ok=False
    for r in range(5):
        x=0
        for j in range(n):
            if cols[w[j]][r]: x|=1<<j
        if f[x]: ok=True;break
    if not ok: bad+=1;break
print("violations:",bad)
ones=[x for x in range(1<<n) if f[x]]
from collections import Counter
print(sorted(Counter(bin(x).count('1') for x in ones).items()))
seen=set()
for x in range(1<<n):
    c=can(x)
    if c in seen: continue
    seen.add(c)
    w=bin(x).count('1')
    if (w==4 and f[x]==0) or (w==5 and f[x]==1):
        print('poids',w,'f=',f[x],'collier',format(c,'09b')[::-1])
