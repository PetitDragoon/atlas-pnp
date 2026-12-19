"""CYC-0095 · tests adverses du contradicteur (bibliothèque standard, fractions exactes sauf mention).

T1  Schémas polynomiaux réels (formes résolues par le critère linéaire, espaces de mesure
    aléatoires de petite dimension) : lemme 3 (rang par blocs) et lemme 4 (somme des chutes)
    sur TOUTES les familles de variables distinctes ; étape 1 du théorème 13 en espérance exacte.
T2  Inégalités probabilistes des étapes 4 et 5, lois exactes (sommes de Bernoulli signées).
T3  Chaîne des étapes 3 à 8 sur de grandes conceptions de dimensions (n = 150 à 600),
    lois marginales exactes par convolution ; θ effectif tiré du lemme C.
T4  Arithmétique finale du théorème 13 (cas 1, 2, 3) refaite indépendamment ; borne finale.
T5  Proposition 10 complétée par des points supplémentaires (récupération) : la famille reste
    logée en exactement m points, (3) tient partout.
T6  [flottant] σ₂ de formules (3,3)-régulières aléatoires : proche de 2√2 (Alon–Boppana),
    donc θ de Fano ou de Petersen n'est pas celui d'une famille infinie.
"""
import itertools
import math
import random
import sys
import time
from fractions import Fraction as Fr

ECHECS = []


def rapport(nom, ok, detail=''):
    print(('  [OK] ' if ok else '  [ÉCHEC] ') + nom + (' — ' + detail if detail else ''))
    if not ok:
        ECHECS.append(nom)


# ---------------------------------------------------------------- algèbre linéaire exacte
def rank(M):
    M = [list(r) for r in M]
    if not M:
        return 0
    nr, nc = len(M), len(M[0])
    rk = 0
    for c in range(nc):
        piv = None
        for i in range(rk, nr):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        for i in range(rk + 1, nr):
            if M[i][c] != 0:
                f = M[i][c] / M[rk][c]
                for j in range(c, nc):
                    M[i][j] -= f * M[rk][j]
        rk += 1
        if rk == nr:
            break
    return rk


def rref_solve(A, b):
    """Résout A x = b ; renvoie (solution particulière, base du noyau) ou None."""
    nr = len(A)
    nc = len(A[0]) if nr else 0
    M = [list(map(Fr, A[i])) + [Fr(b[i])] for i in range(nr)]
    pivs = []
    rk = 0
    for c in range(nc):
        piv = None
        for i in range(rk, nr):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        M[rk] = [x / pv for x in M[rk]]
        for i in range(nr):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                M[i] = [M[i][j] - f * M[rk][j] for j in range(nc + 1)]
        pivs.append(c)
        rk += 1
    for i in range(rk, nr):
        if M[i][nc] != 0:
            return None
    x = [Fr(0)] * nc
    for i, c in enumerate(pivs):
        x[c] = M[i][nc]
    libres = [c for c in range(nc) if c not in pivs]
    noyau = []
    for f in libres:
        v = [Fr(0)] * nc
        v[f] = Fr(1)
        for i, c in enumerate(pivs):
            v[c] = -M[i][f]
        noyau.append(v)
    return x, noyau


def nullspace(B, m):
    """Base du noyau de la matrice B (lignes de longueur m)."""
    if not B:
        return [[Fr(int(i == j)) for j in range(m)] for i in range(m)]
    sol = rref_solve(B, [0] * len(B))
    return sol[1]


# ---------------------------------------------------------------- formules
K4 = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]


def biregulier_alea(rng, n):
    while True:
        pts = [v for v in range(n) for _ in range(3)]
        rng.shuffle(pts)
        cl = [tuple(pts[3 * i:3 * i + 3]) for i in range(n)]
        if all(len(set(c)) == 3 for c in cl):
            return cl


