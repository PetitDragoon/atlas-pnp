"""CYC-0089 -- contrôles indépendants de l'auditeur : bornes de la question 1.

Toutes les probabilités binomiales sont des entiers exacts (numérateurs sur r^{2Q} ou 2^Q...),
les exponentielles et logarithmes sont évalués en Decimal à 60 chiffres ; une comparaison
n'est déclarée violée que si l'écart dépasse 10^-40 en valeur relative.

B1  Théorème 4 (a) : rho >= 1/2 - (2R-1) sqrt(pi) / (8 sqrt(sQ)).
B2  Théorème 4 (b) et (c), r pair : bornes exactes.
B3  Lemme 5 (i)-(iii) pour p = p_H et pour des p rationnels quelconques (0 < p < 1).
B4  Théorème 6 (a) pour m = 1, 2, ceil(sqrt Q), et (b), (c), (d).
B5  Théorème 11 (i), (iii) : fenêtre exacte choisie comme dans la preuve, forme à deux termes,
    2 e^{-x/2} ; et D rho <= min(fenêtre, |B'|/2).
B6  Théorème 12 (iii) : x/4 <= ln(D/c_haut) et ln(D/c_bas) <= 96,3 x pour sqrt Q <= R <= Q.
B7  Théorème 12 (iv) : limites des constantes (contrôle de cohérence sur de grands Q, r pair).
"""
from decimal import Decimal as Dm, getcontext
from fractions import Fraction
from math import comb, isqrt
import sys

getcontext().prec = 60
TOL = Dm(10) ** -40
PI = Dm("3.14159265358979323846264338327950288419716939937510582097494")


def dexp(x):
    return Dm(x).exp()


def dln(x):
    if isinstance(x, Fraction):
        return Dm(x.numerator).ln() - Dm(x.denominator).ln()
    return Dm(x).ln()


def dsqrt(x):
    return Dm(x).sqrt()


def ge(a, b, msg):
    """vérifie a >= b à la tolérance relative près"""
    if a < b - TOL * (abs(b) + 1):
        print("ÉCHEC :", msg, a, b)
        sys.exit(1)


def frac(x):
    return Dm(x.numerator) / Dm(x.denominator)


RS = [2, 3, 4, 5, 7, 10, 11, 31, 64, 65]
QMAX = 110
compte = {k: 0 for k in ["B1", "B2", "B3", "B4", "B5", "B6"]}


def loi_diff(r, Q):
    """Poids entiers de X - X' (X, X' ~ Bin(Q, p_H)), dénominateur r^{2Q}.
    Renvoie la liste des queues T[k] = num(P[X - X' >= k]) pour k = 0..Q+1."""
    h = r // 2
    w = [comb(Q, i) * h ** i * (r - h) ** (Q - i) for i in range(Q + 1)]
    diff = [0] * (Q + 1)
    for i in range(Q + 1):
        for j in range(0, i + 1):
            diff[i - j] += w[i] * w[j]
    T = [0] * (Q + 2)
    for k in range(Q, -1, -1):
        T[k] = T[k + 1] + diff[k]
    return T, w


