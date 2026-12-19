# CYC-0095 · Contrôles indépendants de l'auditeur (10 décembre 2026).
# Bibliothèque standard seule. Arithmétique exacte (fractions) sauf D (flottants, dit comme tel).
# Aucun code du rédacteur, du contradicteur ni des explorateurs n'est importé ni recopié.
# Commande, depuis la racine du projet :
#   python3 -B laboratoire/07_EXPERIMENTS/CYC-0095/auditeur/controles_auditeur.py
from fractions import Fraction as Fr
import itertools, math, random, sys, time

ECHECS = []
def verifie(cond, msg):
    if not cond:
        ECHECS.append(msg)
        print("  ÉCHEC :", msg)

# ---------------------------------------------------------------- algèbre exacte
def rang(rows):
    m = [list(r) for r in rows if any(x != 0 for x in r)]
    if not m:
        return 0
    ncol = len(m[0]); rg = 0
    for c in range(ncol):
        piv = None
        for i in range(rg, len(m)):
            if m[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        m[rg], m[piv] = m[piv], m[rg]
        p = m[rg][c]
        for i in range(len(m)):
            if i != rg and m[i][c] != 0:
                f = m[i][c] / p
                m[i] = [a - f * b for a, b in zip(m[i], m[rg])]
        rg += 1
        if rg == len(m):
            break
    return rg

def det(mat):
    m = [list(r) for r in mat]; k = len(m); d = Fr(1)
    for c in range(k):
        piv = next((i for i in range(c, k) if m[i][c] != 0), None)
        if piv is None:
            return Fr(0)
        if piv != c:
            m[c], m[piv] = m[piv], m[c]; d = -d
        d *= m[c][c]
        for i in range(c + 1, k):
            if m[i][c] != 0:
                f = m[i][c] / m[c][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[c])]
    return d

def p_eval(p, t):
    s = Fr(0)
    for c in reversed(p):
        s = s * t + c
    return s

def p_mul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r

def p_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]

def p_deg(p):
    for i in range(len(p) - 1, -1, -1):
        if p[i] != 0:
            return i
    return -1

def interpole(noeuds, valeurs):
    """Polynôme de degré < len(noeuds) (Lagrange, coefficients exacts)."""
    res = [Fr(0)]
    for i, xi in enumerate(noeuds):
        base = [Fr(1)]; den = Fr(1)
        for j, xj in enumerate(noeuds):
            if j != i:
                base = p_mul(base, [-xj, Fr(1)]); den *= (xi - xj)
        res = p_add(res, [c * valeurs[i] / den for c in base])
    return res

def ordre(p, t):
    """Ordre d'annulation de p en t (p non nul)."""
    o = 0; q = list(p)
    while p_deg(q) >= 0 and p_eval(q, t) == 0:
        # division synthétique par (T - t)
        n = len(q); b = [Fr(0)] * (n - 1); acc = Fr(0)
        for i in range(n - 1, 0, -1):
            acc = acc * t + q[i]
            b[i - 1] = acc
        q = b; o += 1
    return o

# ---------------------------------------------------------------- formules de 𝓕(λ₀)
K4 = [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]
FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
def petersen():
    out = [(i, (i + 1) % 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)]
    voisins = {v: set() for v in range(10)}
    for a, b in out:
        voisins[a].add(b); voisins[b].add(a)
    return [tuple(sorted(voisins[v])) for v in range(10)]
PETERSEN = petersen()

def occurrences(cl):
    return [(e, v) for e, c in enumerate(cl) for v in c]

def formule_aleatoire(n, rng):
    while True:
        pts = [v for v in range(n) for _ in range(3)]
        rng.shuffle(pts)
        cl = [tuple(sorted(pts[3 * i:3 * i + 3])) for i in range(n)]
        if all(len(set(c)) == 3 for c in cl):
            return cl

