"""CYC-0089 -- contrôles indépendants de l'auditeur : question 2 (théorèmes 14 et 15).

P   Chaque constante décimale de la chaîne (P1)-(P9) et du seuil, recalculée en Decimal
    (60 chiffres) avec le sens d'arrondi qu'exige la preuve.
S   Seuil : h(lambda) > 0 sur [24, 4000] (pas 1/100) et racine de h' ; epsilon_0 par dichotomie
    pour lambda = 16..80, comparé à lambda^2/(4 sqrt l) et à 1/50.
T   Théorème 15 : paramètres recalculés exactement (log2 r entier, Q entier, R entier) pour
    lambda entier de 16 à 600 et lambda réel de 16 à 40 au pas 1/20 ; contraintes du modèle
    vérifiées en arithmétique exacte sur les exposants ; majorant terme à terme de E/n comparé
    à 4 lambda^2/sqrt(l) ; A, B et kappa_1 ; décroissance de A et B sur la grille.
G   Cohérence : minimum, sur une grille de choix admissibles, d'un minorant ponctuel de E/n,
    comparé au plancher min(1/50, epsilon_0). Ce n'est pas une preuve.
"""
from decimal import Decimal as Dm, getcontext
from math import lgamma, log, log2, exp, ceil, floor, sqrt, comb
import sys

getcontext().prec = 200
LN2 = Dm(2).ln()


def L2(x):
    return Dm(x).ln() / LN2


def ok(c, msg):
    if not c:
        print("ÉCHEC :", msg)
        sys.exit(1)


print("P. Constantes de la chaîne du plancher")
eps_max = Dm(1) / 50
n_inv_max = Dm(2) ** -16
# (P1) r > 100 (strict, entier => r >= 101 ; la preuve emploie r > 100)
pH_min = Dm(1) / 2 - Dm(1) / (2 * 100)
s_min = Dm(1) / 4 - Dm(1) / (4 * 100 ** 2)
ok(pH_min >= Dm("0.495") and s_min >= Dm("0.249975"), "P1")
print(f"  (P1) p_H >= {pH_min}, s >= {s_min}")
# (P3)
RQ = (eps_max + n_inv_max) / 3
Qmin = 3 / (eps_max + n_inv_max)
ok(Qmin >= Dm("149.88"), "P3")
print(f"  (P3) R/Q < {RQ:.10f}, Q > {Qmin:.5f}")
# (P5)
a1 = RQ / Dm("0.495")
ok(a1 < Dm("0.013479"), "P5 alpha")
coef = ((2 - Dm("0.013479")) / (1 - Dm("0.013479"))) / (8 * Dm("0.249975"))
ok(coef <= Dm("1.007"), "P5 coef")
cst = (L2(100) / 8).ln()
ok(cst >= Dm("-0.18575"), "P5 ln")
print(f"  (P5) alpha_1 < {a1:.7f} ; coefficient {coef:.7f} <= 1,007 ; ln(log2 100/8) = {cst:.7f}")
# (P6)
t44 = Dm("1.007") * 44 * RQ
ok(t44 <= Dm("0.29562"), "P6 44")
ok(Dm("1.007") * Dm("1.1") <= Dm("1.1077"), "P6 1.1077")
ok(t44 + Dm("0.18575") <= Dm("0.4814"), "P6 0.4814")
print(f"  (P6) 1,007*44/Q <= {t44:.7f} ; somme {t44 + Dm('0.18575'):.6f} <= 0,4814")
# (P7)
k7 = 8 / (Dm("1.1077") * LN2)
ok(k7 >= Dm("10.419"), "P7 10.419")
ok(3 * Dm("10.419").sqrt() >= Dm("9.6835"), "P7 9.6835")
ok(LN2 - Dm("0.4814") > 0, "P7 ln2 > 0.4814")
print(f"  (P7) 8/(1,1077 ln 2) = {k7:.6f} ; 3 sqrt(10,419) = {3 * Dm('10.419').sqrt():.6f}")
# (P8) pour l >= 16 : 2^l >= 67,3 sqrt l (la fonction 2^l / sqrt l croît pour l >= 1)
ok(Dm(2) ** 16 >= Dm("67.3") * 4, "P8 2^l")
ok(Dm(1) / (Dm("67.3") * Dm(50).ln()) <= Dm("0.0038"), "P8 0.0038")
print(f"  (P8) 1/(67,3 ln 50) = {Dm(1) / (Dm('67.3') * Dm(50).ln()):.6f} <= 0,0038")
# (P9)
k9 = (Dm("9.6835") - Dm("0.0038")) / LN2
ok(k9 >= Dm("13.95"), "P9")
print(f"  (P9) 9,6797/ln 2 = {k9:.5f} >= 13,95")

