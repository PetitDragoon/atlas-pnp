"""Contradicteur CYC-0089 : question 2.
(1) Minorant E_low de l'exposant pour TOUTE matrice admissible (c >= D*rho, rho minore par un
    seul terme b(k)b(k-R), h >= M/D >= n/D, T1 >= q log2(2n/q)), minimise sur une grille de (r,Q,R)
    admissibles ; compare a n*min(1/50, eps0(l)) annonce par le theoreme 14.
(2) Majorant explicite E_up d'un choix ADMISSIBLE (12 D^2 <= M, 2 Q r^2 <= n) avec la matrice
    V0 f(W0) (c <= 2 D exp(-R^2/(2Q)), theoreme 11 iii), h <= 2M/D <= 6n/D ; verifie la majoration O.
(3) Les parametres de la reference de l'enonce (r ~ sqrt(ln n)/(ln ln n)^2, Q ~ ln n/ln ln n)
    respectent-ils 12 D^2 <= M ?
Travail en logarithmes : n = 2^l avec l flottant."""
import math
from math import log, log2, sqrt, lgamma, exp

def eps0(l):
    lo, hi = 1e-300, 1.0
    for _ in range(400):
        mid = sqrt(lo*hi) if hi/lo > 4 else (lo+hi)/2
        if mid - 13.9*log(1/mid)**2/sqrt(l) > 0: hi = mid
        else: lo = mid
    return hi

def logb(Q, p, k):
    if k < 0 or k > Q: return -math.inf
    if Q <= 10**6:
        return lgamma(Q+1)-lgamma(k+1)-lgamma(Q-k+1) + k*log(p) + (Q-k)*log(1-p)
    # grand Q : lgamma perd toute precision ; forme entropique (Stirling) avec terme d'erreur
    # log b(k) >= -Q KL(k/Q || p) - 0.5 log(2 pi Q kappa (1-kappa)) - 1/(12k) - 1/(12(Q-k))  (minorant)
    if k == 0 or k == Q:
        return k*log(p) + (Q-k)*log(1-p)
    kap = k / Q
    dl = (k - Q*p) / Q
    KL = (p + dl)*math.log1p(dl/p) + (1 - p - dl)*math.log1p(-dl/(1-p))
    return -Q*KL - 0.5*log(2*math.pi*Q*kap*(1-kap)) - 1/(12*k) - 1/(12*(Q-k))

def log_rho_bas(r, Q, R):
    p = (r//2)/r
    k0 = math.floor((Q+1)*p)
    best = -math.inf
    c = k0 + (R+1)//2
    for k in range(max(R, c-60), min(Q, c+60)+1):
        best = max(best, logb(Q, p, k) + logb(Q, p, k-R))
    return best

def E_low_sur_n(l, r, Q, R):
    """minorant de E/n ; l = log2 n (n immense : 1/n negligeable, on retranche 2^-l)."""
    y = 3*R/Q - 2.0**(-min(l, 1000))
    if y >= 1: return log2(3)
    T1 = y*log2(2/y)
    lr = log_rho_bas(r, Q, R)
    # T2/n >= r * rho * log2(2D+1) >= r*rho*2Q log2 r
    z = lr + log(r) + log(2*Q*log2(r))
    T2 = exp(min(z, 700)) if z > -700 else 0.0
    return T1 + T2 + 2/r

def admissible_bas(l, r, Q):
    return 4*Q*log2(r) <= l - 2 and log2(2*Q) + 2*log2(r) <= l

def grille_geom(a, b, k):
    if b < a: return []
    s = set()
    for i in range(k):
        s.add(int(round(a * (b/a)**(i/(k-1))) if k > 1 else a))
    return sorted(x for x in s if a <= x <= b)

def min_E_low(l):
    best = (math.inf, None)
    for r in grille_geom(2, 2**min(40, int(l/8)+2), 40):
        Qmax = int((l-2)/(4*log2(r)))
        for Q in grille_geom(1, Qmax, 40):
            if not admissible_bas(l, r, Q): continue
            for R in grille_geom(1, Q, 50):
                e = E_low_sur_n(l, r, Q, R)
                if e < best[0]: best = (e, (r, Q, R))
    return best

def E_up_sur_n(l, r, Q, R):
    """majorant de E/n pour la construction V0 f(W0) (c <= 2D e^{-R^2/(2Q)}), h <= 6n/D,
    C_q <= (q+1) 2^q C(n,q) <= (q+1)(2e n/q)^q pour q <= 2n/3."""
    y = 3*R/Q
    if y > 2/3: return math.inf
    T1 = y*log2(2*math.e/y) + (log2(3*R/Q + 1) + min(l, 1000))/2.0**min(l,1000)  # log2(q+1)/n, sans debordement
    log2D = 2*Q*log2(r)
    z = log(12*r) - R*R/(2*Q) + log(log2D + 1)
    T2 = exp(min(z, 700))
    return T1 + T2 + 2/r

def min_E_up(l):
    best = (math.inf, None)
    for r in grille_geom(2, 2**min(40, int(l/8)+2), 40):
        Q = int((l - 6)/(4*log2(r)))   # 12 D^2 <= 12*2^(l-6) < n <= M
        if Q < 1: continue
        if not (log2(2*Q) + 2*log2(r) <= l): continue
        for R in grille_geom(1, Q, 60):
            e = E_up_sur_n(l, r, Q, R)
            if e < best[0]: best = (e, (r, Q, R))
    return best

if __name__ == "__main__":
    out = open(__file__.replace(".py", "_sortie.txt"), "w")
    def P(*a):
        print(*a); out.write(" ".join(str(x) for x in a) + "\n")
    P("(1)-(2) l = log2 n ; lam = log2 l ; unite u = lam^2/sqrt(l)")
    for lam in [12, 14, 16, 20, 24, 27, 30, 40, 50, 60]:
        l = 2.0**lam
        u = lam**2/sqrt(l)
        lo, plo = min_E_low(l)
        up, pup = min_E_up(l)
        e0 = eps0(l)
        annonce = min(1/50, e0)
        P(f"lam={lam}: min_grille E_low/n={lo:.4g} {plo}  borne annoncee min(1/50,eps0)={annonce:.4g}  "
          f"OK={lo >= annonce}  E_up/n={up:.4g} {pup}  E_low/u={lo/u:.3g} E_up/u={up/u:.3g} eps0/u={e0/u:.3g}")
    P("(3) parametres de la reference (logarithmes naturels puis base 2) : 4 Q log2 r compare a l - 2")
    for lam in [16, 20, 30, 40, 60, 100]:
        l = 2.0**lam
        for base in ["ln", "log2"]:
            L = l*log(2) if base == "ln" else l
            LL = log(L) if base == "ln" else log2(L)
            r = sqrt(L)/LL**2; Q = L/LL
            if r < 2: P(f"lam={lam} {base}: r={r:.3g} < 2"); continue
            P(f"lam={lam} {base}: r={r:.4g} Q={Q:.4g} 4Q log2 r={4*Q*log2(r):.4g}  l-2={l-2:.4g}  "
              f"rapport={4*Q*log2(r)/(l-2):.3f}  contrainte 12D^2<=M {'respectee' if 4*Q*log2(r) <= l-2 else 'VIOLEE'}")
    out.close()