# ================================================================ A. vrais schémas
def schema_reel(cl, n, X, R, rng, p_libre=0.25):
    """Schéma du modèle : formes de degré ≤ R, P(0)=e_v, imposées en R points spéciaux
    (restrictions hors du groupe de la clause dans des sous-espaces aléatoires), libres ailleurs.
    Espaces : les espaces minimaux (lignes des blocs), donc (3) vraie par construction."""
    occ = occurrences(cl)
    conc = {}
    for t in X:
        ng = rng.choice([2, 3])
        gr = [rng.randrange(ng) for _ in range(n)]
        groupes = sorted(set(gr))
        S = {g: [v for v in range(n) if gr[v] == g] for g in groupes}
        alpha = {}
        for e, c in enumerate(cl):
            if rng.random() < 0.5:
                alpha[e] = rng.choice(groupes)
            else:  # groupe qui contient le plus de variables de la clause
                alpha[e] = max(groupes, key=lambda g: sum(1 for v in c if gr[v] == g))
        V = {}
        for g in groupes:
            d = rng.choice([0, 1, 1, 2])
            d = min(d, len(S[g]))
            V[g] = [[Fr(rng.randint(-2, 2)) for _ in S[g]] for _ in range(d)]
        conc[t] = (gr, S, alpha, V)
    P = {}
    for (e, v) in occ:
        if rng.random() < p_libre:
            pol = [[Fr(1) if x == v else Fr(0)] + [Fr(rng.randint(-2, 2)) for _ in range(R)] for x in range(n)]
        else:
            sp = rng.sample(X, min(R, len(X)))
            vals = []
            for t in sp:
                gr, S, alpha, V = conc[t]
                y = [Fr(0)] * n
                for g in S:
                    if g == alpha[e]:
                        for x in S[g]:
                            y[x] = Fr(rng.randint(-2, 2))
                    else:
                        coef = [Fr(rng.randint(-2, 2)) for _ in V[g]]
                        for j, x in enumerate(S[g]):
                            y[x] = sum((coef[i] * V[g][i][j] for i in range(len(V[g]))), Fr(0))
                vals.append(y)
            noeuds = [Fr(0)] + sp
            pol = []
            for x in range(n):
                vx = [Fr(1) if x == v else Fr(0)] + [vals[i][x] for i in range(len(sp))]
                pol.append(interpole(noeuds, vx))
        P[(e, v)] = pol
    # valeurs aux points et espaces minimaux
    val = {(o, t): [p_eval(P[o][x], t) for x in range(n)] for o in occ for t in X}
    dims = {}
    noncoord = 0
    for t in X:
        gr, S, alpha, V = conc[t]
        for g in S:
            rows = [[val[(o, t)][x] for x in S[g]] for o in occ if alpha[o[0]] != g]
            d = rang(rows) if rows else 0
            dims[(t, g)] = d
            if d > 0:
                nb_e = sum(1 for j in range(len(S[g])) if rang(rows + [[Fr(1) if i == j else Fr(0) for i in range(len(S[g]))]]) == d)
                if nb_e < d:
                    noncoord += 1
    return occ, P, val, conc, dims, noncoord

def familles(n, cl):
    occv = {v: [(e, v) for e, c in enumerate(cl) if v in c] for v in range(n)}
    for choix in itertools.product(range(4), repeat=n):
        F = [occv[v][c - 1] for v, c in enumerate(choix) if c > 0]
        yield choix, F

