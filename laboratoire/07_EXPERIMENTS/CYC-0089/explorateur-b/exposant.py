"""CYC-0089, explorateur B : encadrement numerique de E*(n)/n dans le modele de cout.

n = 2^l.  Pour chaque choix (r, Q, R) :
  borne basse (valable pour tout choix admissible, toute M0) :
     T1/n >= x + H(x) - log2(n+1)/n,  x = min(3R/Q, 2/3)   (C_q >= 2^s C(n,s), s <= q)
     T2/n >= r * rho_bas * 2Q log2 r                       (h >= M/D >= n/D, c >= rho_bas D)
     T3/n  = 2/r
     contrainte la plus large : 4 Q log2 r <= l - 2       (12 D^2 <= M <= 3n)
  borne haute (choix realisable avec M0 = V0 f(W0) et M quelconque dans [n, 3n]) :
     T1/n <= x + H(x) + log2(q+1)/n  (x <= 1/2), sinon log2 3
     T2/n <= 6 r rho_haut log2(2D+1),   rho_haut = min(1/2, 2 exp(-(R-1)^2/(2Q)))
     contrainte la plus stricte : 4 Q log2 r <= l - log2 12
rho_bas = max(1/D, forme explicite du theoreme B1).
On minimise chaque borne sur une grille (r entier, Q pres du maximum, R entier optimise).
Le terme 1/n de x (q = floor(3nR/Q)) est neglige : il est inferieur a 2^-l.
La colonne psi = (log2 l)^2 / sqrt(l) est l'ordre annonce par le manuscrit.
"""
from math import log2, exp, sqrt, floor, log


def H(x):
    if x <= 0 or x >= 1:
        return 0.0
    return -x * log2(x) - (1 - x) * log2(1 - x)


def rho_bas(r, Q, R):
    vals = [2.0 ** (-2 * Q * log2(r))]
    if r % 2 == 0 and R <= Q:
        vals.append(exp(-R * R / (Q - R + 1)) / (2 * sqrt(Q)))
    k = r // 2
    m0 = floor(Q * 2 * k * (r - k) / (r * r))
    if 1 <= R <= m0:
        vals.append(0.5 * exp(-(R + 1) ** 2 / (2 * (m0 - R + 1))) / sqrt(2 * (m0 + 2)))
    return max(vals)


def rho_haut(r, Q, R):
    return min(0.5, 2 * exp(-(R - 1) ** 2 / (2 * Q)))


def e_bas(l, r, Q, R):
    x = min(3 * R / Q, 2 / 3)
    t1 = max(0.0, x + H(x) - (l + 1) * 2.0 ** (-l))
    t2 = r * rho_bas(r, Q, R) * 2 * Q * log2(r)
    return t1 + t2 + 2 / r


def e_haut(l, r, Q, R):
    x = 3 * R / Q
    t1 = x + H(x) + (l + 2) * 2.0 ** (-l) if x <= 0.5 else log2(3)
    D = 2 * Q * log2(r)
    t2 = 6 * r * rho_haut(r, Q, R) * (D + 1)
    return t1 + t2 + 2 / r


def meilleur_R(f, Q):
    # recherche sur grille logarithmique puis affinage local
    cands = sorted(set([1, Q] + [max(1, min(Q, int(round(Q * 2 ** (-k / 8))))) for k in range(0, 8 * 64)]))
    vals = [(f(R), R) for R in cands]
    v, R0 = min(vals)
    lo, hi = max(1, R0 // 2), min(Q, R0 * 2 + 2)
    pas = max(1, (hi - lo) // 400)
    for R in range(lo, hi + 1, pas):
        v2 = f(R)
        if v2 < v:
            v, R0 = v2, R
    for R in range(max(1, R0 - pas), min(Q, R0 + pas) + 1):
        v2 = f(R)
        if v2 < v:
            v, R0 = v2, R
    return v, R0


def minimise(l, borne, marge):
    best = (float("inf"), None)
    rmax = max(3, int(2 ** min((l - marge) / 4, 60)))
    rs = sorted(set(list(range(2, min(rmax, 64) + 1)) + [int(round(2 ** (k / 4))) for k in range(4, 4 * 40) if 2 ** (k / 4) <= rmax]))
    for r in rs:
        Qmax = floor((l - marge) / (4 * log2(r)))
        if Qmax < 1:
            continue
        Qs = sorted(set([Qmax] + [max(1, int(Qmax / 2 ** (k / 4))) for k in range(1, 12)]))
        for Q in Qs:
            v, R = meilleur_R(lambda R: borne(l, r, Q, R), Q)
            if v < best[0]:
                best = (v, (r, Q, R))
    return best


def main():
    print(" l=log2 n |  E_bas/n   (r,Q,R)               |  E_haut/n  (r,Q,R)                | psi(l)    bas/psi  haut/psi")
    for j in list(range(4, 41, 2)) + [48, 56, 64]:
        l = 2.0 ** j
        vb, cb = minimise(l, e_bas, 2.0)
        vh, ch = minimise(l, e_haut, log2(12))
        psi = log2(l) ** 2 / sqrt(l)
        print(f" 2^{j:<3d}    | {vb:.4e} {str(cb):24s}| {vh:.4e} {str(ch):24s}| {psi:.3e} {vb/psi:7.3f} {vh/psi:7.3f}", flush=True)


if __name__ == "__main__":
    main()
