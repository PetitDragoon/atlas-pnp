"""CYC-0085, explorateur B : loi des descriptions mu_j (circuits comptés avec
multiplicité), à comparer avec nu_j (fonctions distinctes de E_j).

Description de j portes : suite de j portes ; la porte k choisit une des 16
fonctions binaires et un couple ORDONNÉ (répétition permise) parmi les
n + 2 + (k-1) fils déjà présents (0, 1, x_1..x_n, portes 1..k-1) ; la sortie est
la porte j. mu_j = image de l'uniforme sur les 16^j prod_k (n+1+k)^2 descriptions.
(Autre convention possible : sortie sur un fil quelconque ; non retenue ici.)

* exact(n, j) : programmation dynamique sur les multiensembles de fonctions des
  portes (fusion des états égaux), loi exacte de la sortie, puis part des
  sorties qui dépendent de toutes les variables, et masse de « x_n inessentielle »
  et de « x_n non lue » (formule close ((n+1)/(n+j+1))^2).
* monte_carlo(n, j, S) : tirage de S descriptions (graine fixée) ; estime
  mu_j(toutes essentielles), mu_j(existe une inessentielle), mu_j(existe une
  entrée hors du cône de la sortie), mu_j(x_n hors du cône), taille moyenne du cône.
Usage : python3 -B descriptions.py exact n jmax | mc n j S
"""
import sys
import random
from fractions import Fraction


def entrees(n):
    N = 1 << n
    X = []
    for i in range(n):
        X.append(sum(1 << x for x in range(N) if (x >> i) & 1))
    return X


def porte(op, u, v, F):
    nu, nv = u ^ F, v ^ F
    r = 0
    if op & 1:
        r |= nu & nv
    if op & 2:
        r |= nu & v
    if op & 4:
        r |= u & nv
    if op & 8:
        r |= u & v
    return r


def essentielles(f, n):
    N = 1 << n
    r = 0
    for i in range(n):
        m0 = MASQ[(n, i)]
        if ((f >> (1 << i)) ^ f) & m0:
            r |= 1 << i
    return r


MASQ = {}


def preparer(n):
    N = 1 << n
    for i in range(n):
        MASQ[(n, i)] = sum(1 << x for x in range(N) if not (x >> i) & 1)


def exact(n, jmax):
    preparer(n)
    N = 1 << n
    F = (1 << N) - 1
    X = entrees(n)
    base = {}
    for w in [0, F] + X:
        base[w] = base.get(w, 0) + 1
    etats = {(): 1}
    tout = (1 << n) - 1
    res = []
    for k in range(1, jmax + 1):
        suivant = {}
        sortie = {}
        dernier = (k == jmax)
        for etat, poids in etats.items():
            fils = dict(base)
            for g in etat:
                fils[g] = fils.get(g, 0) + 1
            items = list(fils.items())
            for a, ma in items:
                for b, mb in items:
                    w = poids * ma * mb
                    for op in range(16):
                        g = porte(op, a, b, F)
                        sortie[g] = sortie.get(g, 0) + w
                        if not dernier:
                            e2 = tuple(sorted(etat + (g,)))
                            suivant[e2] = suivant.get(e2, 0) + w
        total = sum(sortie.values())
        attendu = 1
        for i in range(1, k + 1):
            attendu *= 16 * (n + 1 + i) ** 2
        assert total == attendu, (total, attendu)
        ess = sum(w for g, w in sortie.items() if essentielles(g, n) == tout)
        ign = sum(w for g, w in sortie.items() if not (essentielles(g, n) >> (n - 1)) & 1)
        exist = sum(w for g, w in sortie.items() if essentielles(g, n) != tout)
        res.append((k, len(etats), len(sortie), Fraction(ess, total), Fraction(ign, total),
                    Fraction(exist, total), Fraction(n + 1, n + k + 1) ** 2))
        print(f"  exact n={n} j={k}: états {len(etats)}, fonctions de sortie {len(sortie)}, "
              f"mu(toutes ess.) = {float(res[-1][3]):.6f}, mu(x_n iness.) = {float(res[-1][4]):.6f}, "
              f"mu(existe iness.) = {float(res[-1][5]):.6f}, mu(x_n non lue) = {float(res[-1][6]):.6f}",
              flush=True)
        etats = suivant
    return res