def controle_A(rng):
    print("A. Vrais schémas (espaces minimaux, souvent non coordonnés) : lemmes 1, 3, 4, étape 1, étapes 3 à 5 en lois exactes")
    # (nom, clauses, n, points, R, part de formes libres)
    cas = [("K4", K4, 4, [Fr(1), Fr(2), Fr(-1), Fr(1, 2)], 1, 0.25),
           ("K4", K4, 4, [Fr(1), Fr(2), Fr(3), Fr(-1), Fr(1, 2)], 2, 0.25),
           ("K4", K4, 4, [Fr(1), Fr(-2), Fr(3)], 2, 0.1),
           ("K4", K4, 4, [Fr(1), Fr(-1)], 2, 0.0),
           ("K4", K4, 4, [Fr(1), Fr(2), Fr(-1)], 3, 0.05),
           ("K4", K4, 4, [Fr(2), Fr(-1), Fr(1, 3), Fr(3)], 1, 0.25),
           ("Fano", FANO, 7, [Fr(1), Fr(2), Fr(-1)], 1, 0.25),
           ("Fano", FANO, 7, [Fr(1), Fr(1, 2)], 2, 0.0),
           ("Fano", FANO, 7, [Fr(1), Fr(-1), Fr(1, 2)], 2, 0.1)]
    nfam = 0; ndet = 0; serre = 0; tot_nc = 0; mieux = 0
    for nom, cl, n, X, R, plib in cas:
        for rep in range(2 if n == 4 else 1):
            occ, P, val, conc, dims, nc = schema_reel(cl, n, X, R, rng, plib)
            tot_nc += nc
            rho = {t: sum(dims[(t, g)] for g in conc[t][1]) for t in X}
            for pi in (Fr(1, 3), Fr(1, 2)):
                Ech = Fr(0); Echute = Fr(0)
                loiZ = {}  # (t, g) -> {valeur: proba}
                loiXY = {}
                for choix, F in familles(n, cl):
                    k = len(F)
                    poids = Fr(1)
                    for c in choix:
                        poids *= (1 - pi) if c == 0 else pi / 3
                    tot_chute = 0
                    for t in X:
                        gr, S, alpha, V = conc[t]
                        N = [[val[(o, t)][v2] for (_, v2) in F] for o in F]
                        rg = rang(N) if k else 0
                        borne = 0; ch = 0
                        for g in S:
                            m = sum(1 for (_, v2) in F if gr[v2] == g)
                            b = sum(1 for (e2, _) in F if alpha[e2] == g)
                            borne += min(m, dims[(t, g)] + b)
                            ch += max(0, m - dims[(t, g)] - b)
                            if pi == Fr(1, 2) or True:
                                Xh = sum(1 for (e2, v2) in F if gr[v2] == g and alpha[e2] != g)
                                Yh = sum(1 for (e2, v2) in F if gr[v2] != g and alpha[e2] == g)
                                verifie(m - b == Xh - Yh, "m-b = X-Y")
                                z = Xh - Yh - dims[(t, g)]
                                dz = loiZ.setdefault((t, g), {})
                                dz[z] = dz.get(z, 0) + poids
                                dxy = loiXY.setdefault((t, g), {})
                                dxy[(Xh, Yh)] = dxy.get((Xh, Yh), 0) + poids
                        verifie(rg <= borne, f"lemme 3 {nom} t={t}")
                        if rg < borne:
                            pass
                        Ech += poids * ch
                        Echute += poids * (k - rg)
                        tot_chute += k - rg
                    if pi == Fr(1, 3):
                        nfam += 1
                        verifie(tot_chute <= k * R, f"lemme 4 {nom} famille {choix}")
                        if k and tot_chute == k * R:
                            serre += 1
                        # déterminant exact pour un échantillon
                        if k and rng.random() < (0.25 if n == 4 else 0.004):
                            ndet += 1
                            noeuds = [Fr(100 + i) for i in range(k * R + 1)]
                            dv = [det([[p_eval(P[o][v2], s) for (_, v2) in F] for o in F]) for s in noeuds]
                            D = interpole(noeuds, dv)
                            verifie(p_eval(D, 0) == 1, "det(0) = 1")
                            verifie(p_deg(D) <= k * R, "deg det ≤ kR")
                            so = 0
                            for t in X:
                                N = [[val[(o, t)][v2] for (_, v2) in F] for o in F]
                                ot = ordre(D, t); so += ot
                                verifie(ot >= k - rang(N), "lemme 1 : ord ≥ k − rang")
                            verifie(so <= p_deg(D), "Σ ord ≤ deg")
                # étape 1 en espérance exacte
                verifie(Ech <= Echute <= pi * n * R, f"étape 1 {nom} π={pi}")
                # étapes 3 à 5 en lois exactes
                for t in X:
                    gr, S, alpha, V = conc[t]
                    sEZ = Fr(0); D_t = Fr(0); sMAD = Fr(0)
                    for g in S:
                        dz = loiZ[(t, g)]
                        EZ = sum(z * p for z, p in dz.items())
                        sEZ += EZ
                        D_t += sum(max(z, 0) * p for z, p in dz.items())
                        MAD = sum(abs(z - EZ) * p for z, p in dz.items())
                        sMAD += MAD
                        var = sum((z - EZ) ** 2 * p for z, p in dz.items())
                        # indépendance : loi jointe = produit des marges
                        dxy = loiXY[(t, g)]
                        mx = {}; my = {}
                        for (a, b), p in dxy.items():
                            mx[a] = mx.get(a, 0) + p; my[b] = my.get(b, 0) + p
                        verifie(all(dxy.get((a, b), 0) == mx[a] * my[b] for a in mx for b in my), "indépendance X_h, Y_h")
                        # variance = Σ p(1-p) sur les indicatrices
                        pv = []
                        for v2 in range(n):
                            oc = [(e2, v2) for e2, c in enumerate(cl) if v2 in c]
                            if gr[v2] == g:
                                f = sum(1 for (e2, _) in oc if alpha[e2] != g)
                            else:
                                f = sum(1 for (e2, _) in oc if alpha[e2] == g)
                            pv.append(pi * f / 3)
                        verifie(var == sum(p * (1 - p) for p in pv), "variance = Σ p(1−p)")
                        EX = sum(pi * sum(1 for (e2, _) in [(e2, v2) for e2, c in enumerate(cl) if v2 in c] if alpha[e2] != g) / 3 for v2 in S[g])
                        verifie(var >= (1 - pi) * EX, "σ² ≥ (1−π)E X")
                        # MAD ≥ σ²/√(1+3σ²) et ≥ ½ min(σ², σ), comparés par carrés
                        verifie(MAD * MAD * (1 + 3 * var) >= var * var, "MAD ≥ σ²/√(1+3σ²)")
                        verifie(4 * MAD * MAD >= min(var * var, var), "MAD ≥ ½min(σ²,σ)")
                    verifie(sEZ == -rho[t], "Σ_h E Z_h = −ρ_t")
                    verifie(D_t >= sMAD / 4 - Fr(rho[t], 2), "D_t ≥ ¼ΣMAD − ρ_t/2")
                    if D_t > 0:
                        mieux += 1
    print(f"  {nfam} familles (π = 1/3 compté une fois), {ndet} déterminants exacts, "
          f"{tot_nc} espaces non coordonnés, lemme 4 atteint avec égalité {serre} fois, D_t > 0 en {mieux} (point, π)")

