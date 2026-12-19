"""CYC-0090 · Contrôles de l'auditeur (phase 8).

Code écrit par l'auditeur, sans importer ni recopier le code des explorateurs, du
rédacteur, du contradicteur ou de l'expérimentateur. Python, bibliothèque standard.

Arithmétique : entiers de Gauss représentés par des couples d'entiers Python
(re, im). Aucune réduction modulo un premier, aucun flottant, aucune symétrie.

Contenu :
  1. Énumération des termes élémentaires de F_2^n (n = 1, 2, 3) d'après la
     définition de l'énoncé : A affine (parties non vides stables par x+y+z),
     ℓ linéaire lue comme entier, q de degré <= 2 ; valeur i^ℓ (-1)^q sur A.
  2. Lemme 1.6 à trois bits, version complexe : (-1)^δ0 n'est proportionnelle à
     aucun des 1 080 termes.
  3. Recherche exhaustive « écriture à au plus r termes », r <= 3, sur F_2^3,
     par quotient exact par span(f, g1) (méthode décrite dans le rapport d'audit).
  4. Cibles : contractions calculées ici à partir des fonctions d'origine.
  5. Témoins positifs : C2 ⊗ (1, 2), C2 ⊗ (3, -1), écritures plantées à
     coefficients entiers de Gauss (critère strict : le triplet planté lui-même).
  6. Identités des paires à variables partagées (O2) et inclusion-exclusion de E1,
     sur toutes les valeurs, avec test « indicatrice de sous-espace affine ».
  7. Valeurs du tableau des rôles (section 3.3) et identités 𝒦1, 𝒦2.

Usage : python3 -B audit_controles.py > sortie_audit.txt
"""

import itertools
import random
import sys
import time
from math import gcd

# ---------------------------------------------------------------- Gauss

UN = (1, 0)
ZERO = (0, 0)
PUIS_I = [(1, 0), (0, 1), (-1, 0), (0, -1)]  # i^0, i^1, i^2, i^3


def gmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def gsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def gconj(a):
    return (a[0], -a[1])


def gnul(a):
    return a[0] == 0 and a[1] == 0


