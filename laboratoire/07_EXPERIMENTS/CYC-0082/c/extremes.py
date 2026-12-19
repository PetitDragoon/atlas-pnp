"""R3 · valeurs extrêmes d'influence (loi uniforme) sur les symétries d'arité n, par SAT + cardinalité,
avec recherche dichotomique. Chaque témoin est recontrôlé par énumération directe des 6^n matrices
(noyau.est_symetrie_rapide), indépendante du codage CNF.

  E1 « minmax » : plus petite influence maximale possible ;
  E2 « maxtot » : plus grande influence totale possible ;
  E3 « maxmin » : plus grande influence minimale possible (toutes les coordonnées influentes).

    python3 -B extremes.py N minmax|maxtot|maxmin [cadical|kissat]
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import contraintes as K
import cegar as G
from noyau import *


def pivots(n):
    """Classes d'arêtes {x, x+e_i} modulo le pliage ; renvoie {i: [(x, y), ...]} (représentants)."""
    plein = (1 << n) - 1; cl = {i: [] for i in range(n)}
    for i in range(n):
        b = 1 << i
        for x in range(1 << n):
            if x & b: continue
            if x <= (plein ^ x ^ b): cl[i].append((x, x | b))
    return cl


class Pb:
    def __init__(self, n):
        self.n = n; self.base = [list(c) for c in K.clauses(n)]
        self.nv = (1 << (n - 1)) - 1; self.extra = []

    def neuf(self):
        self.nv += 1; return self.nv

    def litf(self, x):
        return K.lit(x, self.n)

    def var_pivot(self, x, y, sens):
        """p avec p -> f(x) != f(y) (sens 'min' : utilisé pour minorer) ou f(x) != f(y) -> p (sens 'maj')."""
        p = self.neuf(); a, b = self.litf(x), self.litf(y)
        def c(*ls):
            out = []
            for l in ls:
                if l in ("V",): return
                if l == "F": continue
                if isinstance(l, tuple): l = -l[1] if l[0] == "non" else l
                out.append(l)
            self.extra.append(out)
        neg = lambda l: "F" if l == "V" else "V" if l == "F" else -l
        if sens == "min":   # p -> a xor b
            c(-p, a, b); c(-p, neg(a), neg(b))
        else:               # a xor b -> p
            c(neg(a), b, p); c(a, neg(b), p)
        return p

    def au_plus(self, lits, k):
        """Compteur séquentiel de Sinz : au plus k des littéraux sont vrais."""
        m = len(lits)
        if k >= m: return
        if k == 0:
            for l in lits: self.extra.append([-l])
            return
        s = [[self.neuf() for _ in range(k)] for _ in range(m)]
        E = self.extra
        E.append([-lits[0], s[0][0]])
        for j in range(1, k): E.append([-s[0][j]])
        for i in range(1, m):
            E.append([-lits[i], s[i][0]]); E.append([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                E.append([-lits[i], -s[i - 1][j - 1], s[i][j]]); E.append([-s[i - 1][j], s[i][j]])
            E.append([-lits[i], -s[i - 1][k - 1]])

    def resoudre(self, sv):
        s = G.resoudre(self.nv, self.base + self.extra, sv)
        if s is None: return None
        return K.table({v for v in s if v < (1 << (self.n - 1))}, self.n)


def essai(n, mode, k, sv):
    P = Pb(n); cl = pivots(n)
    if mode == "minmax":
        for i in range(n): P.au_plus([P.var_pivot(x, y, "maj") for x, y in cl[i]], k)
    elif mode == "maxmin":
        for i in range(n):
            ps = [P.var_pivot(x, y, "min") for x, y in cl[i]]
            P.au_plus([-p for p in ps], len(ps) - k)
    elif mode == "maxtot":
        ps = [P.var_pivot(x, y, "min") for i in range(n) for x, y in cl[i]]
        P.au_plus([-p for p in ps], len(ps) - k)
    return P.resoudre(sv)


def classes_par_coord(f, n):
    cl = pivots(n)
    return [sum(f[x] != f[y] for x, y in cl[i]) for i in range(n)]


def dichotomie(n, mode, sv="cadical", journal=sys.stdout):
    m = 1 << (n - 2)
    if mode == "minmax": lo, hi = 0, m           # plus petit k réalisable
    elif mode == "maxmin": lo, hi = 0, m         # plus grand k réalisable
    else: lo, hi = 0, n * m
    meilleur = None
    while lo < hi:
        mid = (lo + hi) // 2 if mode == "minmax" else (lo + hi + 1) // 2
        t0 = time.time(); f = essai(n, mode, mid, sv)
        print(f"   {mode} n={n} k={mid} : {'oui' if f else 'non'} ({time.time() - t0:.0f} s)", file=journal, flush=True)
        if mode == "minmax":
            if f: hi = mid; meilleur = f
            else: lo = mid + 1
        else:
            if f: lo = mid; meilleur = f
            else: hi = mid - 1
    if meilleur is None: meilleur = essai(n, mode, lo, sv)
    return lo, meilleur


if __name__ == "__main__":
    n = int(sys.argv[1]); mode = sys.argv[2]; sv = sys.argv[3] if len(sys.argv) > 3 else "cadical"
    k, f = dichotomie(n, mode, sv)
    cpc = classes_par_coord(f, n); den = 1 << (n - 2)
    ok = est_symetrie_rapide(f, n)[0] and pliee(f, n) and idempotente(f, n)
    inf = influences_p(f, n, 0.5)
    print(f"{mode} arité {n} : k = {k} classes, soit influence {'maximale' if mode == 'minmax' else 'minimale' if mode == 'maxmin' else 'totale'} "
          f"{(k / den) if mode != 'maxtot' else k / den:.4f} ; témoin recontrôlé par énumération directe : {ok}")
    print(f"   influences uniformes du témoin : {[round(v, 4) for v in inf]} (totale {sum(inf):.4f}) ; unate : {unate(f, n)}")
    print(f"   table (hex, bit x = f(x)) : {format(int(''.join(map(str, reversed(f))), 2), 'x')}")