# ================================================================ B. inégalités probabilistes
def loi_somme(ps_plus, ps_moins):
    d = {0: Fr(1)}
    for p in ps_plus:
        nd = {}
        for z, q in d.items():
            nd[z + 1] = nd.get(z + 1, 0) + q * p
            nd[z] = nd.get(z, 0) + q * (1 - p)
        d = nd
    for p in ps_moins:
        nd = {}
        for z, q in d.items():
            nd[z - 1] = nd.get(z - 1, 0) + q * p
            nd[z] = nd.get(z, 0) + q * (1 - p)
        d = nd
    return d

def controle_B(rng):
    print("B. Inégalités probabilistes de l'étape 4 et de l'étape 5, lois exactes")
    nb = 0; marge = None
    for _ in range(800):
        a = rng.randint(0, 9); b = rng.randint(0, 9)
        ps1 = [Fr(rng.randint(0, 12), 12) for _ in range(a)]
        ps2 = [Fr(rng.randint(0, 12), 12) for _ in range(b)]
        d = loi_somme(ps1, ps2)
        EW = sum(z * q for z, q in d.items())
        var = sum((z - EW) ** 2 * q for z, q in d.items())
        verifie(var == sum(p * (1 - p) for p in ps1 + ps2), "variance")
        m4 = sum((z - EW) ** 4 * q for z, q in d.items())
        # formule exacte du moment d'ordre 4
        cent = [(p, p * (1 - p), p * (1 - p) * ((1 - p) ** 3 + p ** 3)) for p in ps1 + ps2]
        s2 = [c[1] for c in cent]
        exact = sum(c[2] for c in cent) + 3 * (sum(s2) ** 2 - sum(x * x for x in s2))
        verifie(m4 == exact, "E W⁴ = Σ E ζ⁴ + 3 Σ_{i≠j}")
        verifie(m4 <= var + 3 * var * var, "E W⁴ ≤ σ² + 3σ⁴")
        MAD = sum(abs(z - EW) * q for z, q in d.items())
        verifie(MAD * MAD * (1 + 3 * var) >= var * var, "E|W| ≥ σ²/√(1+3σ²)")
        verifie(4 * MAD * MAD >= min(var * var, var), "E|W| ≥ ½min(σ², σ)")
        for dec in range(-4, 5):
            EZp = sum(max(z - dec, 0) * q for z, q in d.items())
            m = EZp - (EW - dec) / 2 - MAD / 4
            verifie(m >= 0, "E Z₊ ≥ ½EZ + ¼E|Z − EZ|")
            if m > 0:
                marge = m if marge is None else min(marge, m)
            nb += 1
    print(f"  800 lois, {nb} décalages ; marge minimale strictement positive de E Z₊ − ½EZ − ¼MAD : {marge}")

