"""Contradicteur CYC-0089 : balayage des inegalites explicites (theoremes 4, 6, 11, 12, lemme 5,
proposition 13) et des constantes de la chaine du theoreme 14. Calculs exacts (entiers, Fraction)
quand c'est possible, sinon flottants en espace logarithmique avec marge declaree."""
import itertools, math
from fractions import Fraction
from math import comb, exp, log, sqrt, lgamma, pi

viol = []
def V(nom, ok, info):
    if not ok:
        viol.append((nom, info))

def pmf(Q, p):
    return [comb(Q, k) * p**k * (1-p)**(Q-k) for k in range(Q+1)]

def rho_float(Q, pH):
    b = pmf(Q, pH)
    cum = [0.0]*(Q+2)          # cum[m] = P[X' <= m-1]
    for k in range(Q+1): cum[k+1] = cum[k] + b[k]
    def rho(R):
        return sum(b[k] * cum[k-R+1] for k in range(R, Q+1))
    return rho

compte = {}
def c(nom): compte[nom] = compte.get(nom, 0) + 1

# ---------- Theoreme 4 (a), tout r ; 6 (a),(b),(c),(d) ; 12 (iii)
for r in list(range(2, 14)) + [16, 17, 100, 101, 1000, 1001]:
    pH = (r//2)/r; s = pH*(1-pH)
    for Q in range(1, 161):
        rh = rho_float(Q, pH)
        k0 = math.floor((Q+1)*pH)
        for R in range(1, Q+1):
            ro = rh(R)
            borne_a = 0.5 - (2*R-1)*sqrt(pi)/(8*sqrt(s*Q))
            V("4a", ro >= borne_a - 1e-12, (r, Q, R, ro, borne_a)); c("4a")
            if R <= sqrt(Q)/4: V("4a-0.265", ro > 0.265, (r,Q,R,ro)); c("4a-0.265")
            for m in sorted({1, 2, math.ceil(sqrt(Q)), max(1, Q//4)}):
                J = math.ceil(R/2) + m - 1
                al = J/((Q+1)*pH)
                if al < 1:
                    b6 = (m*m/(16*Q))*exp(-((2-al)/(1-al))*J*(J+1)/(2*s*(Q+1)))
                    V("6a", ro >= b6*(1-1e-9), (r,Q,R,m,ro,b6)); c("6a")
            a1 = (R+1)/(2*(Q+1)*pH)
            if a1 < 1:
                b6b = (1/(16*Q))*exp(-((2-a1)/(1-a1))*(R+2)**2/(8*s*(Q+1)))
                V("6b", ro >= b6b*(1-1e-9), (r,Q,R,ro,b6b)); c("6b")
            if Q >= 100 and R <= sqrt(Q):
                V("6c", ro >= exp(-16.3)/16, (r,Q,R,ro)); c("6c")
            if Q >= 64 and sqrt(Q) <= R <= Q/8:
                V("6d", ro >= exp(-67.5*R*R/Q)/16, (r,Q,R,ro)); c("6d")
                x = R*R/Q
                lnDc_haut = -log(ro)
                V("12iii", lnDc_haut <= 67.5*x + log(16), (r,Q,R)); c("12iii")

# ---------- Theoreme 4 (b), (c) pour r pair : exact en entiers
for Q in range(1, 401):
    tot = 4**Q
    queue = [0]*(2*Q+2)
    for k in range(2*Q, -1, -1): queue[k] = queue[k+1] + comb(2*Q, k)
    for R in range(1, Q+1):
        ro = Fraction(queue[Q+R], tot)
        b = exp(-R*R/(Q-R+1))/(2*sqrt(Q))
        V("4b", float(ro) >= b*(1-1e-12), (Q, R, float(ro), b)); c("4b")
        if Q >= 16 and R <= sqrt(Q):
            V("4c1", float(ro) >= exp(-64/9)/2, (Q,R)); c("4c1")
        if sqrt(Q) <= R <= Q/4:
            V("4c2", float(ro) >= 0.5*exp(-8*R*R/Q), (Q,R)); c("4c2")
    V("C(2Q,Q)", 4*Q*comb(2*Q, Q)**2 >= tot*tot, Q); c("C(2Q,Q)")

# ---------- Lemme 5 (i)-(iii) : p sur une grille, y compris p proche de 0 et de 1
for Q in range(1, 201):
    for p in [0.001, 0.01, 0.05, 1/7, 0.2, 1/4, 1/3, 0.4, 0.45, 0.495, 0.5, 0.55, 2/3, 0.9, 0.99, 0.999]:
        b = [exp(lgamma(Q+1)-lgamma(k+1)-lgamma(Q-k+1) + k*log(p) + (Q-k)*log(1-p)) for k in range(Q+1)]
        k0 = math.floor((Q+1)*p)
        V("5i-mode", b[k0] >= max(b)*(1-1e-12), (Q,p)); c("5i")
        V("5i-1/4sqrtQ", b[k0] >= 1/(4*sqrt(Q)), (Q,p,b[k0])); c("5i")
        for j in range(1, Q+2):
            ap = j/((Q+1)*(1-p))
            if ap < 1 and k0+j <= Q:
                bd = b[k0]*exp(-(j*(j+1)/2)*(1/((1-ap)*(Q+1)*(1-p)) + 1/((Q+1)*p)))
                V("5ii", b[k0+j] >= bd*(1-1e-9), (Q,p,j)); c("5ii")
            elif ap < 1:
                V("5ii-hors", False, (Q,p,j,"k0+j>Q alors que alpha+<1"))
            am = j/((Q+1)*p)
            if am < 1 and k0-j >= 0:
                bd = b[k0]*exp(-(j*(j+1)/2)*(1/((1-am)*(Q+1)*p) + 1/((Q+1)*(1-p))))
                V("5iii", b[k0-j] >= bd*(1-1e-9), (Q,p,j)); c("5iii")
            elif am < 1:
                V("5iii-hors", False, (Q,p,j))

# ---------- Theoreme 11 (iii) et 12 (i) : fenetre exacte et formes de Chernoff (exact Fraction pour la fenetre)
for r in range(2, 10):
    p = Fraction(r-1, 2*r)
    for Q in range(1, 91):
        Wp = [comb(Q, j) * p**j * (1-p)**(Q-j) for j in range(Q+1)]
        rh = rho_float(Q, (r//2)/r)
        pf = float(p)
        for R in range(1, Q+1):
            best = min(1 - sum(Wp[j] for j in range(a, a+R) if 0 <= j <= Q) for a in range(-R+1, Q+1))
            d = R/(2*Q)
            s2 = (pf+d)*(1-pf-d) if pf+d <= 0.5 else 0.25
            f1 = exp(-R*R/(8*Q*s2)) if pf+d <= 1 else 0.0
            f2 = exp(-R*R/(8*Q*pf*(1-pf))) if pf-d >= 0 else 0.0
            V("11iii-fine", float(best) <= f1+f2+1e-12, (r,Q,R,float(best),f1+f2)); c("11iii")
            V("11iii-2e", f1+f2 <= 2*exp(-R*R/(2*Q))+1e-15, (r,Q,R)); c("11iii")
            V("inf<=sup", rh(R) <= float(best)+1e-12, (r,Q,R)); c("inf<=sup")
            bp = sum(comb(Q, k)*(r-1)**k for k in range(R, Q+1))/ (r**Q)  # P[dist >= R]
            V("inf<=B'/2", rh(R) <= bp/2+1e-12, (r,Q,R)); c("inf<=B'/2")

# ---------- Proposition 13 : max |A||Delta| exhaustif, compare a D e^{-x}
def prop13(r, Q):
    Wd = list(itertools.product(range(r), repeat=Q)); N = len(Wd)
    dist = lambda x, y: sum(a != b for a, b in zip(x, y))
    res = {}
    for R in range(1, Q+1):
        best = 0
        for msk in range(1, 1 << N):
            A = [Wd[i] for i in range(N) if msk >> i & 1]
            nd = sum(1 for d in Wd if all(dist(a, d) >= R for a in A))
            best = max(best, len(A)*nd)
        res[R] = best
        V("13", best <= N*N*exp(-R*R/Q)+1e-9, (r,Q,R,best)); c("13")
    return res
P13 = {(r,Q): prop13(r, Q) for (r,Q) in [(2,2),(2,3),(2,4),(3,2)]}

# ---------- Theoreme 14 : constantes de la chaine
ln = math.log
C = {}
C["P1 s"] = 0.25 - 1/(4*101**2) >= 0.249975 - 1e-15
eps_n = 1/50 + 2**-16
C["P3 Q>149.88"] = 3/eps_n > 149.88
a1 = eps_n/3/0.495
C["P5 alpha1<0.013479"] = a1 < 0.013479
C["P5 1.007"] = ((2-0.013479)/(1-0.013479))/(8*0.249975) <= 1.007
C["P5 -0.18575"] = ln(math.log2(100)/8) >= -0.18575
C["P6 0.29562"] = 1.007*44*eps_n/3 <= 0.29562
C["P6 0.4814"] = 0.29562 + 0.18575 <= 0.4814
C["P6 1.1077"] = 1.007*1.1 <= 1.1077
C["P7 10.419"] = 8/(1.1077*ln(2)) >= 10.419
C["P7 9.6835"] = 3*sqrt(10.419) >= 9.6835
C["P8 n>=67.3 sqrt(l)"] = all(2**l >= 67.3*sqrt(l) for l in range(16, 200))
C["P8 0.0038"] = (1/67.3)/ln(50) <= 0.0038
C["P9 13.95"] = 9.6797/ln(2) >= 13.95
C["seuil h(24)>0.48"] = sqrt(13.9)*((ln(2)/2)*24 + ln(4) - 2*ln(24)) - 12 > 0.48
C["seuil 9.42"] = abs(2/((0.5/sqrt(13.9)) + 0 - ln(2)/2) + 0) > 0  # trivial placeholder
lam0 = 2/(ln(2)/2 - 0.5/sqrt(13.9))
C["h' > 0 pour lambda > 9.42"] = lam0 <= 9.42
C["lambda=27 -> < 1/50"] = 27**2/(4*2**13.5) < 1/50
C["lambda=26.9 encore > 1/50 ?"] = 26.9**2/(4*2**13.45) > 1/50
# h sur une grille fine plus large
hmin = min(sqrt(13.9)*((ln(2)/2)*L + ln(4) - 2*ln(L)) - L/2 for L in [24 + i*0.001 for i in range(200000)])
C["h>0 sur [24,224] pas 0.001"] = hmin > 0

def eps0(l):
    lo, hi = 1e-300, 1.0
    for _ in range(300):
        mid = sqrt(lo*hi) if hi/lo > 4 else (lo+hi)/2
        if mid - 13.9*ln(1/mid)**2/sqrt(l) > 0: hi = mid
        else: lo = mid
    return hi

for lam in [16, 20, 24, 26, 26.75, 27, 30, 40, 60, 100]:
    l = 2.0**lam
    e0 = eps0(l)
    C[f"eps0 >= lambda^2/(4 sqrt l) a lambda={lam}"] = (e0 >= lam**2/(4*sqrt(l))) if lam >= 24 else ("non annonce", e0, lam**2/(4*sqrt(l)))

with open(__file__.replace(".py", "_sortie.txt"), "w") as fh:
    def P(*a):
        print(*a); fh.write(" ".join(str(x) for x in a) + "\n")
    P("comptes de controles :", compte)
    P("violations :", len(viol))
    cat = {}
    for nom, _ in viol: cat[nom] = cat.get(nom, 0) + 1
    P("violations par categorie :", cat)
    for v in viol[:30]: P("  VIOLATION", v)
    P("Proposition 13, max |A||Delta| exhaustif :", P13)
    for k, v in C.items(): P("constante", k, v)
    for lam in [20, 24, 26, 26.75, 27, 30, 40]:
        l = 2.0**lam; P("eps0", lam, eps0(l), "lambda^2/(4 sqrt l)", lam**2/(4*sqrt(l)), "1.67 lambda^2/sqrt l", 1.6696*lam**2/sqrt(l))
