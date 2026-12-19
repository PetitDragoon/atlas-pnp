"""CYC-0093, explorateur B : question 3.

  G1  lemme de coupe (L15) : graphe de Heawood (plan de Fano) et double revêtement de Petersen,
      sigma_2 exact, recherche exhaustive du plus grand nombre d'occurrences « accordées »
      comparé à la borne M (2/r + sigma_2/3)
  G2  sigma_2 de graphes bipartis 3-réguliers aléatoires (illustration numérique, flottants)
  G3  assemblage : plancher implicite de la preuve comparé aux formes closes (sans source,
      avec L10, avec L12 à constantes d'essai) et au majorant 4 n lambda^2/sqrt(l)
  G4  L22 : affectation gloutonne des horaires de clauses, multiplicité h ; constante 3,989
  G5  L23 : clauses sans variable commune, exposant exact
"""
import time
from commun import *

random.seed(8)
t0 = time.time()
ok_global = True


def verif(cond, msg):
    global ok_global
    if not cond:
        ok_global = False
        print("  ÉCHEC :", msg)
    return cond


# ---------------------------------------------------------------- G1
print("G1 · lemme de coupe sur deux graphes explicites")
fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
n = 7
B = [[1 if v in e else 0 for v in range(n)] for e in fano]
BtB = [[sum(B[e][i] * B[e][j] for e in range(n)) for j in range(n)] for i in range(n)]
verif(all(BtB[i][j] == (3 if i == j else 1) for i in range(n) for j in range(n)), "B^T B = 2I + J")
print("  Heawood : B^T B = 2 I + J exactement, donc valeurs singulières 3 et sqrt 2 (x6) : sigma_2 = sqrt 2")

petersen_aretes = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
adj = [[0] * 10 for _ in range(10)]
for a, b in petersen_aretes:
    adj[a][b] = adj[b][a] = 1
clauses_pet = [tuple(j for j in range(10) if adj[i][j]) for i in range(10)]
# Petersen fortement régulier (10,3,0,1) : A^2 + A - 2I = J, valeurs propres 3, 1 (x5), -2 (x4)
A2 = [[sum(adj[i][k] * adj[k][j] for k in range(10)) for j in range(10)] for i in range(10)]
verif(all(A2[i][j] + adj[i][j] - 2 * (i == j) == 1 for i in range(10) for j in range(10)), "Petersen A^2 + A - 2I = J")
print("  Petersen : A^2 + A - 2I = J, donc valeurs propres 3, 1, -2 et sigma_2 = 2 pour le double revêtement")


def max_accord(clauses, n, r):
    """max sur les partages des variables en r parties de taille <= 2n/r et sur les affectations
    des clauses du nombre d'occurrences (e, v) avec v dans la partie de e."""
    cap = (2 * n) // r
    meilleur = 0
    # énumération des fonctions variables -> parties, à symétrie près (étiquettes de parties canoniques)
    def rec(i, aff, tailles, nb_parts):
        nonlocal meilleur
        if i == n:
            acc = 0
            for e in clauses:
                cnt = {}
                for v in e:
                    cnt[aff[v]] = cnt.get(aff[v], 0) + 1
                acc += max(cnt.values())
            meilleur = max(meilleur, acc)
            return
        for g in range(min(nb_parts + 1, r)):
            if tailles[g] < cap:
                aff[i] = g
                tailles[g] += 1
                rec(i + 1, aff, tailles, max(nb_parts, g + 1))
                tailles[g] -= 1
    rec(0, [0] * n, [0] * r, 0)
    return meilleur


for nom, clauses, nv, s2 in [("Heawood", fano, 7, sqrt(2)), ("Petersen", clauses_pet, 10, 2.0)]:
    M = 3 * nv
    for r in range(2, 9):
        if 2 * nv // r < 1:
            break
        acc = max_accord(clauses, nv, r)
        borne = M * (2 / r + s2 / 3)
        verif(acc <= borne + 1e-9, f"{nom} r={r}")
        print(f"  {nom:8s} r={r} : accord max = {acc:2d}/{M} ; borne M(2/r + sigma_2/3) = {borne:.2f} ; "
              f"eta exact = {1 - acc / M:.3f}, eta garanti = {max(0, 1 - 2/r - s2/3):.3f}")