# ================================================================ C. mélange et lemme C
def psd(A):
    """A symétrique rationnelle semi-définie positive ? (élimination de Gauss symétrique)"""
    A = [list(r) for r in A]; n = len(A)
    for i in range(n):
        if A[i][i] < 0:
            return False
        if A[i][i] == 0:
            if any(A[i][j] != 0 for j in range(i + 1, n)):
                return False
            continue
        for j in range(i + 1, n):
            f = A[j][i] / A[i][i]
            for k in range(i, n):
                A[j][k] -= f * A[i][k]
    return True

def jacobi_max(A):
    n = len(A); a = [list(map(float, r)) for r in A]
    for _ in range(200):
        off = 0.0; p = q = 0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(a[i][j]) > off:
                    off = abs(a[i][j]); p, q = i, j
        if off < 1e-12:
            break
        th = 0.5 * math.atan2(2 * a[p][q], a[q][q] - a[p][p])
        c, s = math.cos(th), math.sin(th)
        for k in range(n):
            akp, akq = a[k][p], a[k][q]
            a[k][p] = c * akp - s * akq; a[k][q] = s * akp + c * akq
        for k in range(n):
            apk, aqk = a[p][k], a[q][k]
            a[p][k] = c * apk - s * aqk; a[q][k] = s * apk + c * aqk
    return max(a[i][i] for i in range(n))