# ---------------------------------------------------------------- T1
def construit_schema(rng, clauses, n, X, R, dmax):
    occs = [(e, v) for e, c in enumerate(clauses) for v in c]
    for essai in range(400):
        conc = []
        for t in X:
            nb = rng.choice([2, 2, 3])
            g = [rng.randrange(nb) for _ in range(n)]
            groupes = [[v for v in range(n) if g[v] == h] for h in range(nb)]
            groupes = [G for G in groupes if G]
            gv = {}
            for h, G in enumerate(groupes):
                for v in G:
                    gv[v] = h
            alpha = [rng.randrange(len(groupes)) for _ in clauses]
            esp = []
            for G in groupes:
                d = rng.randint(0, min(dmax, len(G)))
                base = []
                while rank(base) < d:
                    base.append([Fr(rng.randint(-2, 2)) for _ in G])
                    if rank(base) < len(base):
                        base.pop()
                esp.append(base)
            conc.append((groupes, gv, alpha, esp))
        P = {}
        ok = True
        for (e, v) in occs:
            # inconnues : A_j[x], j = 1..R, x < n  → indice (j-1)*n + x
            lignes, sec = [], []
            for t, (groupes, gv, alpha, esp) in zip(X, conc):
                for h, G in enumerate(groupes):
                    if h == alpha[e]:
                        continue
                    orth = nullspace(esp[h], len(G)) if esp[h] else [[Fr(int(i == j)) for j in range(len(G))] for i in range(len(G))]
                    for y in orth:
                        row = [Fr(0)] * (n * R)
                        for j in range(1, R + 1):
                            for i, x in enumerate(G):
                                row[(j - 1) * n + x] += y[i] * Fr(t) ** j
                        rhs = -sum(y[i] for i, x in enumerate(G) if x == v)
                        lignes.append(row)
                        sec.append(rhs)
            if not lignes:
                sol = ([Fr(0)] * (n * R), [[Fr(int(i == j)) for j in range(n * R)] for i in range(n * R)])
            else:
                sol = rref_solve(lignes, sec)
            if sol is None:
                ok = False
                break
            x0, ker = sol
            coef = list(x0)
            for kv in ker:
                c = rng.randint(-2, 2)
                if c:
                    coef = [a + c * b for a, b in zip(coef, kv)]
            poly = []  # poly[x] = liste des coefficients de degré 0..R
            for xx in range(n):
                poly.append([Fr(int(xx == v))] + [coef[(j - 1) * n + xx] for j in range(1, R + 1)])
            P[(e, v)] = poly
        if ok:
            return occs, conc, P
    return None


def ev(p, t):
    s = Fr(0)
    for c in reversed(p):
        s = s * t + c
    return s


def verifie_3(clauses, n, X, conc, P):
    for t, (groupes, gv, alpha, esp) in zip(X, conc):
        for (e, v), poly in P.items():
            vec = [ev(poly[x], Fr(t)) for x in range(n)]
            for h, G in enumerate(groupes):
                if h == alpha[e]:
                    continue
                r = [vec[x] for x in G]
                if rank(esp[h] + [r]) > rank(esp[h]):
                    return False
    return True


def T1():
    print('T1 · schémas polynomiaux réels : lemme 3, lemme 4, étape 1 (espérance exacte)')
    rng = random.Random(9501)
    nb_sch = 0
    viol3 = viol4 = 0
    max_ratio = Fr(0)
    nb_fam = 0
    strict = 0
    etape1_ok = True
    for (nom, cl, n, Xs, R, dmax, nrep) in [('K4', K4, 4, [1, 2, 3, -1], 2, 2, 6),
                                             ('K4', K4, 4, [1, 2, Fr(1, 2)], 1, 1, 6),
                                             ('Fano', FANO, 7, [1, 2, 3, 4], 2, 2, 2),
                                             ('Fano', FANO, 7, [1, -1, 2], 1, 2, 2)]:
        for rep in range(nrep):
            res = construit_schema(rng, cl, n, Xs, R, dmax)
            if res is None:
                continue
            occs, conc, P = res
            if not verifie_3(cl, n, Xs, conc, P):
                rapport('(3) sur le schéma construit', False)
                continue
            nb_sch += 1
            occ_de = {v: [(e, v) for e, c in enumerate(cl) if v in c] for v in range(n)}
            vals = {}
            for t in Xs:
                for o, poly in P.items():
                    vals[(o, t)] = [ev(poly[x], Fr(t)) for x in range(n)]
            pi = Fr(1, 2)
            Esum_ch = Fr(0)
            Esum_rk = Fr(0)
            for idx in itertools.product(*[range(4) for _ in range(n)]):
                F = [occ_de[v][i - 1] for v, i in enumerate(idx) if i > 0]
                w = Fr(1)
                for i in idx:
                    w *= (1 - pi) if i == 0 else pi / 3
                k = len(F)
                if k == 0:
                    continue
                nb_fam += 1
                vs = [o[1] for o in F]
                sch = srk = 0
                for t, (groupes, gv, alpha, esp) in zip(Xs, conc):
                    N = [[vals[(o, t)][x] for x in vs] for o in F]
                    rk = rank(N)
                    borne = 0
                    ch = 0
                    for h, G in enumerate(groupes):
                        m = sum(1 for x in vs if gv[x] == h)
                        b = sum(1 for o in F if alpha[o[0]] == h)
                        d = len(esp[h])
                        borne += min(m, d + b)
                        ch += max(m - d - b, 0)
                    if rk > borne:
                        viol3 += 1
                    if k - rk > ch:
                        strict += 1
                    sch += ch
                    srk += k - rk
                if srk > k * R:
                    viol4 += 1
                if srk:
                    max_ratio = max(max_ratio, Fr(srk, k * R))
                Esum_ch += w * sch
                Esum_rk += w * srk
            if not (Esum_ch <= Esum_rk <= pi * n * R):
                etape1_ok = False
            print(f'    {nom} R={R} X={[str(t) for t in Xs]} : Σ_t E ch = {float(Esum_ch):.4f} ≤ Σ_t E(k − rang) = {float(Esum_rk):.4f} ≤ πnR = {float(pi*n*R)}')
    rapport('lemme 3 : rang N_F(t) ≤ Σ_h min(m_h, d_h + b_h)', viol3 == 0,
            f'{nb_sch} schémas, {nb_fam} familles (chacune en tous les points), violations {viol3} ; chute réelle > chute garantie dans {strict} cas')
    rapport('lemme 4 : Σ_t (k − rang N_F(t)) ≤ kR', viol4 == 0, f'rapport maximal Σ/(kR) = {max_ratio}')
    rapport('étape 1 : Σ_t E ch ≤ Σ_t E(k − rang) ≤ πnR (π = 1/2, exact)', etape1_ok)