print("S. Seuil explicite et epsilon_0")
c139 = Dm("13.9").sqrt()


def h(lam):
    lam = Dm(lam)
    return c139 * ((LN2 / 2) * lam + Dm(4).ln() - 2 * lam.ln()) - lam / 2


ok(h(24) > Dm("0.48"), "h(24)")
racine = 2 / (LN2 / 2 - Dm("0.5") / c139)
print(f"  h(24) = {h(24):.5f} ; h' > 0 pour lambda > {racine:.4f}")
ok(racine < Dm("9.42"), "racine h'")
mini = min(h(Dm(24) + Dm(i) / 100) for i in range(0, 397601, 50))
ok(mini > 0, "h > 0")
print(f"  min h sur [24, 4000] (pas 1/2) = {mini:.5f}")


def eps0(lam):
    l = Dm(2) ** Dm(lam)
    sl = l.sqrt()
    lo, hi = Dm(10) ** -120, Dm(1) - Dm(10) ** -30
    for _ in range(400):
        mid = (lo + hi) / 2
        if mid - Dm("13.9") * (-mid.ln()) ** 2 / sl > 0:
            hi = mid
        else:
            lo = mid
    return hi, l


for lam in [16, 20, 24, 26, 27, 30, 40, 60, 80, 200]:
    e0, l = eps0(lam)
    e1 = Dm(lam) ** 2 / (4 * l.sqrt())
    a = e0 / (Dm(lam) ** 2 / l.sqrt())
    if lam >= 24:
        ok(e0 >= e1, f"eps0 >= eps1 {lam}")
    if lam >= 27:
        ok(e1 <= Dm(1) / 50, f"eps1 <= 1/50 {lam}")
    print(f"  lambda={lam}: eps0 = {float(e0):.4e}, lambda^2/(4 sqrt l) = {float(e1):.4e}, eps0/(lambda^2/sqrt l) = {float(a):.4f}")
lam = Dm("26.75")
print(f"  lambda^2/(4 sqrt l) a lambda = 26,75 : {float(lam ** 2 / (4 * (Dm(2) ** lam).sqrt())):.5f} ; limite 13,9 (ln 2)^2/4 = {float(Dm('13.9') * LN2 ** 2 / 4):.5f}")

print("T. Théorème 15")


def A(lam):
    lam = Dm(lam)
    l = Dm(2) ** lam
    return (2 * (2 * LN2 + Dm(12).ln() / lam) * (2 + 4 / lam) * l / (l - 2 * lam - 10)).sqrt()


def B(lam):
    lam = Dm(lam)
    l = Dm(2) ** lam
    return (2 + 4 / lam) / (l.sqrt() * (1 - (2 * lam + 10) / l))


A16, B16 = A(16), B(16)
k1 = 3 * (A16 + B16)
print(f"  A(16) = {A16:.6f}, B(16) = {B16:.6f}, kappa1 = {k1:.6f}, 2e = {2 * Dm(1).exp():.5f}")
ok(A16 < Dm("2.6348") and B16 < Dm("0.0088") and k1 < Dm("7.931") and k1 >= 2 * Dm(1).exp(), "A, B, kappa1")
ok(k1 / 2 + Dm(4) / 256 < Dm("3.981"), "3.981")
ok(k1 * 16 / 256 < Dm("0.5"), "y1 < 1/2")
prevA, prevB = A16, B16
for i in range(1, 2000):
    lam = Dm(16) + Dm(i) / 50
    a, b = A(lam), B(lam)
    ok(a <= prevA and b <= prevB, f"décroissance {lam}")
    prevA, prevB = a, b
print("  A et B décroissants sur [16, 56] au pas 1/50 ; asymptote A -> sqrt(8 ln 2) =", f"{(8 * LN2).sqrt():.5f}",
      "; constante asymptotique 3 sqrt(8 ln 2)/2 =", f"{3 * (8 * LN2).sqrt() / 2:.5f}")