# ---------------------------------------------------------------- G2
print("G2 · sigma_2 de graphes bipartis 3-réguliers simples aléatoires (itération de puissance, flottants)")


def biparti_aleatoire(n):
    while True:
        demi = [v for v in range(n) for _ in range(3)]
        random.shuffle(demi)
        clauses = [tuple(demi[3 * i:3 * i + 3]) for i in range(n)]
        if all(len(set(c)) == 3 for c in clauses):
            return clauses


def sigma2(clauses, n, iters=300):
    x = [random.gauss(0, 1) for _ in range(n)]
    lam = 0
    for _ in range(iters):
        m = sum(x) / n
        x = [a - m for a in x]
        y = [sum(x[v] for v in c) for c in clauses]           # B x
        z = [0.0] * n
        for c, yc in zip(clauses, y):
            for v in c:
                z[v] += yc                                      # B^T B x
        nz = sqrt(sum(a * a for a in z))
        nx = sqrt(sum(a * a for a in x))
        lam = nz / nx
        x = [a / nz for a in z]
    return sqrt(lam)


for nn in (50, 200, 1000):
    vals = [sigma2(biparti_aleatoire(nn), nn) for _ in range(3)]
    print(f"  n={nn:5d} : sigma_2 ~ " + ", ".join(f"{v:.3f}" for v in vals) + f"   (2 sqrt 2 = {2*sqrt(2):.3f})")

# ---------------------------------------------------------------- G3
print("G3 · assemblage : plancher implicite et formes closes (eps = E/n)")
log2_3 = log(3, 2)


def g(y):
    return y * log(2 / y, 2)


def eps_implicite(Lln, inv_n, theta, borne_y):
    """Plus petit eps dans ]0, min(theta/2, log2 3)[ compatible avec eps >= g(y0(eps)),
    y0 = borne_y(eps) - 1/n. Bisection sur la condition eps >= g(y0) (y0 décroît en eps)."""
    def compatible(eps):
        y0 = borne_y(eps) - inv_n
        if y0 <= 0:
            return True
        if y0 >= 2 / e_const:
            return False
        return eps >= g(y0)
    lo, hi = 1e-300, min(theta / 2, log2_3)
    if not compatible(hi):
        return hi
    for _ in range(200):
        mid = sqrt(lo * hi)
        if compatible(mid):
            hi = mid
        else:
            lo = mid
    return hi


e_const = exp(1)
print("   l = log2 n    theta   eps_T (forme close)  eps implicite   avec L10 (C=4,p=1/4)  avec L12 (beta=1/4,k0=1/4)  majorant 4 lam^2/sqrt l")
for lam in (10, 16, 20, 30, 64, 128):
    l = 2.0 ** lam
    Lln = l * log(2) + log(2)  # ln(2n)
    inv_n = 0.0 if lam > 9 else 2.0 ** (-l)
    for theta in (1 - sqrt(2) / 3, 0.05):
        ct = 3 * log2_3 * theta / 8
        sB = theta / 4
        # sans source : R/Q >= s Lambda/(8 ln 2n), Lambda = ln(c_theta/eps^2)
        by = lambda eps: 3 * sB * max(0.0, log(ct / eps ** 2)) / (8 * Lln)
        e_imp = eps_implicite(Lln, inv_n, theta, by)
        eT = theta / (32 * log(2)) * log(Lln) ** 2 / Lln
        verif(e_imp >= eT * (1 - 1e-9) or lam < 12, f"forme close sans source lam={lam}")
        # avec L10 (constantes d'essai C, p) : si eps^2 < (3 log2 3/2) p theta, R/Q > s/(C sqrt ln N)
        C, p = 4.0, 0.25
        by10 = lambda eps: (3 * sB / (C * sqrt(Lln))) if eps ** 2 < 1.5 * log2_3 * p * theta else 0.0
        e10 = eps_implicite(Lln, inv_n, theta, by10)
        # avec L12 (constantes d'essai beta, kappa0)
        beta, k0 = 0.25, 0.25
        c12 = 1.5 * log2_3 * k0 * theta
        by12 = lambda eps: 3 * min(beta * sB / 2, beta * sB * sqrt(max(0.0, log(c12 / eps ** 2)) / Lln))
        e12 = eps_implicite(Lln, inv_n, theta, by12)
        haut = 4 * log(l, 2) ** 2 / sqrt(l)
        print(f"   2^{lam:<4d}      {theta:.3f}   {eT:.3e}          {e_imp:.3e}      {e10:.3e}             {e12:.3e}                {haut:.3e}")

