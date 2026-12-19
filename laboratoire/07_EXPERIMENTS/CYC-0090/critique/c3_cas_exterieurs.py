"""CYC-0090, contradicteur, contrôle 3 : objets hors de la famille (clauses qui partagent des variables,
largeurs différentes partagées, a - delta, phases cubiques, indicatrices seules).

Parties :
 A. identités explicites, vérifiées point par point en exact, avec test d'élémentarité de chaque terme ;
 B. recherche exhaustive par prolongement pour deux clauses ternaires partageant UNE variable, de même signe :
    f(a,b,c,d,e) = C3(a,b,c) C3(c,d,e). Sur l'hyperplan H0 = {c = 0}, f = C2(a,b) C2(d,e). Dans une écriture
    à 3 termes, aucun terme n'est nul sur H0 (prop. 3.1) et les restrictions forment K1 ou K2 (prop. 3.2).
    On énumère, par force brute sur les termes de F_2^5, tous les termes T dont la restriction à H0 est
    proportionnelle à l'un des cinq termes de K1, K2, et l'on cherche les triplets dont la somme sur
    H1 = {c = 1} vaut f = 1.
 C. contractions à trois bits (évaluation, sommes pondérées par 1, -1, i, -i) et rang de la contraction
    (certificat par collisions, outils_c), pour minorer sans passer par la classification.
Coordonnées : bit 0 = a, 1 = b, 2 = c, 3 = d, 4 = e.
"""
import sys
import time
from fractions import Fraction
from itertools import combinations, product
from multiprocessing import Pool

from outils_c import termes_param, mod, ecritures_courtes, P2, exact, resout

sys.path.insert(0, "../redaction")
from elementaire import est_multiple_de_terme  # test du rédacteur, contrôlé par lui contre l'énumération


def bits(z, n):
    return [(z >> i) & 1 for i in range(n)]


def Cl(*xs):
    return 0 if not any(xs) else 1


# fonctions cibles (valeurs entières sur 2^n points)
def f_S1(z):      # (a v b v c)(c v d v e)
    a, b, c, d, e = bits(z, 5)
    return Cl(a, b, c) * Cl(c, d, e)


def f_S1op(z):    # (a v b v c)(~c v d v e)
    a, b, c, d, e = bits(z, 5)
    return Cl(a, b, c) * Cl(1 - c, d, e)


def f_S2(z):      # (a v b v c)(c v d), 4 variables
    a, b, c, d = bits(z, 4)
    return Cl(a, b, c) * Cl(c, d)


def f_S3(z):      # (a v b v c)(b v c v d), 4 variables
    a, b, c, d = bits(z, 4)
    return Cl(a, b, c) * Cl(b, c, d)


def f_S2op(z):    # (a v b v c)(~c v d)
    a, b, c, d = bits(z, 4)
    return Cl(a, b, c) * Cl(1 - c, d)


# ------------------------------------------------------------------ A. identités
def ind(cond, n):
    return [(Fraction(1), Fraction(0)) if cond(bits(z, n)) else (Fraction(0), Fraction(0)) for z in range(2 ** n)]


def phase(fn, n):
    return [(Fraction((-1) ** fn(bits(z, n))), Fraction(0)) for z in range(2 ** n)]


def combine(coefs, vecs):
    N = len(vecs[0])
    out = []
    for z in range(N):
        s = Fraction(0)
        for c, v in zip(coefs, vecs):
            s += c * v[z][0]
        out.append(s)
    return out


