"""CYC-0091, explorateur A : degré de la fonction « côté » de la bipartition des états de colonne.

On fixe la couleur de z à 0 (symétrie des couleurs). Un état de colonne est c = (c_0, ..., c_r)
dans [3]^r x {1, 2} (c_r != 0, arête z-(m,r)). On reprend l'enroulement de classe K du cycle 87
(B, colonne.py : marche z -> niveaux pairs décroissants -> niveaux impairs croissants -> z,
pas adjacent à z compté rho, pas de distance 2 comptés -2 rho), dont le signe donne une
bipartition du graphe des états T_r (draft CYC-0087, prop. 2.4 et lemme 2.3).

Pour une fonction g sur [3]^r x {1,2}, la représentation dans la base tensorielle
{1, x_{v,1}, x_{v,2}} (v < r) et {1, x_{r,1}} (v = r) est unique ; ses coefficients sont
entiers (différences finies). Le degré sur F_p est la plus grande taille de support d'un
coefficient non divisible par p. Ce degré minore celui de y = sum_c x_{z,c} g(c - c_z) modulo
l'idéal de {z} U colonne (et le majore à 1 près).

Usage : python3 -B degre_cote.py rmax [p1 p2 ...]   (p = 0 : sur Q)
"""
import sys, itertools


def marche(r):
    pairs = list(range(r, -1, -2)) if r % 2 == 0 else list(range(r - 1, -1, -2))
    impairs = list(range(1, r + 1, 2))
    return pairs + impairs, (r % 2 == 0)


def rho(a, b):
    d = (b - a) % 3
    return 1 if d == 1 else (-1 if d == 2 else 0)


def K(c, r):
    seq, top_debut = marche(r)
    pts = [None] + seq + [None]      # None = z, couleur 0
    col = lambda u: 0 if u is None else c[u]
    tot = 0
    for j in range(len(pts) - 1):
        un_pas = (j == 0 and top_debut) or (j == len(pts) - 2 and not top_debut)
        tot += (1 if un_pas else -2) * rho(col(pts[j]), col(pts[j + 1]))
    return tot


def coefficients(g, r):
    """g : dict état -> entier. Renvoie dict (support, valeurs) -> coefficient entier.
    Base : pour v < r, éléments 0 (constante), 1 (x_{v,1}), 2 (x_{v,2}) ; pour v = r : 0, 1 (x_{r,1})
    avec la couleur de référence 0 pour v < r et 2 pour v = r."""
    # tableau indexé par t = (t_0..t_r), t_v = 0 signifie « couleur de référence »
    doms = [range(3)] * r + [range(2)]
    ref = lambda v, t: (t if v < r else (1 if t == 1 else 2))
    F = {}
    for t in itertools.product(*doms):
        c = tuple(ref(v, t[v]) for v in range(r + 1))
        F[t] = g[c]
    # transformée de Möbius coordonnée par coordonnée : coef(t) = sum_{s <= t} (-1)^{...} F(s)
    # avec s_v in {0, t_v} (les indicatrices x_{v,a} - [ref] ... ) : base {1, [c_v = a]} pour a != ref
    for v in range(r + 1):
        G = {}
        for t, val in F.items():
            if t[v] == 0:
                G[t] = val
            else:
                s = list(t); s[v] = 0
                G[t] = val - F[tuple(s)]
        F = G
    return F


def degre(coefs, p):
    best = -1
    for t, cf in coefs.items():
        if cf != 0 and (p == 0 or cf % p != 0):
            best = max(best, sum(1 for x in t if x))
    return best


if __name__ == '__main__':
    rmax = int(sys.argv[1])
    ps = [int(x) for x in sys.argv[2:]] or [0, 2, 3, 5, 7, 11, 13]
    for r in range(1, rmax + 1):
        etats = [c for c in itertools.product(range(3), repeat=r + 1) if c[r] != 0]
        Ks = {c: K(c, r) for c in etats}
        assert all(k % 2 != 0 and k % 3 == 0 for k in Ks.values())
        g = {c: (1 if Ks[c] > 0 else 0) for c in etats}
        co = coefficients(g, r)
        cK = coefficients(Ks, r)
        vals = sorted(set(Ks.values()))
        print(f"r={r} : {len(etats)} états, valeurs de K = {vals}")
        print("   degré de [K>0] : " + ", ".join(f"{'Q' if p == 0 else 'F_'+str(p)}={degre(co, p)}" for p in ps)
              + f"   (degré de K : {degre(cK, 0)})", flush=True)