# ---------------------------------------------------------------- G4
print("G4 · L22 : horaires des variables en tourniquet, horaires des clauses gloutons")
for (nn, r, Q) in [(3000, 2, 5), (6000, 3, 3), (4000, 4, 2)]:
    clauses = biparti_aleatoire(nn)
    H = list(product(range(r), repeat=Q))
    N = len(H)
    verif(nn >= N, "n >= N")
    a = [H[v % N] for v in range(nn)]
    for t in range(Q):
        for gg in range(r):
            verif(sum(1 for v in range(nn) if a[v][t] == gg) <= 2 * nn / r, "équilibre")
    W = max(sum(1 for c in clauses for v in c if a[v] == x) for x in H)
    charge = {}
    T = (3 * W) // N + 1
    for c in clauses:
        choix = None
        for dd in H:
            if all(charge.get((a[v], dd), 0) <= T - 1 for v in c):
                choix = dd
                break
        verif(choix is not None, "choix glouton possible")
        for v in c:
            charge[(a[v], choix)] = charge.get((a[v], choix), 0) + 1
    h = max(charge.values())
    D = N * N
    verif(h <= (3 * W) // N + 3, "h <= floor(3W/N) + 3")
    print(f"  n={nn} r={r} Q={Q} N={N} : W={W}, h={h} <= {(3*W)//N + 3}, M/D = {3*nn/D:.1f}, 18n/D + 3 = {18*nn/D + 3:.1f}")
# constante 3,989 (reprise du théorème 15 du cycle 89 avec h <= 18,02 n/D)
lam = 16
ell = 2.0 ** lam
A16 = sqrt(2 * (2 * log(2) + log(12) / lam) * (2 + 4 / lam) * ell / (ell - 2 * lam - 10))
B16 = (2 + 4 / lam) / (sqrt(ell) * (1 - (2 * lam + 10) / ell))
k1 = 3 * (A16 + B16)
cst = k1 / 2 + (1 + 1.5015 * 2 + 2) / 256
print(f"  A(16) = {A16:.4f}, B(16) = {B16:.4f}, kappa_1 = {k1:.4f} ; constante kappa_1/2 + 6,003/256 = {cst:.4f} (< 4)")
verif(cst < 4, "constante L22")

# ---------------------------------------------------------------- G5
print("G5 · L23 : clauses sans variable commune")
for nn in (30, 300, 3000, 30000):
    # clauses de 3, 2 ou 1 variables, disjointes
    tailles = []
    reste = nn
    while reste > 0:
        tt = min(reste, random.choice((1, 2, 3)))
        tailles.append(tt)
        reste -= tt
    r = nn // 3
    cap = 2 * nn / r
    charge = [0] * r
    for tt in sorted(tailles, reverse=True):
        gmin = min(range(r), key=lambda gg: charge[gg])
        charge[gmin] += tt
    verif(max(charge) <= cap, "équilibre L23")
    Q = 3 * nn + 1
    R = 1
    q = (3 * nn * R) // Q
    verif(q == 0, "q = 0")
    E = log(2 * Q * r, 2) + 0 + 0 + 2 * nn / r
    print(f"  n={nn:6d} : r={r}, Q={Q}, R=1, c=0, q=0, charge max {max(charge)} <= {cap:.2f} ; E = {E:.2f} = O(log n)")

print(f"\nTous les contrôles de q3 : {'OK' if ok_global else 'ÉCHEC'} ({time.time()-t0:.1f} s)")