def partie_A():
    print("== A. identités explicites")
    un5 = lambda x: True
    # S2 : (a v b v c)(c v d) = C2(c,d) - 1[a=b=c=0, d=1]
    v1 = ind(lambda x: (x[2], x[3]) != (0, 0), 4)
    v2 = ind(lambda x: x == [0, 0, 0, 1], 4)
    v1b = ind(lambda x: True, 4)
    v1c = ind(lambda x: x[2] == 0 and x[3] == 0, 4)
    for nom, coefs, vecs, f in [
        ("S2 (a v b v c)(c v d) = 1 - 1[c=d=0] - 1[a=b=c=0,d=1]", [1, -1, -1], [v1b, v1c, v2], f_S2),
        ("S3 (a v b v c)(b v c v d) = 1 - 1[b=c=0] + 1[a=1,b=c=0,d=1]", [1, -1, 1],
         [ind(lambda x: True, 4), ind(lambda x: x[1] == 0 and x[2] == 0, 4),
          ind(lambda x: x[0] == 1 and x[1] == 0 and x[2] == 0 and x[3] == 1, 4)], f_S3),
        ("S1op (a v b v c)(~c v d v e) = 1 - 1[a=b=c=0] - 1[c=1,d=e=0]", [1, -1, -1],
         [ind(lambda x: True, 5), ind(lambda x: x[:3] == [0, 0, 0], 5), ind(lambda x: x[2] == 1 and x[3] == 0 and x[4] == 0, 5)], f_S1op),
        ("S2op (a v b v c)(~c v d) = 1 - 1[a=b=c=0] - 1[c=1,d=0]", [1, -1, -1],
         [ind(lambda x: True, 4), ind(lambda x: x[:3] == [0, 0, 0], 4), ind(lambda x: x[2] == 1 and x[3] == 0, 4)], f_S2op),
    ]:
        n = 4 if len(vecs[0]) == 16 else 5
        g = combine(coefs, vecs)
        egal = all(g[z] == f(z) for z in range(2 ** n))
        elem = all(est_multiple_de_terme(v) for v in vecs)
        print(f"{nom} : égalité sur {2 ** n} points : {egal} ; termes élémentaires : {elem}")
    # phase cubique autorisée : C3 (x) C3 = 1/2 - d(x)d + 1/2 w(x)w, w = (-1)^delta sur F_2^3
    def dl(x):
        return 1 if x == 0 else 0
    ok = True
    for z in range(64):
        x, y = z & 7, z >> 3
        val = Fraction(1, 2) - dl(x) * dl(y) + Fraction(1, 2) * (-1) ** (dl(x) + dl(y))
        ok &= val == Cl(x) * Cl(y)
    print(f"phases cubiques permises : C3 (x) C3 = 1/2 - d(x)d + 1/2 w(x)w, w = (-1)^delta : {ok}")
    # a - delta, k = 2 : (a - d)(x)(a - d) = (a^2 - a/2) 1(x)1 + (a/2) v(x)v + (1 - 2a) d(x)d, pour tout a
    ok = True
    for a in [Fraction(2), Fraction(-1), Fraction(1, 3), Fraction(1, 4), Fraction(7, 5)]:
        for z in range(16):
            x, y = z & 3, z >> 2
            vx, vy = (-1) ** dl(x), (-1) ** dl(y)
            val = (a * a - a / 2) + (a / 2) * vx * vy + (1 - 2 * a) * dl(x) * dl(y)
            ok &= val == (a - dl(x)) * (a - dl(y))
    print(f"(a - d)(x)(a - d) sur 2+2 bits = (a^2 - a/2) 1(x)1 + (a/2) v(x)v + (1-2a) d(x)d (5 valeurs de a) : {ok}")