def vecteur_canonique(v):
    """Représentant exact de la droite engendrée par v (v non nul, dans Z[i]^N).

    On multiplie par le conjugué de la première coordonnée non nulle (qui devient
    un entier > 0), puis on divise par le pgcd positif de toutes les parties.
    Si u = c v avec c dans Q(i)*, les deux résultats coïncident.
    """
    k = next(j for j, z in enumerate(v) if not gnul(z))
    c = gconj(v[k])
    w = [gmul(z, c) for z in v]
    d = 0
    for z in w:
        d = gcd(d, abs(z[0]))
        d = gcd(d, abs(z[1]))
    return tuple((z[0] // d, z[1] // d) for z in w)


# ---------------------------------------------------------- énumération

def bits(x, n):
    return [(x >> j) & 1 for j in range(n)]


def sous_espaces_affines(n):
    N = 1 << n
    res = []
    for masque in range(1, 1 << N):
        pts = [x for x in range(N) if (masque >> x) & 1]
        s = set(pts)
        if all((a ^ b ^ c) in s for a in pts for b in pts for c in pts):
            res.append(frozenset(pts))
    return res


def monomes_deg2(n):
    """Monômes de degré <= 2 : (), (i,), (i, j) avec i < j."""
    mons = [()]
    mons += [(i,) for i in range(n)]
    mons += [(i, j) for i in range(n) for j in range(i + 1, n)]
    return mons


def enumerer_termes(n):
    """Termes à un scalaire près : tuple de longueur 2^n, None hors de A,
    sinon exposant e de i^e, normalisé à 0 au plus petit point de A."""
    N = 1 << n
    As = sous_espaces_affines(n)
    mons = monomes_deg2(n)
    termes = set()
    triplets = 0
    for A in As:
        amin = min(A)
        for lmasque in range(1 << n):
            for qmasque in range(1 << len(mons)):
                triplets += 1
                val = [None] * N
                for x in A:
                    b = bits(x, n)
                    l = sum(b[j] for j in range(n) if (lmasque >> j) & 1) % 2
                    q = 0
                    for t, m in enumerate(mons):
                        if (qmasque >> t) & 1:
                            prod = 1
                            for j in m:
                                prod &= b[j]
                            q ^= prod
                    val[x] = (l + 2 * q) % 4
                e0 = val[amin]
                termes.add(tuple(None if e is None else (e - e0) % 4 for e in val))
    return len(As), triplets, sorted(termes, key=lambda t: tuple(-1 if e is None else e for e in t))


def terme_en_vecteur(t):
    return tuple(ZERO if e is None else PUIS_I[e] for e in t)


# ------------------------------------------------------ recherche exacte

def mineur2(f, g, p, q):
    return gsub(gmul(f[p], g[q]), gmul(f[q], g[p]))


def recherche(f, T, rmax=3, garder_toutes=True):
    """Écritures exactes de f à au plus rmax <= 3 termes parmi les vecteurs T
    (deux à deux non proportionnels). Rend (r_min, liste des écritures au
    niveau r_min, compteurs). Une écriture est un ensemble d'indices."""
    N = len(f)
    cf = vecteur_canonique(f)
    cles = [vecteur_canonique(t) for t in T]
    # r = 1
    un = [frozenset([i]) for i, c in enumerate(cles) if c == cf]
    if un:
        return 1, un, {}
    compteurs = {"r2": 0, "candidats": 0, "relations": 0, "ecritures3": 0}
    deux = set()
    trois = set()
    for a, g1 in enumerate(T):
        # pivots p, q avec D = det [[f_p, f_q], [g1_p, g1_q]] non nul
        D = None
        for p in range(N):
            for q in range(p + 1, N):
                m = mineur2(f, g1, p, q)
                if not gnul(m):
                    D, P, Q = m, p, q
                    break
            if D is not None:
                break
        assert D is not None, "f et g1 proportionnels : exclu par r = 1"
        # Q_a(g)_x = det [[f_P, f_Q, f_x], [g1_P, g1_Q, g1_x], [g_P, g_Q, g_x]]
        #          = g_P * U_x - g_Q * V_x + g_x * D
        U = [gsub(gmul(f[Q], g1[x]), gmul(f[x], g1[Q])) for x in range(N)]
        V = [gsub(gmul(f[P], g1[x]), gmul(f[x], g1[P])) for x in range(N)]
        groupes = {}
        for b in range(a + 1, len(T)):
            g = T[b]
            img = tuple(gadd(gsub(gmul(g[P], U[x]), gmul(g[Q], V[x])), gmul(g[x], D))
                        for x in range(N))
            if all(gnul(z) for z in img):
                # g ∈ span(f, g1), g non proportionnel à g1 : f ∈ span(g1, g)
                deux.add(frozenset([a, b]))
                continue
            groupes.setdefault(vecteur_canonique(img), []).append((b, img))
        if rmax < 3:
            continue
        for membres in groupes.values():
            if len(membres) < 2:
                continue
            for (b, ib), (c, ic) in itertools.combinations(membres, 2):
                compteurs["candidats"] += 1
                # Q(t_c) = mu Q(t_b) ; h = ib_k t_c - ic_k t_b est dans span(f, g1)
                k = next(j for j in range(N) if not gnul(ib[j]))
                h = [gsub(gmul(ib[k], T[c][x]), gmul(ic[k], T[b][x])) for x in range(N)]
                # h = alpha f + beta g1 ; Cramer sur (P, Q) : alpha D = h_P g1_Q - h_Q g1_P
                alphaD = gsub(gmul(h[P], g1[Q]), gmul(h[Q], g1[P]))
                if gnul(alphaD):
                    compteurs["relations"] += 1
                else:
                    trois.add(frozenset([a, b, c]))
    compteurs["r2"] = len(deux)
    compteurs["ecritures3"] = len(trois)
    if deux:
        return 2, sorted(deux, key=sorted), compteurs
    if trois:
        return 3, sorted(trois, key=sorted), compteurs
    return None, [], compteurs


# ------------------------------------------------ résolution exacte (Q(i))

from fractions import Fraction as Fr


def qdiv(a, b):
    # a / b dans Q(i), a et b couples de Fractions
    den = b[0] * b[0] + b[1] * b[1]
    num = (a[0] * b[0] + a[1] * b[1], a[1] * b[0] - a[0] * b[1])
    return (num[0] / den, num[1] / den)


def qmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qsub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def resoudre(f, gs):
    """Coefficients c avec f = Σ c_j g_j, élimination de Gauss exacte sur Q(i).
    Rend None si f n'est pas dans le span ou si les g_j sont liés."""
    N = len(f)
    r = len(gs)
    # système N × r, inconnues c_j
    M = [[(Fr(gs[j][x][0]), Fr(gs[j][x][1])) for j in range(r)] + [(Fr(f[x][0]), Fr(f[x][1]))]
         for x in range(N)]
    lig = 0
    piv = []
    for col in range(r):
        sel = next((i for i in range(lig, N) if M[i][col] != (0, 0)), None)
        if sel is None:
            return None  # g liés
        M[lig], M[sel] = M[sel], M[lig]
        for i in range(N):
            if i != lig and M[i][col] != (0, 0):
                fac = qdiv(M[i][col], M[lig][col])
                M[i] = [qsub(M[i][k], qmul(fac, M[lig][k])) for k in range(r + 1)]
        piv.append(lig)
        lig += 1
    for i in range(lig, N):
        if M[i][r] != (0, 0):
            return None
    return [qdiv(M[piv[j]][r], M[piv[j]][j]) for j in range(r)]


def verifier(f, gs, cs):
    for x in range(len(f)):
        s = (Fr(0), Fr(0))
        for g, c in zip(gs, cs):
            s = (s[0] + qmul(c, (Fr(g[x][0]), Fr(g[x][1])))[0],
                 s[1] + qmul(c, (Fr(g[x][0]), Fr(g[x][1])))[1])
        if s != (Fr(f[x][0]), Fr(f[x][1])):
            return False
    return True


# ------------------------------------------------------------- fonctions

def C(*xs):
    return 0 if not any(xs) else 1


def delta(*xs):
    return 1 if not any(xs) else 0


def ent(z):
    return (z, 0) if isinstance(z, int) else z


def contraction(fonction, nvar, garde, poids):
    """Contraction : variables gardées (liste d'indices, dans l'ordre des bits du
    point de sortie), les autres reçoivent un poids (w0, w1) en Gauss :
    Σ_{autres} Π w_{x_j} f(x). Évaluation = (1, 0) ; somme = (1, 1) ; i^x = (1, i)."""
    autres = [j for j in range(nvar) if j not in garde]
    sortie = []
    for u in range(1 << len(garde)):
        tot = ZERO
        for v in range(1 << len(autres)):
            x = [0] * nvar
            for k, j in enumerate(garde):
                x[j] = (u >> k) & 1
            for k, j in enumerate(autres):
                x[j] = (v >> k) & 1
            w = UN
            for j in autres:
                w = gmul(w, ent(poids[j][x[j]]))
            tot = gadd(tot, gmul(w, ent(fonction(*x))))
        sortie.append(tot)
    return tuple(sortie)


I = (0, 1)


def affiche(v):
    out = []
    for z in v:
        if z[1] == 0:
            out.append(str(z[0]))
        elif z[0] == 0:
            out.append(f"{z[1]}i")
        else:
            out.append(f"{z[0]}{'+' if z[1] > 0 else '-'}{abs(z[1])}i")
    return "(" + ", ".join(out) + ")"


def est_affine(pts):
    s = set(pts)
    return bool(s) and all((a ^ b ^ c) in s for a in s for b in s for c in s)


# ------------------------------------------------------------------ main

def main():
    t0 = time.time()
    print("CYC-0090 · contrôles de l'auditeur ·", sys.version.split()[0])
    print()

    # 1. énumération
    print("== 1. Énumération des termes d'après la définition ==")
    T3 = None
    for n in (1, 2, 3):
        nA, ntrip, termes = enumerer_termes(n)
        reels = sum(1 for t in termes if all(e is None or e % 2 == 0 for e in t))
        print(f"n = {n} : sous-espaces affines {nA}, triplets (A, ℓ, q) {ntrip}, "
              f"termes distincts {len(termes)}, dont à valeurs réelles {reels}")
        if n == 3:
            T3 = termes
    V3 = [terme_en_vecteur(t) for t in T3]
    assert len(set(vecteur_canonique(v) for v in V3)) == len(V3), "termes proportionnels en double"
    print("deux à deux non proportionnels : oui")
    print()

    # 2. lemme 1.6, complexe, k = 3
    print("== 2. Lemme 1.6 à trois bits (version complexe) ==")
    w = tuple(ent(1 - 2 * delta(*bits(x, 3))) for x in range(8))
    cw = vecteur_canonique(w)
    prop = sum(1 for v in V3 if vecteur_canonique(v) == cw)
    print(f"(-1)^δ0 = {affiche(w)} ; termes proportionnels parmi 1 080 : {prop}")
    print()

    # 3-4. cibles
    print("== 3. Certificats sur les 1 080 termes (sans symétrie, exact) ==")
    # Ψ : C2 ⊗ C3 sur (x1, x2, y1, y2, y3) ; garder x1, x2, y1 ; sommer y2, y3
    psi = contraction(lambda x1, x2, y1, y2, y3: C(x1, x2) * C(y1, y2, y3), 5, [0, 1, 2],
                      {3: (1, 1), 4: (1, 1)})
    # même Ψ depuis C3 ⊗ C3 : x3 évalué en 0
    psi_bis = contraction(lambda x1, x2, x3, y1, y2, y3: C(x1, x2, x3) * C(y1, y2, y3), 6,
                          [0, 1, 3], {2: (1, 0), 4: (1, 1), 5: (1, 1)})
    # φ^{⊗3} : C2^{⊗3} sur (x1, x2, y1, y2, z1, z2) ; sommer x2, y2, z2
    phi3 = contraction(lambda x1, x2, y1, y2, z1, z2: C(x1, x2) * C(y1, y2) * C(z1, z2), 6,
                       [0, 2, 4], {1: (1, 1), 3: (1, 1), 5: (1, 1)})
    # E1 : (a∨b∨c)(c∨d∨e) sur (a, b, c, d, e) ; garder a, c, d ; sommer b ; e avec (1, i)
    e1g = contraction(lambda a, b, c, d, e: C(a, b, c) * C(c, d, e), 5, [0, 2, 3],
                      {1: (1, 1), 4: (1, I)})
    print(f"Ψ (depuis C2⊗C3) = {affiche(psi)} ; depuis C3⊗C3 avec x3 = 0 : {affiche(psi_bis)} ; égaux : {psi == psi_bis}")
    print(f"φ^⊗3 = {affiche(phi3)}")
    print(f"contraction de E1 (somme sur b, poids (1, i) sur e), sur (a, c, d) = {affiche(e1g)}")
    for nom, f in (("Ψ = C2 ⊗ (3, 4)", psi), ("φ^⊗3", phi3), ("contraction de E1", e1g)):
        t = time.time()
        r, ecr, cpt = recherche(f, V3, 3)
        print(f"  {nom} : plus petite écriture trouvée à r <= 3 : {r} ; écritures : {len(ecr)} ; "
              f"compteurs {cpt} ; {time.time() - t:.1f} s")
    print()

    print("== 4. Paires à variables partagées : minorations R >= 3 par contraction ==")
    cibles2 = {
        "S1op (a∨b∨c)(¬c∨d∨e), d = 0, poids (1, i) sur e":
            contraction(lambda a, b, c, d, e: C(a, b, c) * C(1 - c, d, e), 5, [0, 1, 2],
                        {3: (1, 0), 4: (1, I)}),
        "S2 (a∨b∨c)(c∨d), somme sur d":
            contraction(lambda a, b, c, d: C(a, b, c) * C(c, d), 4, [0, 1, 2], {3: (1, 1)}),
        "S2op (a∨b∨c)(¬c∨d), poids (1, i) sur d":
            contraction(lambda a, b, c, d: C(a, b, c) * C(1 - c, d), 4, [0, 1, 2], {3: (1, I)}),
        "S3 (a∨b∨c)(b∨c∨d), somme sur d":
            contraction(lambda a, b, c, d: C(a, b, c) * C(b, c, d), 4, [0, 1, 2], {3: (1, 1)}),
    }
    for nom, f in cibles2.items():
        r, ecr, cpt = recherche(f, V3, 2)
        print(f"  {nom} : {affiche(f)} ; écriture à <= 2 termes : {'aucune' if r is None else r}")
    print()

    print("== 5. Témoins positifs (même code) ==")
    for nom, f in (("C2 ⊗ (1, 2)", tuple(ent(C(x & 1, (x >> 1) & 1) * (2 if x >> 2 else 1)) for x in range(8))),
                   ("C2 ⊗ (3, -1)", tuple(ent(C(x & 1, (x >> 1) & 1) * (-1 if x >> 2 else 3)) for x in range(8)))):
        r, ecr, cpt = recherche(f, V3, 3)
        ok = all(verifier(f, [V3[i] for i in sorted(e)], resoudre(f, [V3[i] for i in sorted(e)])) for e in ecr)
        print(f"  {nom} = {affiche(f)} : r = {r}, {len(ecr)} écriture(s), revérifiées en exact : {ok}")
    rng = random.Random(20261208)
    coefs = [(a, b) for a in range(-3, 4) for b in range(-3, 4) if (a, b) != (0, 0)]
    retrouves = 0
    essais = 0
    while essais < 6:
        idx = sorted(rng.sample(range(len(V3)), 3))
        cs = [rng.choice(coefs) for _ in range(3)]
        f = tuple(gadd(gadd(gmul(cs[0], V3[idx[0]][x]), gmul(cs[1], V3[idx[1]][x])),
                       gmul(cs[2], V3[idx[2]][x])) for x in range(8))
        if all(gnul(z) for z in f):
            continue
        r, ecr, cpt = recherche(f, V3, 3)
        if r != 3:
            print(f"  planté {idx} : écriture plus courte (r = {r}), témoin écarté")
            continue
        essais += 1
        trouve = frozenset(idx) in set(ecr)
        retrouves += trouve
        print(f"  planté {idx}, coefficients {cs} : triplet planté retrouvé : {trouve} "
              f"(parmi {len(ecr)} écriture(s) à 3 termes)")
    print(f"  bilan : {retrouves} / 6 triplets plantés retrouvés au critère strict")
    print()

    print("== 6. Identités des paires à variables partagées (O2) et de E1 ==")

    def ind(cond, nv):
        return [x for x in range(1 << nv) if cond(*bits(x, nv))]

    cas = [
        ("S1op", 5, lambda a, b, c, d, e: C(a, b, c) * C(1 - c, d, e),
         [(1, ind(lambda a, b, c, d, e: True, 5)),
          (-1, ind(lambda a, b, c, d, e: a == b == c == 0, 5)),
          (-1, ind(lambda a, b, c, d, e: c == 1 and d == e == 0, 5))]),
        ("S2", 4, lambda a, b, c, d: C(a, b, c) * C(c, d),
         [(1, ind(lambda a, b, c, d: True, 4)),
          (-1, ind(lambda a, b, c, d: c == d == 0, 4)),
          (-1, ind(lambda a, b, c, d: a == b == c == 0 and d == 1, 4))]),
        ("S2op", 4, lambda a, b, c, d: C(a, b, c) * C(1 - c, d),
         [(1, ind(lambda a, b, c, d: True, 4)),
          (-1, ind(lambda a, b, c, d: a == b == c == 0, 4)),
          (-1, ind(lambda a, b, c, d: c == 1 and d == 0, 4))]),
        ("S3", 4, lambda a, b, c, d: C(a, b, c) * C(b, c, d),
         [(1, ind(lambda a, b, c, d: True, 4)),
          (-1, ind(lambda a, b, c, d: b == c == 0, 4)),
          (1, ind(lambda a, b, c, d: a == 1 and b == c == 0 and d == 1, 4))]),
        ("E1 (inclusion-exclusion)", 5, lambda a, b, c, d, e: C(a, b, c) * C(c, d, e),
         [(1, ind(lambda a, b, c, d, e: True, 5)),
          (-1, ind(lambda a, b, c, d, e: a == b == c == 0, 5)),
          (-1, ind(lambda a, b, c, d, e: c == d == e == 0, 5)),
          (1, ind(lambda a, b, c, d, e: a == b == c == d == e == 0, 5))]),
    ]
    for nom, nv, f, termes in cas:
        ok = all(f(*bits(x, nv)) == sum(c for c, S in termes if x in S) for x in range(1 << nv))
        aff = all(est_affine(S) for _, S in termes)
        print(f"  {nom} : {1 << nv} points, identité : {ok} ; {len(termes)} termes, "
              f"tous indicatrices de sous-espaces affines : {aff} ; tailles {[len(S) for _, S in termes]}")
    print()

    print("== 7. 𝒦1, 𝒦2 et tableau des rôles (section 3.3) ==")
    d2 = lambda x: delta(x & 1, x >> 1)
    v2 = lambda x: 1 - 2 * d2(x)
    F = lambda x, y: C(x & 1, x >> 1) * C(y & 1, y >> 1)
    K1 = [("-δ⊗δ", lambda x, y: Fr(-d2(x) * d2(y))), ("½·1⊗1", lambda x, y: Fr(1, 2)),
          ("½·v⊗v", lambda x, y: Fr(v2(x) * v2(y), 2))]
    K2 = [("δ⊗δ", lambda x, y: Fr(d2(x) * d2(y))), ("½·v⊗1", lambda x, y: Fr(v2(x), 2)),
          ("½·1⊗v", lambda x, y: Fr(v2(y), 2))]
    for nomK, K in (("𝒦1", K1), ("𝒦2", K2)):
        ok = all(sum(t(x, y) for _, t in K) == F(x, y) for x in range(4) for y in range(4))
        print(f"  {nomK} somme à F sur les 16 points : {ok}")
        for nomt, t in K:
            tranche = [t(0, y) for y in range(4)]
            print(f"    {nomt} : (0,0) -> {t(0, 0)} ; (x0,0) -> {[str(t(x, 0)) for x in (1, 2, 3)]} ; "
                  f"intérieur -> {sorted(set(str(t(x, y)) for x in (1, 2, 3) for y in (1, 2, 3)))} ; "
                  f"tranche x = 0 -> {[str(z) for z in tranche]}")
    print()
    print(f"durée totale : {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