def monte_carlo(n, j, S, graine=85):
    preparer(n)
    rng = random.Random(graine * 1000003 + n * 1009 + j)
    N = 1 << n
    F = (1 << N) - 1
    X = entrees(n)
    tout = (1 << n) - 1
    c_ess = c_exist = c_horscone = c_xn_cone = c_xn_ess = 0
    taille_cone = 0
    for _ in range(S):
        fils = [0, F] + X
        par = []
        for k in range(j):
            L = len(fils)
            a = rng.randrange(L)
            b = rng.randrange(L)
            op = rng.randrange(16)
            fils.append(porte(op, fils[a], fils[b], F))
            par.append((a, b))
        g = fils[-1]
        e = essentielles(g, n)
        if e == tout:
            c_ess += 1
        else:
            c_exist += 1
        if not (e >> (n - 1)) & 1:
            c_xn_ess += 1
        # cône de la sortie (sans évaluer les simplifications)
        vu = [False] * len(fils)
        pile = [len(fils) - 1]
        vu[len(fils) - 1] = True
        nb = 0
        while pile:
            v = pile.pop()
            if v >= n + 2:
                nb += 1
                for w in par[v - n - 2]:
                    if not vu[w]:
                        vu[w] = True
                        pile.append(w)
        taille_cone += nb
        lues = [vu[2 + i] for i in range(n)]
        if not all(lues):
            c_horscone += 1
        if not lues[n - 1]:
            c_xn_cone += 1
    return dict(n=n, j=j, S=S, toutes=c_ess / S, existe_iness=c_exist / S,
                existe_hors_cone=c_horscone / S, xn_hors_cone=c_xn_cone / S,
                xn_iness=c_xn_ess / S, cone_moyen=taille_cone / S)


if __name__ == "__main__":
    if sys.argv[1] == "exact":
        exact(int(sys.argv[2]), int(sys.argv[3]))
    else:
        n, j, S = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        print(monte_carlo(n, j, S))


# Variante non dégénérée mu'_j : la porte k lit deux fils DISTINCTS parmi
# x_1..x_n et les portes 1..k-1 (pas de constantes), et applique l'une des 10
# fonctions binaires qui dépendent de leurs deux arguments. Sortie : porte j.
OPS_ND = [op for op in range(16)
          if any(((op >> (2 * a + b)) & 1) != ((op >> (2 * (1 - a) + b)) & 1) for a in (0, 1) for b in (0, 1))
          and any(((op >> (2 * a + b)) & 1) != ((op >> (2 * a + 1 - b)) & 1) for a in (0, 1) for b in (0, 1))]
assert len(OPS_ND) == 10


def monte_carlo_nd(n, j, S, graine=850):
    preparer(n)
    rng = random.Random(graine * 1000003 + n * 1009 + j)
    N = 1 << n
    F = (1 << N) - 1
    X = entrees(n)
    tout = (1 << n) - 1
    c_ess = c_horscone = c_xn_cone = c_xn_ess = c_const = 0
    taille_cone = 0
    for _ in range(S):
        fils = list(X)
        par = []
        for k in range(j):
            L = len(fils)
            a = rng.randrange(L)
            b = rng.randrange(L - 1)
            if b >= a:
                b += 1
            op = OPS_ND[rng.randrange(10)]
            fils.append(porte(op, fils[a], fils[b], F))
            par.append((a, b))
        g = fils[-1]
        if g in (0, F):
            c_const += 1
        e = essentielles(g, n)
        c_ess += (e == tout)
        c_xn_ess += not (e >> (n - 1)) & 1
        vu = [False] * len(fils)
        pile = [len(fils) - 1]
        vu[-1] = True
        nb = 0
        while pile:
            v = pile.pop()
            if v >= n:
                nb += 1
                for w in par[v - n]:
                    if not vu[w]:
                        vu[w] = True
                        pile.append(w)
        taille_cone += nb
        lues = vu[:n]
        c_horscone += not all(lues)
        c_xn_cone += not lues[n - 1]
    return dict(n=n, j=j, S=S, toutes=c_ess / S, existe_iness=1 - c_ess / S, const=c_const / S,
                existe_hors_cone=c_horscone / S, xn_hors_cone=c_xn_cone / S,
                xn_iness=c_xn_ess / S, cone_moyen=taille_cone / S)