# ------------------------------------------------------------------ B. prolongement
def partie_B():
    print("== B. deux clauses ternaires partageant une variable de même signe : recherche par prolongement")
    t0 = time.time()
    N = 32
    H0 = [z for z in range(N) if not (z >> 2) & 1]
    H1 = [z | 4 for z in H0]

    def vers4(z):  # point de H0 -> (x = (a,b), y = (d,e)) sur F_2^4 : bits a, b, d, e
        return (z & 3) | (((z >> 3) & 3) << 2)
    # les cinq fonctions de K1, K2 sur H0, en exposants (valeur i^e) et module
    def dl(u):
        return 1 if u == 0 else 0
    base = {
        "dd": [0 if (dl(vers4(z) & 3) and dl(vers4(z) >> 2)) else None for z in H0],
        "11": [0 for z in H0],
        "vv": [2 * ((dl(vers4(z) & 3) + dl(vers4(z) >> 2)) % 2) for z in H0],
        "v1": [2 * dl(vers4(z) & 3) for z in H0],
        "1v": [2 * dl(vers4(z) >> 2) for z in H0],
    }
    cibles = {tuple(v): k for k, v in base.items()}
    # force brute : tous les termes de F_2^5 (supports quelconques) ; on garde ceux dont la restriction
    # à H0 est un multiple d'une des cinq fonctions, et l'on note leurs valeurs sur H1 (exposants relatifs)
    prolong = {k: set() for k in base}
    T5 = None
    # termes de F_2^5 dont la restriction à H0 a un support égal au support de dd (le point 0) ou à H0 :
    # supports A avec A n H0 = {0} ou H0. On énumère tous les termes de F_2^5 par paramétrage, mais
    # seulement sur ces supports (les autres ne peuvent pas convenir), ce qui est exhaustif.
    from outils_c import affines
    quadd = lambda d: [(k,) for k in range(d)] + list(combinations(range(d), 2))
    nb = 0
    H0set = set(H0)
    for a0, bse in affines(5):
        S = set()
        pts = []
        d = len(bse)
        for u in range(2 ** d):
            x = a0
            for k in range(d):
                if (u >> k) & 1:
                    x ^= bse[k]
            pts.append(x)
        inter = {x for x in pts if x in H0set}
        if inter != {0} and inter != set(H0):
            continue
        qd = quadd(d)
        # masque des monômes actifs en chaque paramètre u : q(u) = parité de (qc & masque[u])
        masque = [sum(1 << j for j, m in enumerate(qd) if all((u >> k) & 1 for k in m)) for u in range(2 ** d)]
        for lc in range(2 ** d):
            lu = [bin(lc & u).count("1") & 1 for u in range(2 ** d)]
            for qc in range(2 ** len(qd)):
                nb += 1
                vals = [None] * N
                for u in range(2 ** d):
                    vals[pts[u]] = (lu[u] + 2 * (bin(qc & masque[u]).count("1") & 1)) % 4
                r = [vals[z] for z in H0]
                # proportionnel à une cible : même support, différence d'exposants constante
                for k, h in base.items():
                    if all((x is None) == (y is None) for x, y in zip(r, h)):
                        diffs = {(x - y) % 4 for x, y in zip(r, h) if x is not None}
                        if len(diffs) == 1:
                            s = diffs.pop()
                            prolong[k].add(tuple(None if vals[z] is None else (vals[z] - s) % 4 for z in H1))
    print(f"termes de F_2^5 examinés (supports A avec A n H0 = {{0}} ou H0) : {nb} ;"
          f" prolongements par fonction : { {k: len(v) for k, v in prolong.items()} } ; {time.time()-t0:.0f} s")
    # attendu par le calcul à la main : 1 + 16*4 = 65 pour dd, 1 + 2*32 = 65 pour les autres
    UG = [(1, 0), (0, 1), (-1, 0), (0, -1)]

    def vec(ext, coef):
        return tuple((coef * UG[e][0], coef * UG[e][1]) if e is not None else (Fraction(0), Fraction(0)) for e in ext)
    cible_H1 = tuple((Fraction(f_S1(z)), Fraction(0)) for z in H1)
    assert all(f_S1(z) == 1 for z in H1)
    assert all(f_S1(z) == Cl(vers4(z) & 3) * Cl(vers4(z) >> 2) for z in H0)
    trouves = 0
    for nomK, compo in [("K1", [("dd", Fraction(-1)), ("11", Fraction(1, 2)), ("vv", Fraction(1, 2))]),
                        ("K2", [("dd", Fraction(1)), ("v1", Fraction(1, 2)), ("1v", Fraction(1, 2))])]:
        E = [[vec(e, c) for e in prolong[k]] for k, c in compo]
        dico = {}
        for v3 in E[2]:
            dico.setdefault(v3, 0)
            dico[v3] += 1
        nbK = 0
        for v1 in E[0]:
            for v2 in E[1]:
                manque = tuple((t[0] - x[0] - y[0], t[1] - x[1] - y[1]) for t, x, y in zip(cible_H1, v1, v2))
                nbK += dico.get(manque, 0)
        print(f"type {nomK} : combinaisons {len(E[0])} x {len(E[1])} x {len(E[2])} ; écritures à 3 termes de f : {nbK}")
        trouves += nbK
    print(f"=> écritures à 3 termes de (a v b v c)(c v d v e) : {trouves} (sous les propositions 3.1 et 3.2)")


# ------------------------------------------------------------------ C. contractions à trois bits
POIDS = {"ev0": (1, 0, 0, 0), "ev1": (0, 0, 1, 0), "som": (1, 0, 1, 0), "som-": (1, 0, -1, 0),
         "som_i": (1, 0, 0, 1), "som_-i": (1, 0, 0, -1)}  # (w0re, w0im, w1re, w1im)


def contracte(fvals, n, garde, formes):
    """fvals : liste de (re, im) entiers ; garde : 3 variables gardées ; formes : dict var -> nom de poids."""
    out = [(0, 0)] * 8
    for z in range(2 ** n):
        b = bits(z, n)
        w = (1, 0)
        for v, nom in formes.items():
            p = POIDS[nom]
            wv = (p[0], p[1]) if b[v] == 0 else (p[2], p[3])
            w = (w[0] * wv[0] - w[1] * wv[1], w[0] * wv[1] + w[1] * wv[0])
        if w == (0, 0):
            continue
        u = sum(b[g] << k for k, g in enumerate(garde))
        fr, fi = fvals[z]
        out[u] = (out[u][0] + w[0] * fr - w[1] * fi, out[u][1] + w[0] * fi + w[1] * fr)
    return out


_T3 = _TM3 = None