def controle_C(rng):
    print("C. Mélange et lemme C (coupe à groupes de taille ≤ s), borne σ₂² certifiée en rationnels")
    jeux = [("K4", K4, Fr(1)), ("Fano", FANO, Fr(2)), ("Petersen", PETERSEN, Fr(4))]
    for n in (9, 12, 15):
        cl = formule_aleatoire(n, rng)
        jeux.append((f"aléatoire n={n}", cl, None))
    for nom, cl, L in jeux:
        n = len(cl)
        B = [[1 if v in c else 0 for v in range(n)] for c in cl]
        BtB = [[sum(B[e][i] * B[e][j] for e in range(n)) for j in range(n)] for i in range(n)]
        A = [[Fr(BtB[i][j]) - Fr(9, n) for j in range(n)] for i in range(n)]
        if L is None:
            L = Fr(math.ceil(jacobi_max(A) * 1000 + 1), 1000)
        verifie(psd([[(L if i == j else 0) - A[i][j] for j in range(n)] for i in range(n)]), f"σ₂² ≤ {L} ({nom})")
        # mélange sur des couples (S, T) tirés
        for _ in range(300):
            S = [v for v in range(n) if rng.random() < 0.5]
            T = [e for e in range(n) if rng.random() < 0.5]
            eST = sum(1 for e in T for v in cl[e] if v in S)
            dev = Fr(eST) - Fr(3 * len(S) * len(T), n)
            verifie(dev * dev <= L * len(S) * len(T), f"mélange {nom}")
        # coupe : partages aléatoires à groupes de taille ≤ s, meilleure affectation des clauses
        pire = None
        for _ in range(400):
            s = rng.randint(1, n)
            perm = list(range(n)); rng.shuffle(perm)
            tailles = []
            reste = n
            while reste:
                x = rng.randint(1, min(s, reste)); tailles.append(x); reste -= x
            gr = {}; i = 0
            for g, x in enumerate(tailles):
                for v in perm[i:i + x]:
                    gr[v] = g
                i += x
            dedans = sum(max(sum(1 for v in c if gr[v] == g) for g in range(len(tailles))) for c in cl)
            smax = max(tailles)
            ecart = dedans - 3 * smax
            ok = ecart <= 0 or ecart * ecart <= L * n * n
            verifie(ok, f"lemme C {nom}")
            r = Fr(ecart * abs(ecart), n * n) / L if ecart > 0 else Fr(0)
            pire = r if pire is None else max(pire, r)
        print(f"  {nom} : σ₂² ≤ {L} certifié ; 300 couples (S,T), 400 partages ; pire (dedans − 3s)²/(σ₂²n²) = {float(pire):.3f} ≤ 1")

