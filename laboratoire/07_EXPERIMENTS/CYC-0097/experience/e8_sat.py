# Relance : python3 -I -B e8_sat.py > sortie_e8.txt
# E8 : 3-SAT.  Circuits de P_F, Q_F, G_F contre les définitions brutes ; G_F = H (identité dans
# B[X], libre commutatif idempotent, et comme fonctions sur tous les points de B) <=> F insatisfaisable ;
# extraction par variable (v tests d'égalité) depuis des points distinguants.
# Cas dégénérés + 320 formules aléatoires (graine 333, r <= 6), six témoins et Z_max.
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from commun import temoins
from e4_circuit_H import circuit_H, evaluer

NEG = float("-inf")
PAR_SA = {}


class Ops:
    def __init__(self, nom, add, mul, zero, one, tirer):
        self.nom, self.add, self.mul, self.zero, self.one, self.tirer = nom, add, mul, zero, one, tirer


def ops_table(S):
    return Ops(S.nom, lambda x, y: S.A[x][y], lambda x, y: S.M[x][y], S.z, S.u,
               lambda rng: rng.randrange(S.k))


def zmax():
    return Ops("Zmax", max, lambda x, y: NEG if NEG in (x, y) else x + y, NEG, 0,
               lambda rng: rng.choice([NEG, -3, -2, -1, 0, 1, 2, 3]))


def occurrences(F):
    occ = []  # (variable, signe, clause)
    for c, cl in enumerate(F):
        for (x, s) in cl:
            occ.append((x, s, c))
    return occ


def brut(F, K, z):
    """P_F, Q_F, G_F, H par les définitions (sommes sur A_F, B_F, couples)."""
    occ = occurrences(F); r = len(occ)
    def u(a):
        v = K.one
        for i in range(r):
            v = K.mul(v, z[2 * i + a[i]])
        return v
    cube = list(product((0, 1), repeat=r))
    us = {a: u(a) for a in cube}
    def dans_A(a):
        return all(a[i] == a[j] for i in range(r) for j in range(r) if occ[i][0] == occ[j][0])
    def dans_B(b):
        return all(any(occ[i][2] == c and b[i] == (1 if occ[i][1] else 0) for i in range(r)) for c in range(len(F)))
    P = K.zero; Q = K.zero; H = K.zero
    for a in cube:
        if dans_A(a): P = K.add(P, us[a])
        if dans_B(a): Q = K.add(Q, us[a])
    for a in cube:
        for b in cube:
            if a != b:
                H = K.add(H, K.mul(us[a], us[b]))
    return P, Q, K.add(H, K.mul(P, Q)), H


def circ_PQ(F, K, z):
    occ = occurrences(F)
    vars_ = sorted({o[0] for o in occ})
    P = K.one
    for x in vars_:
        I = [i for i, o in enumerate(occ) if o[0] == x]
        p0 = K.one; p1 = K.one
        for i in I:
            p0 = K.mul(p0, z[2 * i]); p1 = K.mul(p1, z[2 * i + 1])
        P = K.mul(P, K.add(p0, p1))
    Q = K.one
    for c in range(len(F)):
        I = [i for i, o in enumerate(occ) if o[2] == c]
        s = K.zero
        for beta in product((0, 1), repeat=len(I)):
            if any(beta[t] == (1 if occ[i][1] else 0) for t, i in enumerate(I)):
                m = K.one
                for t, i in enumerate(I):
                    m = K.mul(m, z[2 * i + beta[t]])
                s = K.add(s, m)
        Q = K.mul(Q, s)
    return P, Q


def circ_H(K, z, r):
    G, out = circuit_H(r)
    return evaluer(G, out, z, K.add, K.mul, K.zero, K.one)


def satisfaisable(F):
    vs = sorted({x for cl in F for (x, s) in cl})
    for val in product((0, 1), repeat=len(vs)):
        d = dict(zip(vs, val))
        if all(any(d[x] == (1 if s else 0) for (x, s) in cl) for cl in F):
            return True
    return False


def extraire(F, K, z):
    """Fixe les variables une à une ; rend (affectation, nombre de tests)."""
    occ = occurrences(F); r = len(occ)
    h = circ_H(K, z, r)
    zc = list(z)
    tests = 0
    aff = {}
    for x in sorted({o[0] for o in occ}):
        I = [i for i, o in enumerate(occ) if o[0] == x]
        z0 = list(zc)
        for i in I:
            z0[2 * i + 1] = K.zero          # x = 0 : on éteint les rails 1
        P, Q = circ_PQ(F, K, z0)
        tests += 1
        if K.add(h, K.mul(P, Q)) != h:
            aff[x] = 0; zc = z0
        else:
            for i in I:
                zc[2 * i] = K.zero          # x = 1 : on éteint les rails 0
            aff[x] = 1
    P, Q = circ_PQ(F, K, zc)
    fin_ok = K.add(h, K.mul(P, Q)) != h
    return aff, tests, fin_ok


def verifie_aff(F, aff):
    return all(any(aff[x] == (1 if s else 0) for (x, s) in cl) for cl in F)


