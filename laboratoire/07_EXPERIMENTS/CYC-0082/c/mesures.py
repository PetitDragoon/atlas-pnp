"""R3 · mesures d'influence sur les symétries du cas nº 16.
Arités 5 et 6 : énumération complète (enumere.py). Arités 7 à 9 : témoins SAT (extremes.py).

    python3 -B mesures.py
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import *

PS = (0.1, 0.25, 0.5)            # f pliée : Inf^(p) = Inf^(1-p), inutile de prendre p > 1/2
DELTAS = (0.1, 0.2, 0.3)


def profil(f, n):
    r = {}
    for p in PS:
        inf = influences_p(f, n, p)
        r[f"I_p{p}"] = sum(inf); r[f"M_p{p}"] = max(inf)
        if p == 0.5:
            r["inf_u"] = inf
            for d in DELTAS: r[f"N_u{d}"] = sum(v >= d - 1e-12 for v in inf)
    sh = influences_shapley(f, n)
    r["I_sh"] = sum(sh); r["M_sh"] = max(sh); r["inf_sh"] = sh
    for d in DELTAS: r[f"N_sh{d}"] = sum(v >= d - 1e-12 for v in sh)
    return r


def selection(f, n, d, mesure):
    inf = influences_p(f, n, 0.5) if mesure == "u" else influences_shapley(f, n)
    return {i for i in range(n) if inf[i] >= d - 1e-12}


def preservation(f, n, d, mesure="u"):
    """Fraction exacte des 2-à-1 (couplages de [n]) tels que pi(Sel f) ∩ Sel(f^pi) ≠ ∅, Sel = {Inf ≥ d}."""
    S = selection(f, n, d, mesure)
    if not S: return 0.0, 0
    bons = tot = 0
    for c in couplages(list(range(n))):
        pi = carte_de(c, n); g = mineur(f, n, pi, n // 2)
        T = selection(g, n // 2, d, mesure)
        tot += 1; bons += any(pi[i] in T for i in S)
    return bons / tot, len(S)


def hexa(f):
    return format(int("".join(map(str, reversed(f))), 2), "x")


def resume(fs, n, titre, sortie):
    cles = ["I_p0.5", "M_p0.5", "I_p0.25", "M_p0.25", "I_p0.1", "M_p0.1", "I_sh", "M_sh"] + \
           [f"N_u{d}" for d in DELTAS] + [f"N_sh{d}" for d in DELTAS]
    prof = [profil(f, n) for f in fs]
    print(f"\n{titre} · arité {n} · {len(fs)} fonctions", file=sortie)
    for k in cles:
        vals = [p[k] for p in prof]
        imin = min(range(len(fs)), key=lambda t: vals[t]); imax = max(range(len(fs)), key=lambda t: vals[t])
        print(f"  {k:9s} min {vals[imin]:.4f} (f = {hexa(fs[imin])})  max {vals[imax]:.4f} (f = {hexa(fs[imax])})", file=sortie)
    return prof


if __name__ == "__main__":
    import enumere
    out = sys.stdout
    for n in (5, 6):
        t0 = time.time(); fs = enumere.enumere(n)
        prof = resume(fs, n, "Énumération complète", out)
        nu = [f for f in fs if not unate(f, n)]
        resume(nu, n, "Sous-ensemble non unate", out)
        if n == 6:
            for mes in ("u", "sh"):
                for d in (0.1, 0.2):
                    res = [preservation(f, n, d, mes) for f in fs]
                    vides = sum(1 for q, s in res if s == 0)
                    qs = [q for q, s in res if s > 0]
                    i = min(range(len(fs)), key=lambda t: res[t][0] if res[t][1] else 9)
                    print(f"  2-à-1 (arité 6 → 3), Sel = {{Inf_{mes} ≥ {d}}} : Sel vide pour {vides} fonctions ; "
                          f"min Pr[pi(Sel f) ∩ Sel(f^pi) ≠ ∅] = {min(qs):.3f} (f = {hexa(fs[i])}, |Sel| = {res[i][1]}) ; "
                          f"max |Sel| = {max(s for q, s in res)}", file=out, flush=True)
        print(f"  ({time.time() - t0:.0f} s)", file=out, flush=True)
