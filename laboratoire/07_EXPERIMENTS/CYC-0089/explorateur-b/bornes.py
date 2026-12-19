"""CYC-0089, explorateur B : tableau exact des bornes sur c(r, Q, R)/D.

  bas_exact   Pr[Z' - Z >= R], Z, Z' iid Bin(Q, floor(r/2)/r)     (theoreme B1, exact)
  bas_expl    forme explicite : r pair  exp(-R^2/(Q-R+1)) / (2 sqrt Q)
                                tout r  (1/2) exp(-(R+1)^2/(2(m0-R+1))) / sqrt(2(m0+2))
  haut_exact  min( Pr[W impair], min_fenetre Pr[W hors fenetre de R entiers] ),
              W ~ Bin(Q, (r-1)/(2r))                               (construction V0 f(W0))
  hoeff       2 exp(-(R-1)^2/(2Q))                                  (Hoeffding, borne B3)
  manus       2 exp(-R^2/(8Q))  (si R >= 32 et 6R <= Q)              (borne acquise)
Colonnes kappa = ln(D/c) * Q / R^2 pour bas_exact et haut_exact.
Tout est calcule exactement (Fraction) puis converti en flottant pour l'affichage.
"""
from fractions import Fraction
from math import comb, exp, log, sqrt, floor


def bas_exact(r, Q, R):
    k = r // 2
    p = Fraction(k, r)
    b = [comb(Q, j) * p ** j * (1 - p) ** (Q - j) for j in range(Q + 1)]
    # distribution de la difference
    cum = [Fraction(0)] * (Q + 2)  # cum[i] = Pr[Z <= i]
    s = Fraction(0)
    for j in range(Q + 1):
        s += b[j]
        cum[j] = s
    tot = Fraction(0)
    for j in range(Q + 1):  # Z' = j, Z <= j - R
        if j - R >= 0:
            tot += b[j] * cum[j - R]
    return tot


def bas_expl(r, Q, R):
    vals = []
    if r % 2 == 0 and R <= Q:
        vals.append(exp(-R * R / (Q - R + 1)) / (2 * sqrt(Q)))
    k = r // 2
    m0 = floor(Q * 2 * k * (r - k) / (r * r))
    if 1 <= R <= m0:
        vals.append(0.5 * exp(-(R + 1) ** 2 / (2 * (m0 - R + 1))) / sqrt(2 * (m0 + 2)))
    return max(vals) if vals else 0.0


def haut_exact(r, Q, R):
    p = Fraction(r - 1, 2 * r)
    w = [comb(Q, j) * p ** j * (1 - p) ** (Q - j) for j in range(Q + 1)]
    impair = sum(w[j] for j in range(1, Q + 1, 2))
    best = impair
    for s in range(0, Q + 1):
        hors = 1 - sum(w[s:s + R])
        if hors < best:
            best = hors
    return best


def main():
    print("r   Q    R  R/sqrtQ | bas_exact   bas_expl  | haut_exact   hoeff      manus     | kappa_bas kappa_haut  rapport")
    for r in (2, 3, 4, 6, 10):
        for Q in (16, 64, 256, 1024):
            for t in (0.5, 1, 2, 3, 4, 6):
                R = max(1, round(t * sqrt(Q)))
                if R > Q:
                    continue
                lo = bas_exact(r, Q, R)
                hi = haut_exact(r, Q, R)
                assert lo <= hi, (r, Q, R)
                le = bas_expl(r, Q, R)
                assert le <= float(lo) * (1 + 1e-12), (r, Q, R, le, float(lo))
                ho = min(1.0, 2 * exp(-(R - 1) ** 2 / (2 * Q)))
                ma = 2 * exp(-R * R / (8 * Q)) if (R >= 32 and 6 * R <= Q) else float("nan")
                kb = -log(float(lo)) * Q / R ** 2
                kh = -log(float(hi)) * Q / R ** 2
                print(f"{r:2d} {Q:4d} {R:4d} {R/sqrt(Q):5.2f}  | {float(lo):.3e} {le:.3e} | {float(hi):.3e} {ho:.3e} {ma:.3e} | {kb:8.3f} {kh:8.3f}  {kb/kh if kh>0 else float('nan'):6.3f}")
    print()
    print("Limites theoriques des kappa quand R/sqrt(Q) -> infini et R/Q -> 0 :")
    for r in (2, 3, 4, 6, 10, 100):
        k = r // 2
        varZ = 2 * (k / r) * (1 - k / r)  # variance de Z'-Z par position
        varW = (r * r - 1) / (4 * r * r)
        print(f"  r={r:3d}  kappa_bas -> 1/(2*{varZ:.4f}) = {1/(2*varZ):.4f}   kappa_haut -> 1/(8*{varW:.4f}) = {1/(8*varW):.4f}   rapport {(1/(2*varZ))/(1/(8*varW)):.4f}")


if __name__ == "__main__":
    main()