def init3():
    global _T3, _TM3
    _T3 = termes_param(3)
    _TM3 = [mod(t) for t in _T3]


def rang_classe(g):
    """Rang exact si <= 3, sinon '>=4' (cible à coordonnées entières de Gauss, 8 points)."""
    norme2 = sum(a * a + b * b for a, b in g)
    assert norme2 * 8 ** 3 < P2, "borne de Hadamard dépassée"
    if all(x == (0, 0) for x in g):
        return 0
    gm = [(a + b * __import__("outils_c").I2) % P2 for a, b in g]
    r1, deux, trois = ecritures_courtes(gm, _TM3)
    if r1:
        return 1
    if deux:
        return 2
    if trois:
        return 3
    return ">=4"


def canon(g):
    """Classe à un scalaire (unité de Gauss) près, pour éviter les doublons."""
    best = None
    for u in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        h = tuple((a * u[0] - b * u[1], a * u[1] + b * u[0]) for a, b in g)
        if best is None or h < best:
            best = h
    return best


def partie_C(nproc):
    print("== C. contractions à trois bits (variables d'origine) et rang de la contraction")
    objets = [("S1 (a v b v c)(c v d v e)", f_S1, 5), ("S1op (a v b v c)(~c v d v e)", f_S1op, 5),
              ("S2 (a v b v c)(c v d)", f_S2, 4), ("S3 (a v b v c)(b v c v d)", f_S3, 4),
              ("S2op (a v b v c)(~c v d)", f_S2op, 4)]
    taches = {}
    for nom, f, n in objets:
        fv = [(f(z), 0) for z in range(2 ** n)]
        for garde in combinations(range(n), 3):
            autres = [v for v in range(n) if v not in garde]
            for choix in product(POIDS, repeat=len(autres)):
                g = contracte(fv, n, garde, dict(zip(autres, choix)))
                taches.setdefault(canon(g), set()).add(nom)
    liste = list(taches)
    print(f"contractions distinctes (à une unité près) : {len(liste)}", flush=True)
    with Pool(nproc, initializer=init3) as pool:
        rangs = pool.map(rang_classe, liste, chunksize=4)
    meilleur = {}
    for g, r in zip(liste, rangs):
        for nom in taches[g]:
            cle = 4 if r == ">=4" else r
            if cle > meilleur.get(nom, (-1, None))[0]:
                meilleur[nom] = (cle, g)
    for nom, (r, g) in meilleur.items():
        print(f"{nom} : meilleure minoration par contraction : {'>= 4' if r == 4 else r} ; témoin {[complex(a, b) for a, b in g]}")


# ------------------------------------------------------------------ D. famille a - delta (k = 3) par contraction
def partie_D(nproc):
    print("== D. (a - d) (x) (a - d) en largeur 3 : contraction (a - d)|V2 (x) (4a - 1, 4a) et son rang")
    vals = [("2", 2, 1), ("3", 3, 1), ("-1", -1, 1), ("1/2", 1, 2), ("1/3", 1, 3), ("1/4", 1, 4), ("3/4", 3, 4),
            ("-1/2", -1, 2), ("i", None, None), ("1+i", None, None)]
    liste = []
    for nom, p, q in vals:
        if p is None:
            a = (0, 1) if nom == "i" else (1, 1)
            # a - d sur V2 : a en x != 0, a - 1 en 0 ; facteur (4a - 1, 4a)
            amd = [(a[0] - 1, a[1]), a, a, a]
            fac = [(4 * a[0] - 1, 4 * a[1]), (4 * a[0], 4 * a[1])]
        else:
            # (p/q - d) * q : multiplier par q ne change pas le rang
            amd = [(p - q, 0), (p, 0), (p, 0), (p, 0)]
            fac = [(4 * p - q, 0), (4 * p, 0)]
        g = []
        for u in range(8):
            x, y = amd[u & 3], fac[u >> 2]
            g.append((x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0]))
        liste.append((nom, g))
    with Pool(nproc, initializer=init3) as pool:
        rangs = pool.map(rang_classe, [g for _, g in liste])
    for (nom, g), r in zip(liste, rangs):
        print(f"a = {nom} : contraction (à un facteur près) {[complex(a, b) for a, b in g]} ; rang {r}")


if __name__ == "__main__":
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    parties = sys.argv[1] if len(sys.argv) > 1 else "ABCD"
    t0 = time.time()
    if "A" in parties:
        partie_A()
    if "B" in parties:
        partie_B()
    if "C" in parties:
        partie_C(nproc)
    if "D" in parties:
        partie_D(nproc)
    print(f"durée totale {time.time()-t0:.0f} s")