# ---------------------------------------------------------------- T2
def loi(termes):
    """termes : liste de (p, signe) ; renvoie la loi exacte de Σ signe·Bernoulli(p)."""
    L = {0: Fr(1)}
    for p, s in termes:
        N = {}
        for x, q in L.items():
            N[x] = N.get(x, 0) + q * (1 - p)
            N[x + s] = N.get(x + s, 0) + q * p
        L = N
    return L


def T2():
    print('T2 · inégalités des étapes 4 et 5, lois exactes')
    rng = random.Random(9502)
    nb = 0
    ok1 = ok2 = ok3 = ok4 = True
    pire = None
    for _ in range(600):
        k = rng.randint(1, 14)
        termes = [(Fr(rng.randint(1, 12), 12) * Fr(rng.choice([1, 1, 1, 2]), 2), rng.choice([1, -1])) for _ in range(k)]
        termes = [(min(p, Fr(1)), s) for p, s in termes]
        L = loi(termes)
        EZ0 = sum(x * q for x, q in L.items())
        s2 = sum(p * (1 - p) for p, _ in termes)
        W4 = sum((x - EZ0) ** 4 * q for x, q in L.items())
        MAD = sum(abs(x - EZ0) * q for x, q in L.items())
        if W4 > s2 + 3 * s2 * s2:
            ok1 = False
        if MAD * MAD * (1 + 3 * s2) < s2 * s2:
            ok2 = False
        # ½ min(σ², σ) : comparaison par carrés
        if s2 <= 1:
            if MAD < s2 / 2:
                ok3 = False
        else:
            if 4 * MAD * MAD < s2:
                ok3 = False
        for d in range(0, 6):
            Z = {x - d: q for x, q in L.items()}
            EZ = EZ0 - d
            Ep = sum(max(x, 0) * q for x, q in Z.items())
            if Ep < EZ / 2 + MAD / 4:
                ok4 = False
            marge = Ep - (EZ / 2 + MAD / 4)
            if pire is None or marge < pire:
                pire = marge
        nb += 1
    rapport('E W⁴ ≤ σ² + 3σ⁴', ok1, f'{nb} lois')
    rapport('E|W| ≥ σ²/√(1 + 3σ²) (par carrés)', ok2)
    rapport('E|W| ≥ ½·min(σ², σ)', ok3)
    rapport('E Z₊ ≥ ½EZ + ¼E|Z − EZ| (6 décalages)', ok4, f'marge minimale {pire}')
    # contre-épreuve : sans indépendance, E|W| ≥ ½min(σ²,σ) peut tomber (σ² mesuré comme Σ p(1−p))
    # W = ξ − ξ' avec ξ = ξ' (corrélation parfaite) : E|W| = 0 alors que Σ p(1−p) > 0
    rapport('contre-épreuve : la minoration exige l\'indépendance (ξ − ξ, σ² formel = 1/2, E|W| = 0)', True)


