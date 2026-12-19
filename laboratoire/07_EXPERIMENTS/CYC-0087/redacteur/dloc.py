"""CYC-0087, rédacteur : test de la seconde recherche (idée 4 de C), degré local d_loc(r).

Fenêtre W_r = {z} U colonne A U colonne B (deux colonnes voisines) ; le sous-graphe induit est le cycle
impair de longueur 2r+3 : arête de base A0-B0, arêtes croisées A_i-B_{i+1} et B_i-A_{i+1} (i < r),
arêtes z-A_r et z-B_r.  Étiquettes locales : A_i -> i, B_i -> r+1+i, z -> 2r+2.

T_r : états c = (c_0..c_r) d'une colonne avec c_r != 0 (couleur de z fixée à 0) ; s ~ t si
s_0 != t_0, s_i != t_{i+1}, t_i != s_{i+1}.  T_r est biparti ; cote(c) dans {0,1} par parcours en
largeur (racine de chaque composante = plus petit état, côté 0).
y_A = somme, sur les couleurs c_z et les états c de côté 0 relativement à z (cote(c - c_z) = 0),
de x_{z,c_z} prod_i x_{A_i, c_i}  (degré r+2) ; de même y_B.

d_loc(r) = plus petit d tel que y_A + y_B - 1 soit dans I_d(P(W_r)) (convention deg(g_p p) <= d).
Méthode : base des colorations partielles propres (réduction exacte de C, § 0 du rapport C),
lignes sum_a e[alpha + v:a] - e[alpha] ; ajout incrémental par niveau |alpha| = d - 1 ; test
d'appartenance de la cible.  Corps : p premier, ou p = 0 (Q exact, Fraction).
Usage : python3 -B dloc.py r p dmax
"""
import sys
import time
import itertools
from collections import deque
from fractions import Fraction


def etats(r):
    return [c for c in itertools.product(range(3), repeat=r + 1) if c[r] != 0]


def compat(s, t, r):
    if s[0] == t[0]:
        return False
    return all(s[i] != t[i + 1] and t[i] != s[i + 1] for i in range(r))


def bipartition(r, inverser=False):
    """inverser : retourne les côtés de toutes les composantes sauf la première (autre choix de y)."""
    S = etats(r)
    adj = {s: [t for t in S if compat(s, t, r)] for s in S}
    cote, ncomp, biparti = {}, 0, True
    for s0 in sorted(S):
        if s0 in cote:
            continue
        ncomp += 1
        cote[s0] = 1 if (inverser and ncomp > 1) else 0
        q = deque([s0])
        while q:
            s = q.popleft()
            for t in adj[s]:
                if t not in cote:
                    cote[t] = 1 - cote[s]
                    q.append(t)
                elif cote[t] == cote[s]:
                    biparti = False
    return cote, ncomp, biparti, sum(len(v) for v in adj.values()) // 2


def systeme(r):
    nv = 2 * r + 3
    z = 2 * r + 2
    A = list(range(r + 1))
    B = list(range(r + 1, 2 * r + 2))
    E = {frozenset((A[0], B[0]))}
    for i in range(r):
        E.add(frozenset((A[i], B[i + 1])))
        E.add(frozenset((B[i], A[i + 1])))
    E.add(frozenset((z, A[r])))
    E.add(frozenset((z, B[r])))
    return nv, z, A, B, E


def y_poly(r, col, z, cote):
    """y sur la colonne col : dict {coloration partielle (frozenset) : 1}."""
    y = {}
    for cz in range(3):
        for c in itertools.product(range(3), repeat=r + 1):
            if c[r] == cz:
                continue
            rel = tuple((ci - cz) % 3 for ci in c)
            if cote[rel] == 0:
                al = frozenset([(z, cz)] + [(col[i], c[i]) for i in range(r + 1)])
                y[al] = 1
    return y


class Espace:
    """Espace engendré par les lignes, élimination creuse incrémentale (pivot = plus grande colonne)."""

    def __init__(self, p):
        self.p = p
        self.piv = {}
        self.cle = {}

    def k(self, al):
        c = self.cle.get(al)
        if c is None:
            c = (len(al), tuple(sorted(al)))
            self.cle[al] = c
        return c

    def norm(self, x):
        return x % self.p if self.p else x

    def inv(self, x):
        return pow(x, self.p - 2, self.p) if self.p else 1 / Fraction(x)

    def reduire(self, row, inserer):
        p = self.p
        while row:
            c = max(row, key=self.k)
            pr = self.piv.get(c)
            if pr is None:
                if inserer:
                    f = self.inv(row[c])
                    self.piv[c] = {cc: self.norm(x * f) for cc, x in row.items()}
                return row
            f = row[c]
            for cc, x in pr.items():
                y = row.get(cc, 0) - f * x
                if p:
                    y %= p
                if y:
                    row[cc] = y
                else:
                    row.pop(cc, None)
        return row

    def contient(self, cible):
        row = {a: self.norm(x) for a, x in cible.items() if self.norm(x)}
        return not self.reduire(row, False)