# ================================================================ D. chaîne finale par optimisation directe sur π
def controle_D():
    print("D. Chaîne finale par un autre chemin : optimisation directe sur π (sans les trois cas) [flottant]")
    import math as m
    def contradiction(n, th, S, rho, q):
        """Existe-t-il π ∈ ]0, ½] tel que 3D/π (minorant de l'étape 7) ≥ q + 1 ?"""
        if S > th * n / 4:
            return None
        best = -1e300
        for i in range(1, 4001):
            pi = 0.5 * (10 ** (-8 * (1 - i / 4000)))
            lam = 3 * pi * S / th
            D = (1 - pi) * pi * (th * n / 2 - S) / (8 * max(1.0, m.sqrt(lam))) - rho / 2
            best = max(best, 3 * D / pi)
        return best >= q + 1, best
    ratios = []
    for th in (0.05386, 0.2, 0.5286, 1.0):
        for ex in (4.2, 6, 8, 10, 12, 15, 18, 24):
            n = 10 ** ex
            borne = th * n ** (2 / 3) / 29.1 - 1
            if borne <= 1:
                continue
            E = borne * (1 - 1e-9)
            S = rho = q = E
            ok, _ = contradiction(n, th, S, rho, q)
            verifie(ok, f"chaîne : paramètres sous la borne non exclus n=1e{ex} θ={th}")
            # plus petit E non exclu par l'optimisation (bissection), à comparer à la borne
            lo, hi = 1.0, th * n / 4
            for _ in range(80):
                mid = (lo + hi) / 2
                if contradiction(n, th, mid, mid, mid)[0]:
                    lo = mid
                else:
                    hi = mid
            ratios.append((th, ex, hi / (th * n ** (2 / 3))))
    for th, ex, r in ratios[:4] + ratios[-4:]:
        pass
    rmin = min(r for _, _, r in ratios)
    print(f"  aucun jeu (s, ρ, q) = (E, E, E) sous θn^(2/3)/29,1 − 1 n'échappe à la contradiction ({len(ratios)} jeux (n, θ)) ;")
    print(f"  seuil exact de la chaîne (bissection) / (θ n^(2/3)) : min {rmin:.4f}, contre 1/29,1 = {1/29.1:.4f}")
    # Paramètres déséquilibrés : grand S, petit ρ, ou l'inverse
    cnt = 0
    for th in (0.05386, 0.5):
        n = 1e15; E = th * n ** (2 / 3) / 29.1 - 1
        for fs in (1e-6, 1e-3, 0.1, 1.0):
            for fr in (0.0, 1e-6, 1e-3, 0.1, 1.0):
                S = max(1.0, fs * E); rho = fr * E
                ok, _ = contradiction(n, th, S, rho, E)
                verifie(ok, "chaîne déséquilibrée"); cnt += 1
    print(f"  {cnt} jeux déséquilibrés (S ≪ E ou ρ ≪ E, q = E) : tous exclus")
    # constantes, en entiers
    verifie(2015 ** 3 < 8192 * 10 ** 6 <= 2016 ** 3, "8192^(1/3) ∈ ]20,15 ; 20,16]")
    verifie(2907 ** 3 < 24576 * 10 ** 6 < 2908 ** 3, "24576^(1/3) ∈ ]29,07 ; 29,08[")
    verifie(24576 * 1000 < 291 ** 3, "24576 < 29,1³")
    verifie(873 ** 3 * 4 >= 128 ** 3 * 1000, "(3·29,1)³·4 ≥ 128³")
    # identités des trois cas (exactes)
    for _ in range(2000):
        th = Fr(random.randint(1, 100), 100); n = random.randint(4, 10 ** 6)
        S = random.randint(1, 1000); rho = random.randint(1, 1000)
        A = 3 * th * n / 64; Bc = 9 * S * rho / (2 * th); x = 2 * Bc / A
        verifie(x == 192 * S * rho / (th * th * n), "x")
        verifie(A * A / (4 * Bc) == th ** 3 * n * n / (8192 * S * rho), "cas 2")
        if x * x > 3 * S / (2 * th):
            verifie(S * rho * rho > th ** 3 * n * n / 24576, "cas 3")
    # nombres du document
    lam0 = 2 * m.sqrt(2) + 0.01; th = 1 - lam0 / 3; g0 = 9 - lam0 ** 2
    c11 = m.sqrt(2 * th / 3); c12 = m.sqrt(g0 / (2 * (12 + g0)))
    cA = m.sqrt(g0 / (54 + g0) / 2); cC = m.sqrt(th) / 2; cB = m.sqrt(min(1 / 9, g0 / 27) / 2)
    croise = (c11 * 29.1 / th) ** 6
    seuil = (29.1 / th) ** 1.5
    print(f"  θ = {th:.5f}, γ₀ = {g0:.4f} ; constantes devant √n : {c11:.4f} {c12:.4f} {cA:.4f} {cC:.4f} {cB:.4f}")
    print(f"  croisement théorème 13 / théorème 11 : n ≈ {croise:.3e} ; plancher non trivial pour n > {seuil:.3e}")
    print(f"  constante du théorème 20 : (1/768)^(1/3) = 1/{768 ** (1/3):.4f}")

# ================================================================ E. schéma par horaires : proposition 30 et caractère statique
def dist(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)