def choix15(lam):
    """paramètres du théorème 15 ; lam Decimal. Renvoie le majorant de E/n divisé par psi."""
    l = Dm(2) ** lam
    k = int((lam / 2).to_integral_value(rounding="ROUND_CEILING"))  # log2 r
    r = Dm(2) ** k
    Q = int(((l - 6) / (4 * k)).to_integral_value(rounding="ROUND_FLOOR"))
    ok(Q >= 1, "Q >= 1")
    R = int((2 * Q * (12 * l * l).ln()).sqrt().to_integral_value(rounding="ROUND_CEILING"))
    # contraintes, en exposants de 2 : 12 D^2 <= n <=> log2 12 + 4Qk <= l ; 2 Q r^2 <= n
    ok(L2(12) + 4 * Q * k <= l, "12 D^2 <= n")
    ok(L2(2 * Q) + 2 * k <= l, "2 Q r^2 <= n")
    ok(1 <= R <= Q and 6 * R <= Q, "R <= Q/6")
    y1 = Dm(3 * R) / Q
    ok(y1 < Dm("0.5"), "y1 < 1/2")
    # T1/n <= log2(n+1)/n + g2(y1) ; log2(n+1)/n <= (l+1)/2^l, négligeable mais compté
    g2 = y1 * L2(2 * Dm(1).exp() / y1)
    t1 = (l + 1) / (Dm(2) ** min(l, Dm(10 ** 6))) + g2
    # T2/n <= r * (6/D) * c / ... : L = r h c <= r (6n/D) c, c <= 2 D e^{-R^2/(2Q)}, log2(2D+1) <= 2Qk + log2 3
    cD = 2 * (-(Dm(R) ** 2) / (2 * Q)).exp()
    t2 = r * 6 * cD * (2 * Q * k + L2(3))
    t3 = 2 / r
    psi = lam ** 2 / l.sqrt()
    return (t1 + t2 + t3) / psi, Q, R, k


pires = Dm(0)
nl = 0
grille = [Dm(16) + Dm(i) / 20 for i in range(0, 481)] + [Dm(i) for i in range(41, 601)]
for lam in grille:
    v, Q, R, k = choix15(lam)
    ok(v <= Dm("3.981"), f"E/n > 3,981 psi a lambda = {lam}")
    pires = max(pires, v)
    nl += 1
for lam in [16, 20, 30, 60, 100, 300, 600]:
    v, Q, R, k = choix15(Dm(lam))
    print(f"  lambda={lam}: log2 r={k}, Q={float(Q):.4g}, R={float(R):.4g}, majorant E/n = {float(v):.4f} psi")
print(f"  {nl} valeurs de lambda : contraintes exactes respectées, majorant <= {float(pires):.4f} psi <= 3,981 psi")

print("G. Cohérence du plancher sur une grille (minorant ponctuel, pas une preuve)")


def log_b(Q, p, k):
    if k < 0 or k > Q:
        return -1e300
    return lgamma(Q + 1) - lgamma(k + 1) - lgamma(Q - k + 1) + k * log(p) + (Q - k) * log(1 - p)


for lamI in [16, 18, 20, 24, 28]:
    l = 2.0 ** lamI
    e0 = float(eps0(lamI)[0])
    cible = min(1 / 50, e0)
    best = 1e9
    rs = sorted(set([2, 3, 4, 5, 6, 8] + [int(round(1.25 ** i)) for i in range(5, 80)]))
    for r in rs:
        lr = log2(r)
        Qmax = int((l - 2) / (4 * lr))
        if Qmax < 1:
            continue
        pH = (r // 2) / r
        Qs = sorted(set([max(1, int(Qmax * 0.95 ** i)) for i in range(0, 250)]))
        for Q in Qs:
            if 2 * Q * r * r > 2.0 ** min(l, 1000):
                continue
            k0 = int((Q + 1) * pH)
            Rs = sorted(set([max(1, int(Q * 0.92 ** i)) for i in range(0, 250)]))
            for R in Rs:
                y = 3 * R / Q
                t1 = y * log2(2 / y) if y < 2 / 2.718281828 else min(y, log2(3))
                lr0 = log_b(Q, pH, k0 + -(-R // 2)) + log_b(Q, pH, k0 - R // 2)
                t2 = 2 * r * Q * lr * exp(lr0) if lr0 > -700 else 0.0
                v = t1 + t2 + 2 / r
                if v < best:
                    best = v
    print(f"  lambda={lamI}: minimum du minorant = {best:.5f} ; plancher min(1/50, eps0) = {cible:.5f}")
    ok(best >= cible, "minorant sous le plancher")
print("FIN : tous les contrôles de l'auditeur (plancher) passent")