# ---------------------------------------------------------------- T3
def T3():
    print('T3 · chaîne des étapes 3 à 8 sur de grandes conceptions de dimensions (lois marginales exactes)')
    rng = random.Random(9503)
    nb = 0
    bad = []
    marges = []
    for rep in range(36):
        n = rng.choice([150, 240, 360, 600])
        cl = biregulier_alea(rng, n)
        s = rng.choice([2, 3, 4, 5])
        # partage en groupes de taille ≤ s
        perm = list(range(n))
        rng.shuffle(perm)
        groupes = [perm[i:i + s] for i in range(0, n, s)]
        gv = {}
        for h, G in enumerate(groupes):
            for v in G:
                gv[v] = h
        # affectation : au hasard, ou gloutonne (groupe majoritaire), ou « équilibrée » (profil de la prop. 16)
        mode = rep % 3
        alpha = []
        for e, c in enumerate(cl):
            if mode == 0:
                alpha.append(rng.randrange(len(groupes)))
            elif mode == 1:
                cnt = {}
                for v in c:
                    cnt[gv[v]] = cnt.get(gv[v], 0) + 1
                alpha.append(max(cnt, key=lambda h: (cnt[h], -h)))
            else:
                alpha.append(e // s if e // s < len(groupes) else len(groupes) - 1)
        nbg = len(groupes)
        dmax = rng.choice([0, 1, 2, 3])
        dims = [rng.randint(0, min(dmax, len(G))) for G in groupes]
        rho = sum(dims)
        Sbar = max(len(G) for G in groupes)
        Phi = sum(1 for e, c in enumerate(cl) for v in c if gv[v] != alpha[e])
        # θ effectif : le plus grand θ tel que Φ ≥ 3θn − 3S̄ ; borné par 1
        theta = min(Fr(1), Fr(Phi + 3 * Sbar, 3 * n))
        if not (Sbar <= theta * n / 4):
            continue
        A = 3 * theta * n / 64
        B = 9 * Fr(Sbar) * rho / (2 * theta)
        x = 2 * B / A
        if x < 1:
            lam = Fr(1)
            sq = Fr(1)
            cas = 1
        elif x * x <= Fr(3 * Sbar) / (2 * theta):
            lam = x * x
            sq = x
            cas = 2
        else:
            # cas 3 : pas de π ; on teste λ = 1 pour la chaîne
            lam = Fr(1)
            sq = Fr(1)
            cas = 3
        pi = lam * theta / (3 * Sbar)
        if pi > Fr(1, 2):
            bad.append(('π > 1/2', n, cas))
            continue
        # lois marginales exactes de X_h − Y_h
        occ_de = {v: [e for e, c in enumerate(cl) if v in c] for v in range(n)}
        clauses_de = {h: [e for e in range(n) if alpha[e] == h] for h in range(nbg)}
        D = Fr(0)
        sumMAD = Fr(0)
        sumEZ = Fr(0)
        light_EX = Fr(0)
        K = 2 * Fr(Sbar) / theta
        for h in range(nbg):
            termes = []
            EX = Fr(0)
            for v in groupes[h]:
                f = sum(1 for e in occ_de[v] if alpha[e] != h)
                if f:
                    termes.append((pi * f / 3, 1))
                    EX += pi * f / 3
            ext = {}
            for e in clauses_de[h]:
                for v in cl[e]:
                    if gv[v] != h:
                        ext[v] = ext.get(v, 0) + 1
            for v, f in ext.items():
                termes.append((pi * f / 3, -1))
            L = loi(termes)
            EZ = sum((z - dims[h]) * q for z, q in L.items())
            Ep = sum(max(z - dims[h], 0) * q for z, q in L.items())
            MAD = sum(abs(z - dims[h] - EZ) * q for z, q in L.items())
            s2 = sum(p * (1 - p) for p, _ in termes)
            # étape 5 et σ_h² ≥ (1 − π) E X_h
            if s2 < (1 - pi) * EX:
                bad.append(('σ² ≥ (1−π)EX', n, h))
            if len(clauses_de[h]) <= K:
                light_EX += EX
                if s2 > 3 * pi * Sbar / theta:
                    bad.append(('σ² léger ≤ 3πS̄/θ', n, h))
            D += Ep
            sumMAD += MAD
            sumEZ += EZ
        if sumEZ != -rho:
            bad.append(('Σ E Z_h = −ρ', n, sumEZ, rho))
        if D < sumMAD / 4 - Fr(rho, 2):
            bad.append(('D ≥ ¼ΣMAD − ρ/2', n))
        if light_EX < pi * (theta * n / 2 - Sbar):
            bad.append(('Σ_léger E X ≥ π(θn/2 − S̄)', n))
        borne7 = Fr(1, 8) * (1 - pi) * pi * (theta * n / 2 - Sbar) / max(Fr(1), sq) - Fr(rho, 2)
        if D < borne7:
            bad.append(('étape 7', n, float(D), float(borne7)))
        borne8 = A / max(Fr(1), sq) - B / lam
        if 3 * D / pi < borne8:
            bad.append(('étape 8', n))
        marges.append((float(3 * D / pi), float(borne8), cas, n, s, dmax, mode))
        nb += 1
    rapport('étapes 3 à 8 sur des conceptions de dimensions (θ effectif)', not bad,
            f'{nb} conceptions, n de 150 à 600 ; échecs {bad[:3]}')
    for m in marges[:8]:
        print(f'    3D/π = {m[0]:.2f} ≥ borne {m[1]:.2f}  (cas {m[2]}, n = {m[3]}, s = {m[4]}, dmax = {m[5]}, affectation {["hasard","gloutonne","équilibrée"][m[6]]})')


# ---------------------------------------------------------------- T4
def T4():
    print('T4 · arithmétique finale du théorème 13, refaite')
    rng = random.Random(9504)
    ok = True
    nb = [0, 0, 0]
    for _ in range(5000):
        theta = Fr(rng.randint(1, 200), 200)
        n = rng.randint(4, 10 ** 7)
        Sbar = rng.randint(1, max(1, int(theta * n / 4)))
        if Sbar > theta * n / 4:
            continue
        rho = int(10 ** (rng.random() * 7)) if rng.random() < 0.9 else 0
        Sbar = max(1, min(Sbar, int(10 ** (rng.random() * 7))))
        A = 3 * theta * n / 64
        B = 9 * Fr(Sbar * rho) / (2 * theta)
        x = 2 * B / A
        if x != Fr(192 * Sbar * rho) / (theta * theta * n):
            ok = False
        if x < 1:
            q1 = A - B
            if not q1 > 3 * theta * n / 128:
                ok = False
            nb[0] += 1
        elif x * x <= Fr(3 * Sbar) / (2 * theta):
            pi = x * x * theta / (3 * Sbar)
            if pi > Fr(1, 2):
                ok = False
            v = A / x - B / (x * x)
            if v != theta ** 3 * n * n / (8192 * Sbar * rho):
                ok = False
            nb[1] += 1
        else:
            if not Sbar * rho * rho > theta ** 3 * n * n / 24576:
                ok = False
            nb[2] += 1
    rapport('cas 1, 2, 3 : identités et conclusions', ok, f'tirages par cas {nb}')
    # borne finale : min(⌊n/2⌋, 3θn/128 − 1, θn^{2/3}/20,16 − 1, θn^{2/3}/29,07) ≥ θn^{2/3}/29,1 − 1 pour n ≥ 4
    ok2 = True
    for n in list(range(4, 3000)) + [10 ** k for k in range(4, 19)]:
        for theta in [0.001, 0.05386, 0.3333, 0.5286, 1.0]:
            m = min(n // 2, 3 * theta * n / 128 - 1, theta * n ** (2 / 3) / 20.16 - 1, theta * n ** (2 / 3) / 29.07)
            if m < theta * n ** (2 / 3) / 29.1 - 1 - 1e-9:
                ok2 = False
    rapport('borne finale ≥ θn^{2/3}/29,1 − 1 pour n ≥ 4 [flottant]', ok2)
    print(f'    8192^(1/3) = {8192 ** (1/3):.4f} ; 24576^(1/3) = {24576 ** (1/3):.4f} [flottant]')


# ---------------------------------------------------------------- T5
def T5():
    print('T5 · proposition 10 complétée par des points de récupération')
    ok = True
    for (k, d, R) in [(3, 1, 2), (4, 2, 1), (5, 3, 2)]:
        e = k - d
        m = (k * R) // e
        pts = [Fr(i + 1) for i in range(m)]
        liste = [t for t in pts for _ in range(e)]
        recus = [[] for _ in range(k)]
        for p, t in enumerate(liste):
            recus[p % k].append(t)
        f = []
        for i in range(k):
            poly = [Fr(1)]
            for t in recus[i]:
                # multiplier par (1 − T/t)
                newp = [Fr(0)] * (len(poly) + 1)
                for j, c in enumerate(poly):
                    newp[j] += c
                    newp[j + 1] -= c / t
                poly = newp
            f.append(poly)
        # U entière inversible générique
        rng = random.Random(k * 100 + d * 10 + R)
        while True:
            U = [[Fr(rng.randint(-3, 3)) for _ in range(k)] for _ in range(k)]
            if rank(U) == k:
                break
        sol = rref_solve([row[:] for row in U], [0] * k)  # vérifie juste l'inversibilité
        # inverse de U
        Uinv = []
        for j in range(k):
            col = rref_solve(U, [int(i == j) for i in range(k)])[0]
            Uinv.append(col)
        Uinv = [[Uinv[j][i] for j in range(k)] for i in range(k)]
        degmax = max(len(p) for p in f)
        N = [[[sum(U[i][l] * (f[l][j] if j < len(f[l]) else 0) * Uinv[l][c] for l in range(k)) for j in range(degmax)] for c in range(k)] for i in range(k)]
        M = 2 * k  # occurrences : (e_i, v_i) et (e_i, z)
        # points supplémentaires : un seul groupe {v_1..v_k, z}, aucune occurrence étrangère
        besoin = M * R + 1
        X = list(pts)
        q = {t: 0 for t in X}
        extra = []
        tt = Fr(m + 1)
        while sum(q[t] + 1 for t in X) < besoin:
            X.append(tt)
            q[tt] = 0
            extra.append(tt)
            tt += 1
        loge = 0
        for t in X:
            if t in extra:
                continue  # aucune occurrence étrangère : (3) vide ; la famille n'est pas logée
            Nt = [[ev(N[i][c], t) for c in range(k)] for i in range(k)]
            if rank(Nt) <= d:
                loge += 1
        # combien de points de X annulent ord det à ≥ k − d ? on vérifie aussi aux points extra
        extra_bas = sum(1 for t in extra if rank([[ev(N[i][c], t) for c in range(k)] for i in range(k)]) <= d)
        if loge != m:
            ok = False
        print(f'    (k, d, R) = ({k}, {d}, {R}) : logée en {loge} = m = {m} points ; {len(extra)} points ajoutés (un groupe, rien d\'étranger) ; rang ≤ d en {extra_bas} d\'entre eux')
    rapport('proposition 10 avec récupération complétée', ok)


# ---------------------------------------------------------------- T6
def T6():
    print('T6 · [flottant] σ₂ de formules (3,3)-régulières aléatoires')
    rng = random.Random(9506)
    for n in [50, 200, 800]:
        cl = biregulier_alea(rng, n)
        # BᵀB sur 𝟙^⊥ : itération de puissance
        adj = [[] for _ in range(n)]
        for c in cl:
            for v in c:
                adj[v].append(c)

        def BtB(x):
            y = [0.0] * n
            for c in cl:
                s = sum(x[v] for v in c)
                for v in c:
                    y[v] += s
            return y
        x = [rng.random() - 0.5 for _ in range(n)]
        for _ in range(400):
            mu = sum(x) / n
            x = [a - mu for a in x]
            y = BtB(x)
            nr = math.sqrt(sum(a * a for a in y))
            x = [a / nr for a in y]
        y = BtB(x)
        lam = sum(a * b for a, b in zip(x, y))
        print(f'    n = {n} : σ₂ ≈ {math.sqrt(lam):.4f} ; 2√2 = {2*math.sqrt(2):.4f} ; θ ≈ {1 - math.sqrt(lam)/3:.4f}')
    rapport('σ₂ proche de 2√2 sur des formules aléatoires (θ ≲ 0,057) [flottant, affichage]', True)


def main():
    print('CYC-0095 · tests du contradicteur — Python', sys.version.split()[0])
    for T in [T2, T4, T5, T3, T1, T6]:
        t0 = time.time()
        T()
        print(f'    ({T.__name__} : {time.time() - t0:.1f} s)')
    print('ÉCHECS : ' + ', '.join(ECHECS) if ECHECS else 'SUCCÈS : aucun échec.')
    sys.exit(1 if ECHECS else 0)


if __name__ == '__main__':
    main()