def controle_E(rng):
    print("E. Schéma par horaires construit (M₀ admissible aléatoire) : P(0)=e_v, degré, statique, ρ^min_t ≥ H_t (proposition 30)")
    nb = 0; egal = 0; strict = 0
    for it in range(120):
        cl, n = (K4, 4) if it % 2 == 0 else (FANO, 7)
        r = rng.choice([2, 3]); Q = rng.choice([3, 4]); Rs = rng.choice([2, 3])
        a = [tuple(rng.randrange(r) for _ in range(Q)) for _ in range(n)]
        d = [tuple(rng.randrange(r) for _ in range(Q)) for _ in range(len(cl))]
        occ = occurrences(cl)
        lab = {(e, v): (a[v], d[e]) for (e, v) in occ}
        copie = {}; cpt = {}
        for o in occ:
            u = lab[o]; copie[o] = cpt.get(u, 0); cpt[u] = copie[o] + 1
        labels = sorted(set(lab.values()))
        E = lambda u, w: [s for s in range(1, Q + 1) if w[0][s - 1] != u[1][s - 1]]
        M0 = {}
        for u in labels:
            for w in labels:
                if len(E(u, w)) <= Rs - 1 and rng.random() < 0.5:
                    M0[(u, w)] = Fr(rng.randint(-3, 3))
        def phi(u, w):
            p = [Fr(1)]
            for s in E(u, w):
                p = p_mul(p, [Fr(1), Fr(-1, s)])
            return p
        # W_κ(v') : étiquettes de la copie κ occupées par une occurrence de v'
        W = {}
        for o in occ:
            W.setdefault((copie[o], o[1]), []).append(lab[o])
        P = {}
        for o in occ:
            u = lab[o]; k = copie[o]; e, v = o
            forme = []
            for x in range(n):
                pol = [Fr(0)]
                for w in W.get((k, x), []):
                    m0 = M0.get((u, w), Fr(0))
                    pol = p_add(pol, [Fr(1 if w == u else 0) - m0])
                    if m0:
                        pol = p_add(pol, [m0 * c for c in phi(u, w)])
                forme.append(pol)
            P[o] = forme
            verifie(all(p_eval(forme[x], 0) == (1 if x == v else 0) for x in range(n)), "P(0) = e_v")
            verifie(all(p_deg(forme[x]) <= Rs - 1 for x in range(n)), "degré ≤ R_s − 1")
        # statique
        for o in occ:
            e, v = o
            for x in range(n):
                vals = {p_eval(P[o][x], t) for t in range(1, Q + 1) if a[x][t - 1] != d[e][t - 1]}
                verifie(len(vals) <= 1, "schéma statique")
        # ρ^min_t et H_t
        for t in range(1, Q + 1):
            rho = 0; H = 0
            for g in range(r):
                Sg = [v for v in range(n) if a[v][t - 1] == g]
                if not Sg:
                    continue
                rows = [[p_eval(P[o][x], t) for x in Sg] for o in occ if d[o[0]][t - 1] != g]
                rho += rang(rows) if rows else 0
                cand = {v: [o for o in occ if o[1] == v and d[o[0]][t - 1] != g and dist(a[v], d[o[0]]) >= Rs] for v in Sg}
                meilleur = 0
                for choix in itertools.product(*[[None] + cand[v] for v in Sg]):
                    U = [o for o in choix if o is not None]
                    if len(U) <= meilleur:
                        continue
                    # sans cycle : arcs o -> o' si dist(d_{e_o}, a_{v_o'}) ≤ R_s − 1
                    succ = {i: [j for j in range(len(U)) if j != i and dist(d[U[i][0]], a[U[j][1]]) <= Rs - 1] for i in range(len(U))}
                    deg = {i: 0 for i in succ}
                    for i in succ:
                        for j in succ[i]:
                            deg[j] += 1
                    file = [i for i in deg if deg[i] == 0]; vus = 0
                    while file:
                        i = file.pop(); vus += 1
                        for j in succ[i]:
                            deg[j] -= 1
                            if deg[j] == 0:
                                file.append(j)
                    if vus == len(U):
                        meilleur = len(U)
                H += meilleur
            verifie(rho >= H, f"proposition 30 : ρ^min_t ≥ H_t (it {it}, t {t})")
            nb += 1
            if rho == H:
                egal += 1
            else:
                strict += 1
    print(f"  {nb} points (120 schémas, K4 et Fano, r ∈ {{2,3}}, Q ∈ {{3,4}}, R_s ∈ {{2,3}}) : ρ^min_t = H_t en {egal}, ρ^min_t > H_t en {strict}")

if __name__ == "__main__":
    t0 = time.time()
    rng = random.Random(20261210); random.seed(951210)
    for f, arg in ((controle_B, rng), (controle_C, rng), (controle_D, None), (controle_E, rng), (controle_A, rng)):
        t1 = time.time()
        f(arg) if arg is not None else f()
        print(f"    ({time.time() - t1:.1f} s)")
    print(f"Durée totale : {time.time() - t0:.1f} s")
    if ECHECS:
        print(f"ÉCHEC : {len(ECHECS)} contrôles en défaut"); sys.exit(1)
    print("SUCCÈS : aucun échec.")