def libre_identite(F):
    """G_F = H dans B[X] ?"""
    r = len(occurrences(F)); nv = 2 * r
    def var(j):
        e = [0] * nv; e[j] = 1
        return frozenset([tuple(e)])
    K = Ops("B[X]", lambda x, y: x | y,
            lambda x, y: frozenset(tuple(p + q for p, q in zip(a, b)) for a in x for b in y),
            frozenset(), frozenset([tuple([0] * nv)]), None)
    z = [var(j) for j in range(nv)]
    P, Q = circ_PQ(F, K, z)
    H = circ_H(K, z, r)
    return K.add(H, K.mul(P, Q)) == H


degeneres = {
    "formule vide": [],
    "clause vide seule": [[]],
    "clause vide + (x1)": [[], [(1, True)]],
    "tautologie (x1 v -x1)": [[(1, True), (1, False)]],
    "variable répétée (x1 v x1 v -x2)": [[(1, True), (1, True), (2, False)]],
    "clauses répétées (x1 v -x2)(x1 v -x2)": [[(1, True), (2, False)], [(1, True), (2, False)]],
    "(x1)(-x1)": [[(1, True)], [(1, False)]],
    "(x1 v x1)(-x1 v -x1)": [[(1, True), (1, True)], [(1, False), (1, False)]],
    "tautologie + (-x1)(x1)": [[(1, True), (1, False)], [(1, False)], [(1, True)]],
}

def formule_aleatoire(rng):
    while True:
        v = rng.randint(1, 4)
        m = rng.randint(1, 4)
        F = []
        for _ in range(m):
            if rng.random() < 0.05:
                F.append([])
                continue
            k = rng.randint(1, 3)
            F.append([(rng.randint(1, v), rng.random() < 0.5) for _ in range(k)])
        if sum(len(c) for c in F) <= 6:
            return F


def traiter(nom, F, rng, journal):
    occ = occurrences(F); r = len(occ)
    sat = satisfaisable(F)
    nvar = len({o[0] for o in occ})
    stats = {"circ_ecarts": 0, "ident_ecart": 0, "extr": 0, "extr_ech": 0, "tests_ecart": 0}
    # identité formelle
    lib = libre_identite(F)
    if lib == sat:
        stats["ident_ecart"] += 1
    Ks = [ops_table(S) for S in temoins()] + [zmax()]
    for K in Ks:
        if K.nom == "B":
            pts = list(product((0, 1), repeat=2 * r))
        else:
            pts = [tuple(K.tirer(rng) for _ in range(2 * r)) for _ in range(25)]
            # points proches d'une affectation : rails « vrais » forts, bruit
            for _ in range(15):
                w = [rng.randint(0, 1) for _ in range(r)]
                z = []
                for i in range(r):
                    for c in (0, 1):
                        z.append(K.one if c == w[i] else (K.tirer(rng) if rng.random() < 0.3 else K.zero))
                pts.append(tuple(z))
        distingue_vu = False
        nb_ext = 0
        for z in pts:
            P, Q, G, H = brut(F, K, z)
            Pc, Qc = circ_PQ(F, K, z)
            Hc = circ_H(K, z, r)
            Gc = K.add(Hc, K.mul(Pc, Qc))
            if (P, Q, G, H) != (Pc, Qc, Gc, Hc):
                stats["circ_ecarts"] += 1
            if G != H:
                distingue_vu = True
                if not sat:
                    stats["ident_ecart"] += 1
                if K.nom == "B" or nb_ext < 20:
                    nb_ext += 1
                    aff, t, fin = extraire(F, K, z)
                    stats["extr"] += 1
                    PAR_SA[K.nom] = PAR_SA.get(K.nom, 0) + 1
                    if not (verifie_aff(F, aff) and fin):
                        stats["extr_ech"] += 1
                    if t != nvar:
                        stats["tests_ecart"] += 1
        if K.nom == "B" and sat and not distingue_vu:
            stats["ident_ecart"] += 1   # satisfaisable mais G_F = H sur tous les points de B
    journal.append((nom, r, nvar, sat, lib, stats))
    return stats


t0 = time.time()
rng = random.Random(333)
journal = []
tot = {"circ_ecarts": 0, "ident_ecart": 0, "extr": 0, "extr_ech": 0, "tests_ecart": 0}
for nom, F in degeneres.items():
    s = traiter(nom, F, rng, journal)
    for k in tot: tot[k] += s[k]
for nom, r, nvar, sat, lib, st in journal:
    print("%-42s r=%d v=%d satisfaisable=%s G_F=H dans B[X]=%s %s" % (nom, r, nvar, sat, lib, st))
nsat = 0
for it in range(320):
    F = formule_aleatoire(rng)
    s = traiter("aléatoire %d" % it, F, rng, journal)
    nsat += satisfaisable(F)
    for k in tot: tot[k] += s[k]
print("formules : %d dégénérées + 320 aléatoires (%d satisfaisables)" % (len(degeneres), nsat))
print("totaux :", tot)
print("extractions par semi-anneau :", PAR_SA)
print("durée %.1f s" % (time.time() - t0))