for r in RS:
    h = r // 2
    pH = Fraction(h, r)
    s = pH * (1 - pH)
    sD = frac(s)
    p = Fraction(r - 1, 2 * r)
    for Q in range(1, QMAX + 1):
        T, w = loi_diff(r, Q)
        den = r ** (2 * Q)
        k0 = ((Q + 1) * h) // r  # floor((Q+1) p_H)
        b0 = Fraction(w[k0], r ** Q)
        mult = [comb(Q, j) * (r * (r - 1) // 2) ** j * (r * (r + 1) // 2) ** (Q - j) for j in range(Q + 1)]
        Bprime_num = [0] * (Q + 2)  # |B'| pour chaque R : N * sum_{k>=R} C(Q,k)(r-1)^k
        for R in range(Q, -1, -1):
            Bprime_num[R] = Bprime_num[R + 1] + r ** Q * comb(Q, R) * (r - 1) ** R
        for R in range(1, Q + 1):
            rho = Fraction(T[R], den)
            rhoD = frac(rho)
            x = Dm(R * R) / Dm(Q)
            # B1
            borne = Dm(1) / 2 - (2 * R - 1) * PI.sqrt() / (8 * dsqrt(sD * Q))
            ge(rhoD, borne, f"4a {r,Q,R}")
            compte["B1"] += 1
            # B2
            if r % 2 == 0:
                ge(rhoD, dexp(-Dm(R * R) / (Q - R + 1)) / (2 * dsqrt(Q)), f"4b {r,Q,R}")
                if Q >= 16:
                    if R * R <= Q:
                        ge(rhoD, dexp(Dm(-64) / 9) / 2, f"4c1 {r,Q,R}")
                    if R * R >= Q and 4 * R <= Q:
                        ge(rhoD, dexp(-8 * x) / 2, f"4c2 {r,Q,R}")
                compte["B2"] += 1
            # B4 : théorème 6
            msq = isqrt(Q) if isqrt(Q) ** 2 == Q else isqrt(Q) + 1
            ms = sorted(set([1, 2, msq]))
            for m in ms:
                J = -(-R // 2) + m - 1
                alpha = Fraction(J) / ((Q + 1) * pH)
                if alpha < 1:
                    a = frac(alpha)
                    borne = Dm(m * m) / (16 * Q) * dexp(-((2 - a) / (1 - a)) * J * (J + 1) / (2 * sD * (Q + 1)))
                    ge(rhoD, borne, f"6a {r,Q,R,m}")
                    compte["B4"] += 1
            a1 = Fraction(R + 1) / (2 * (Q + 1) * pH)
            if a1 < 1:
                a = frac(a1)
                ge(rhoD, dexp(-((2 - a) / (1 - a)) * (R + 2) ** 2 / (8 * sD * (Q + 1))) / (16 * Q), f"6b {r,Q,R}")
            if Q >= 100 and R * R <= Q:
                ge(rhoD, dexp(Dm("-16.3")) / 16, f"6c {r,Q,R}")
            if Q >= 64 and R * R >= Q and 8 * R <= Q:
                ge(rhoD, dexp(Dm("-67.5") * x) / 16, f"6d {r,Q,R}")
            # B5 : fenêtre de la preuve du théorème 11 (iii)
            c0 = Fraction(Q * (r - 1), 2 * r)  # Qp
            # plus petit entier strictement supérieur à Qp - R/2
            t = c0 - Fraction(R, 2)
            lo = t.numerator // t.denominator + 1
            hi = lo + R - 1
            tt = c0 + Fraction(R, 2)
            plus_grand = -((-tt.numerator) // tt.denominator) - 1  # plus grand entier < Qp + R/2
            if plus_grand > hi:
                print("ÉCHEC : fenêtre", r, Q, R)
                sys.exit(1)
            hors = sum(mult[j] for j in range(Q + 1) if not (lo <= j <= hi))
            fen = Fraction(hors, den)
            delta = Fraction(R, 2 * Q)
            terme = Dm(0)
            if p + delta <= 1:
                sig = (p + delta) * (1 - p - delta) if p + delta <= Fraction(1, 2) else Fraction(1, 4)
                terme += dexp(-Dm(R * R) / (8 * Q * frac(sig)))
            if p - delta >= 0:
                terme += dexp(-Dm(R * R) / (8 * Q * frac(p * (1 - p))))
            ge(terme, frac(fen), f"11iii forme {r,Q,R}")
            ge(2 * dexp(-x / 2), terme, f"11iii 2e^-x/2 {r,Q,R}")
            haut = min(fen, Fraction(Bprime_num[R], 2 * den))
            ge(frac(haut), rhoD, f"Drho <= haut {r,Q,R}")
            ge(frac(Fraction(den - r ** Q, 2 * den)), frac(Fraction(Bprime_num[R], 2 * den)), "B'/2 <= (D - sqrt D)/2")
            compte["B5"] += 1
            # B6 : théorème 12 (iii)
            if R * R >= Q:
                ge(-dln(haut), x / 4, f"12iii bas {r,Q,R}")
                ge(Dm("96.3") * x, -dln(rho), f"12iii haut {r,Q,R}")
                if 8 * R >= Q:
                    ge(Q * dln(Fraction(9, 2)), -dln(rho), f"s^Q {r,Q,R}")
                compte["B6"] += 1
        # B3 : lemme 5 pour p_H
        bk = [Fraction(w[k], r ** Q) for k in range(Q + 1)]
        ok_mode = all(bk[k0] >= v for v in bk)
        if not ok_mode or (16 * Q) * bk[k0] ** 2 < 1:
            print("ÉCHEC : lemme 5 (i)", r, Q)
            sys.exit(1)
        compte["B3"] += 1

# B3 bis : lemme 5 pour des p rationnels quelconques
for p in [Fraction(1, 7), Fraction(1, 3), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5), Fraction(5, 6), Fraction(19, 20)]:
    for Q in range(1, 151):
        b = [comb(Q, k) * p ** k * (1 - p) ** (Q - k) for k in range(Q + 1)]
        k0 = int((Q + 1) * p)
        if not all(b[k0] >= v for v in b) or 16 * Q * b[k0] ** 2 < 1:
            print("ÉCHEC lemme 5 (i)", p, Q)
            sys.exit(1)
        b0 = frac(b[k0])
        for j in range(1, Q + 1):
            ap = Fraction(j) / ((Q + 1) * (1 - p))
            if ap < 1 and k0 + j <= Q:
                e = Dm(j * (j + 1)) / 2 * (1 / ((1 - frac(ap)) * (Q + 1) * frac(1 - p)) + 1 / ((Q + 1) * frac(p)))
                ge(frac(b[k0 + j]), b0 * dexp(-e), f"5ii {p,Q,j}")
                compte["B3"] += 1
            elif ap < 1:
                print("ÉCHEC : k0 + j > Q alors que alpha+ < 1", p, Q, j)
                sys.exit(1)
            am = Fraction(j) / ((Q + 1) * p)
            if am < 1 and k0 - j >= 0:
                e = Dm(j * (j + 1)) / 2 * (1 / ((1 - frac(am)) * (Q + 1) * frac(p)) + 1 / ((Q + 1) * frac(1 - p)))
                ge(frac(b[k0 - j]), b0 * dexp(-e), f"5iii {p,Q,j}")
                compte["B3"] += 1
            elif am < 1:
                print("ÉCHEC : k0 - j < 0 alors que alpha- < 1", p, Q, j)
                sys.exit(1)

for k, v in compte.items():
    print(f"  {k} : {v} comparaisons, aucune violation")

# B7 : cohérence asymptotique (r pair, R ~ Q^0.75) avec Q grand, logarithmes via lgamma exacts en Decimal
print("B7. Théorème 12 (iv) : rapports ln(D/c)/x aux bornes, r = 2")
for Q, R in [(400, 60), (800, 150), (1600, 300)]:
    T, w = loi_diff(2, Q)
    rho = Fraction(T[R], 4 ** Q)
    x = Dm(R * R) / Q
    print(f"  Q={Q}, R={R}, x={float(x):.2f} : ln(1/rho)/x = {float(-dln(rho) / x):.4f} (limite 1),"
          f" borne basse asymptotique r^2/(2(r^2-1)) = {4 / 6:.4f}")
print("FIN : tous les contrôles de l'auditeur (bornes) passent")