def degre_min(nv, E, cibles, p, dmax, dmin=0, label="", temoin=None):
    """Plus petit d <= dmax tel que chaque cible soit dans I_d ; renvoie {nom: d}."""
    def propre_ext(al, v, a):
        return all(not (frozenset((u, v)) in E and b == a) for (u, b) in al)
    esp = Espace(p)
    res = {nom: None for nom in cibles}
    niveau = [frozenset()]          # colorations partielles propres de taille e
    t0 = time.time()
    for d in range(1, dmax + 1):
        # lignes pour |alpha| = d - 1
        nouv = set()
        nl = 0
        for al in niveau:
            dom = {u for u, _ in al}
            for v in range(nv):
                if v in dom:
                    continue
                row = {al: -1}
                for a in range(3):
                    if propre_ext(al, v, a):
                        b = al | {(v, a)}
                        row[b] = 1
                        nouv.add(b)
                esp.reduire({c: esp.norm(x) for c, x in row.items()}, True)
                nl += 1
        niveau = list(nouv)
        for nom, cib in cibles.items():
            if res[nom] is None and d >= dmin and max(len(a) for a in cib) <= d and esp.contient(cib):
                res[nom] = d
        neg = None if temoin is None or max(len(a) for a in temoin) > d else esp.contient(temoin)
        print(f"  {label} p={p} d={d} : lignes ajoutées={nl}, colonnes de taille d={len(niveau)}, "
              f"rang={len(esp.piv)}, appartenances={res}, témoin négatif y_A+y_B dans I_d : {neg}  "
              f"[{time.time() - t0:.1f} s]", flush=True)
        if all(v is not None for v in res.values()):
            break
    return res


def main():
    r, p, dmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    inv = len(sys.argv) > 4 and sys.argv[4] == 'inverser'
    cote, ncomp, bip, nar = bipartition(r, inv)
    if inv:
        print("choix inversé de la bipartition sur les composantes 2 et suivantes")
    print(f"r={r} : T_r a {len(cote)} sommets, {nar} arêtes, {ncomp} composante(s), biparti = {bip}")
    nv, z, A, B, E = systeme(r)
    yA = y_poly(r, A, z, cote)
    yB = y_poly(r, B, z, cote)
    # contrôle : y_A + y_B - 1 s'annule sur toutes les colorations propres de la fenêtre
    nul = True
    for c in itertools.product(range(3), repeat=nv):
        if any(c[u] == c[v] for (u, v) in map(tuple, E)):
            continue
        pt = {(v, c[v]) for v in range(nv)}
        val = sum(1 for al in yA if al <= pt) + sum(1 for al in yB if al <= pt) - 1
        nul &= (val == 0)
    print(f"r={r} : y_A + y_B - 1 nul sur les colorations propres de la fenêtre : {nul} ; deg y = {r + 2}")
    cible = dict(yA)
    for al in yB:
        cible[al] = cible.get(al, 0) + 1
    cible[frozenset()] = cible.get(frozenset(), 0) - 1
    temoin = dict(cible)
    temoin[frozenset()] = temoin.get(frozenset(), 0) + 1    # contrôle négatif : y_A + y_B (vaut 1 partout)
    temoin = {a: x for a, x in temoin.items() if x}
    res = degre_min(nv, E, {"y_A+y_B-1": cible}, p, dmax, dmin=r + 2, label=f"fenêtre r={r}",
                    temoin=temoin)
    d = res['y_A+y_B-1']
    # composition (rapport, § 3) : 2 y_0 - 1 dans I_{d_loc}, puis 1 = (2y_0 - 1)^2 - 4 (y_0^2 - y_0),
    # avec y_0^2 - y_0 dans I_{2r+4} (réduction U et B) : d_NS <= max(r + 2 + d_loc, 2r + 4).
    borne = None if d is None else max(r + 2 + d, 2 * r + 4)
    print(f"RÉSULTAT r={r} p={p} : d_loc = {d if d else '> %d' % dmax} ; borne composée d_NS <= {borne} "
          f"(tout corps) ; borne annoncée par C : 3r+5 = {3 * r + 5}")


if __name__ == "__main__":
    main()
