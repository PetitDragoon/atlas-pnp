# Controles exacts : invariance par translation, identite de Fourier nu^(lam,mu)=nu^(lam,mu+lam_k),
# loi du profil (degres 2 et 3), TV, kappa, biais d'un coefficient.
import sys, pickle, itertools
from fractions import Fraction
from collections import Counter
n=int(sys.argv[1]); fn=sys.argv[2]
best=pickle.load(open(fn,"rb")); N=1<<n; MASK=(1<<N)-1
def anf(f):
    a=[(f>>x)&1 for x in range(N)]
    for i in range(n):
        for x in range(N):
            if (x>>i)&1: a[x]^=a[x^(1<<i)]
    return a
S2=[s for s in range(N) if bin(s).count("1")==2]
S3=[s for s in range(N) if bin(s).count("1")==3]
coords=S2+S3; idx={s:i for i,s in enumerate(coords)}
def prof(f):
    a=anf(f); return tuple(a[s] for s in coords)
def translate(f,b):
    return sum(((f>>(x^b))&1)<<x for x in range(N))
def permute(f,p):
    r=0
    for x in range(N):
        y=0
        for i in range(n):
            if (x>>i)&1: y|=1<<p[i]
        r|=((f>>x)&1)<<y
    return r
J=max(best.values())
for j in range(0,J+1):
    E=[f for f,c in best.items() if c<=j]; Es=set(E)
    tr=all(translate(f,b) in Es for f in E for b in range(N))
    pe=all(permute(f,p) in Es for f in E for p in itertools.permutations(range(n)))
    ng=all((f^MASK) in Es for f in E)
    P=[prof(f) for f in E]; cnt=Counter(P); L=len(coords)
    tv=Fraction(sum(abs(Fraction(cnt.get(y,0),len(E))-Fraction(1,2**L)) for y in itertools.product((0,1),repeat=L)),2)
    kap=Fraction(2**L*min(cnt.get(y,0) for y in itertools.product((0,1),repeat=L)),len(E))
    # identite de Fourier : pour k, lam pairs evitant k, mu triplets contenant k
    def hat(chi):
        return sum((-1)**(sum(p[i] for i in chi)%2) for p in P)
    ok=True; nchk=0
    for k in range(n):
        pk=[s for s in S2 if not (s>>k)&1]
        tk=[s for s in S3 if (s>>k)&1]
        for r in range(len(pk)+1):
            for lam in itertools.combinations(pk,r):
                lamk={s|(1<<k) for s in lam}
                for r2 in range(len(tk)+1):
                    for mu in itertools.combinations(tk,r2):
                        mu2=set(mu)^lamk
                        c1=[idx[s] for s in lam]+[idx[s] for s in mu]
                        c2=[idx[s] for s in lam]+[idx[s] for s in mu2]
                        nchk+=1
                        if hat(c1)!=hat(c2): ok=False
    # local view : loi des derivees en b uniforme = loi du profil
    lv=Counter(prof(translate(f,b)) for f in E for b in range(N))
    lvok=all(lv[y]==N*cnt[y] for y in lv) and len(lv)==len(cnt)
    u12=sum(p[idx[3]] for p in P); 
    biais=Fraction(len(E)-2*u12,len(E))
    pt0=Fraction(sum(1-p[idx[7]] for p in P),len(E))
    print(f"n={n} j={j} |E|={len(E)} transl={tr} perm={pe} neg={ng} TV={float(tv):.4f} kappa={kap} ({float(kap):.4f}) "
          f"Fourier_id={ok}({nchk}) vue_locale={lvok} biais(u12)={biais} P(t123=0)={pt0}")
