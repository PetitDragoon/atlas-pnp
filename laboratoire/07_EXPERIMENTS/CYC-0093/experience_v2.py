"""CYC-0093 · Expérience du rédacteur, version 2 : contrôles finis C1 à C15 de la démonstration
`laboratoire/05_PROOFS/DRAFTS/CYC-0093-v2.md`.

Changements depuis `experience.py` (version 1, figée) : C11 prend r = max(2, ⌊n/3⌋) et teste n = 1 à 12
(objection O4) ; C13 parcourt une grille en ℓ = log₂ n (la version 1 posait ℓ = 2^e et affichait e sous
l'étiquette « log₂ n » : objection O3), donne le seuil exact de l'hypothèse du théorème 26 et marque la
colonne Chang « conditionnelle » ; C15 (nouveau) contrôle le lemme 13 sur des métriques rationnelles non
entières. Les autres contrôles sont inchangés et rejoués (même graine).

Bibliothèque standard seulement. Calculs exacts (entiers, fractions, rang sur F_p) sauf mention
« [flottant] ». Graine fixe. Commande, depuis la racine du projet :

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0093/experience_v2.py

Chaque contrôle affiche « OK » ou « ÉCHEC » ; la dernière ligne donne le bilan.
"""
import itertools, math, random, sys, time
from fractions import Fraction
from math import comb

sys.dont_write_bytecode = True
random.seed(93)
P_MOD = 1_000_003
ECHECS = []
T0 = time.time()


def verdict(nom, ok, detail=""):
    print(f"  [{'OK' if ok else 'ÉCHEC'}] {nom}" + (f" — {detail}" if detail else ""))
    if not ok:
        ECHECS.append(nom)


def titre(t):
    print(f"\n=== {t}  (t = {time.time() - T0:.1f} s)")


# ---------------------------------------------------------------- outils communs
def dist(x, y):
    return sum(1 for a, b in zip(x, y) if a != b)


def mots(r, Q):
    return list(itertools.product(range(r), repeat=Q))


def arcs(X, R):
    """succ[i] = ensemble des j != i avec dist(d_i, a_j) <= R - 1."""
    n = len(X)
    return [{j for j in range(n) if j != i and dist(X[i][1], X[j][0]) <= R - 1} for i in range(n)]


def eloignees(X, R):
    return [i for i, (a, d) in enumerate(X) if dist(a, d) >= R]


def sans_cycle(S, succ):
    S = set(S)
    deg = {i: 0 for i in S}
    for i in S:
        for j in succ[i]:
            if j in S:
                deg[j] += 1
    pile = [i for i in S if deg[i] == 0]
    vus = 0
    while pile:
        i = pile.pop(); vus += 1
        for j in succ[i]:
            if j in S:
                deg[j] -= 1
                if deg[j] == 0:
                    pile.append(j)
    return vus == len(S)


def plus_grand_sans_cycle(X, R):
    """Plus grand U ⊂ B' sans cycle (recherche exhaustive par branchement) : minorant exact de c_X(R)."""
    succ = arcs(X, R)
    Bp = eloignees(X, R)
    meilleur = [0]

    def rec(k, choisis):
        if len(choisis) + (len(Bp) - k) <= meilleur[0]:
            return
        if k == len(Bp):
            meilleur[0] = len(choisis); return
        v = Bp[k]
        if sans_cycle(choisis + [v], succ):
            rec(k + 1, choisis + [v])
        rec(k + 1, choisis)
    rec(0, [])
    return meilleur[0]


def couverture_cliques(X, R):
    """Plus petite partition de B' en cliques bidirigées : majorant de c_X(R) (proposition 8 du cycle 89)."""
    succ = arcs(X, R)
    Bp = eloignees(X, R)
    meilleur = [len(Bp)]

    def rec(k, cliques):
        if len(cliques) >= meilleur[0]:
            return
        if k == len(Bp):
            meilleur[0] = len(cliques); return
        v = Bp[k]
        for c in cliques:
            if all(w in succ[v] and v in succ[w] for w in c):
                c.append(v); rec(k + 1, cliques); c.pop()
        cliques.append([v]); rec(k + 1, cliques); cliques.pop()
    rec(0, [])
    return meilleur[0]


def rang_mod(Mat, p=P_MOD):
    A = [[x % p for x in ligne] for ligne in Mat]
    rg, n, m = 0, len(A), len(A[0]) if A else 0
    for c in range(m):
        piv = next((i for i in range(rg, n) if A[i][c]), None)
        if piv is None:
            continue
        A[rg], A[piv] = A[piv], A[rg]
        inv = pow(A[rg][c], p - 2, p)
        A[rg] = [x * inv % p for x in A[rg]]
        for i in range(n):
            if i != rg and A[i][c]:
                f = A[i][c]
                A[i] = [(x - f * y) % p for x, y in zip(A[i], A[rg])]
        rg += 1
    return rg


def M_admissible_aleatoire(X, R):
    """Matrice admissible aléatoire sur F_p (support : arcs, et diagonale des étiquettes proches)."""
    n = len(X)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if dist(X[i][1], X[j][0]) <= R - 1:
                M[i][j] = random.randrange(P_MOD)
    return M


def rho2(m, R):
    """ρ₂(m, R) = P[Bin(2m, ½) ≥ m + R], en fraction exacte."""
    if R > m:
        return Fraction(0)
    return Fraction(sum(comb(2 * m, k) for k in range(m + R, 2 * m + 1)), 4 ** m)


def loi_trinomiale(m, num, den):
    """Loi entière de Z_m = somme de m pas ±1 (prob num/den chacun), 0 sinon ; poids sur den^m."""
    a, c = num, den - 2 * num
    poids = {0: 1}
    for _ in range(m):
        nv = {}
        for z, w in poids.items():
            for dz, f in ((1, a), (-1, a), (0, c)):
                if f:
                    nv[z + dz] = nv.get(z + dz, 0) + w * f
        poids = nv
    return poids


def rho_pi(m, R, num, den):
    w = loi_trinomiale(m, num, den)
    return Fraction(sum(v for z, v in w.items() if z >= R), den ** m)


# ---------------------------------------------------------------- C1
def C1():
    titre("C1 · Identité de la moyenne (lemme 3), par énumération de tous les tirages")
    tot = 0; ok = True
    for r, Q in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 2)]:
        H = mots(r, Q)
        tirages = list(itertools.product(range(2 ** r), repeat=Q))
        phis = [{x: sum(1 for t in range(Q) if (xi[t] >> x[t]) & 1) for x in H} for xi in tirages]
        for a in H:
            for d in H:
                m = dist(a, d)
                cnt = {}
                for ph in phis:
                    z = ph[d] - ph[a]
                    cnt[z] = cnt.get(z, 0) + 1
                # loi attendue : Bin(2m, ½) − m, poids sur 4^m, mis au dénominateur 2^{rQ}
                for z, c in cnt.items():
                    attendu = Fraction(comb(2 * m, z + m), 4 ** m) if 0 <= z + m <= 2 * m else 0
                    if Fraction(c, len(tirages)) != attendu:
                        ok = False
                tot += 1
        # moyenne sur des X aléatoires
        for _ in range(4):
            X = [(random.choice(H), random.choice(H)) for _ in range(random.randint(3, 10))]
            for R in range(1, Q + 1):
                moy = Fraction(sum(sum(1 for a, d in X if ph[d] - ph[a] >= R) for ph in phis), len(tirages))
                ok &= moy == sum(rho2(dist(a, d), R) for a, d in X)
    verdict("loi Bin(2m, ½) − m de l'accroissement, tirages indépendants", ok, f"{tot} couples, 5 (r, Q)")
    # Lipschitz
    okL = True
    for r, Q in [(2, 2), (3, 2), (2, 3)]:
        H = mots(r, Q)
        for xi in itertools.product(range(2 ** r), repeat=Q):
            ph = {x: sum(1 for t in range(Q) if (xi[t] >> x[t]) & 1) for x in H}
            okL &= all(abs(ph[x] - ph[y]) <= dist(x, y) for x in H for y in H)
    verdict("φ_ξ entière et 1-lipschitzienne pour tout tirage", okL)
    # tirage équilibré
    okE = True; okX = True; n = 0
    for r in (2, 3, 4, 5):
        k = r // 2
        parts = [sum(1 << g for g in S) for S in itertools.combinations(range(r), k)]
        pi = Fraction(k * (r - k), r * (r - 1))
        for Q in (1, 2, 3):
            if len(parts) ** Q * r ** (2 * Q) > 3_000_000:
                continue
            H = mots(r, Q)
            tirages = list(itertools.product(parts, repeat=Q))
            phis = [{x: sum(1 for t in range(Q) if (xi[t] >> x[t]) & 1) for x in H} for xi in tirages]
            for a in H:
                for d in H:
                    m = dist(a, d)
                    w = loi_trinomiale(m, pi.numerator, pi.denominator)
                    for z in range(-m, m + 1):
                        c = sum(1 for ph in phis if ph[d] - ph[a] == z)
                        okE &= Fraction(c, len(tirages)) == Fraction(w.get(z, 0), pi.denominator ** m)
                    n += 1
            # toutes les étiquettes : chaque tirage donne exactement D·P[Y − Y' ≥ R]
            pH = Fraction(k, r)
            for R in range(1, Q + 1):
                cible = r ** (2 * Q) * sum(comb(Q, y) * pH ** y * (1 - pH) ** (Q - y) *
                                          comb(Q, y2) * pH ** y2 * (1 - pH) ** (Q - y2)
                                          for y in range(Q + 1) for y2 in range(Q + 1) if y - y2 >= R)
                for ph in phis:
                    okX &= sum(1 for a in H for d in H if ph[d] - ph[a] >= R) == cible
    verdict("tirage équilibré : pas ±1 de probabilité π_r chacun", okE, f"{n} couples, r ≤ 5")
    verdict("tirage équilibré sur X = [r]^Q × [r]^Q : chaque tirage vaut D·P[Y − Y' ≥ R]", okX)


# ---------------------------------------------------------------- C2
def C2():
    titre("C2 · Lemme de l'ensemble sans cycle élargi (lemme 1) et potentiels")
    ok = True; okr = True; n = 0
    for _ in range(150):
        r, Q = random.choice([(2, 5), (2, 6), (3, 4)])
        H = mots(r, Q)
        S = random.sample(H, random.randint(3, 9))
        X = [(random.choice(S), random.choice(S)) for _ in range(random.randint(4, 16))]
        R = random.randint(1, 3)
        succ = arcs(X, R)
        A = {a for a, _ in X}
        psi = {x: random.randint(0, 4) for x in S}
        U = [i for i, (a, d) in enumerate(X) if dist(a, d) >= R and
             all(psi[a] < psi[y] for y in A if dist(y, d) <= R - 1)]
        ok &= sans_cycle(U, succ)
        # potentiel min(dist(·, Z), R)
        Z = random.sample(S, random.randint(1, len(S)))
        phi = {x: min(min(dist(x, z) for z in Z), R) for x in H}
        if random.random() < 0.2:
            ok &= all(abs(phi[x] - phi[y]) <= dist(x, y) for x in H for y in H)
        U2 = [i for i, (a, d) in enumerate(X) if phi[d] - phi[a] >= R]
        Upsi = [i for i, (a, d) in enumerate(X) if dist(a, d) >= R and
                all(phi[a] < phi[y] for y in A if dist(y, d) <= R - 1)]
        ok &= set(U2) <= set(Upsi) and sans_cycle(U2, succ)
        for Uc in (U, U2):
            if Uc:
                Mx = M_admissible_aleatoire(X, R)
                I_M = [[(1 if i == j else 0) - Mx[i][j] for j in range(len(X))] for i in range(len(X))]
                okr &= rang_mod(I_M) >= len(Uc)
        n += 1
    verdict("U(ψ) sans cycle pour ψ quelconque (ex aequo compris)", ok, f"{n} instances")
    verdict("le potentiel est un cas particulier, et rang(I − M) ≥ |U| sur F_p (M admissible aléatoire)", okr)


# ---------------------------------------------------------------- C3
def C3():
    titre("C3 · Queue ρ₂ (lemmes 5, 6, proposition 7, corollaire 9) : monotonie, encadrement, forme 1/12, tirages équilibrés")
    ok = True; n = 0
    for m in range(0, 151):
        S = [comb(2 * m, k) for k in range(2 * m + 1)]
        for R in range(1, m + 3):
            gauche = (rho2(m + 1, R) - rho2(m, R)) * 4 ** (m + 1)
            pk = lambda k: S[k] if 0 <= k <= 2 * m else 0
            droite = Fraction(pk(m + R - 1) - pk(m + R), 4 ** m) * 4 ** m
            ok &= gauche == droite and gauche >= 0
            n += 1
    verdict("identité ρ₂(m+1, R) − ρ₂(m, R) = ¼(P[S = m+R−1] − P[S = m+R]) ≥ 0", ok, f"{n} couples (exact)")
    # encadrement [flottant]
    ok = True; n = 0
    for m in range(1, 301):
        cum = [0] * (2 * m + 2)
        for k in range(2 * m, -1, -1):
            cum[k] = cum[k + 1] + comb(2 * m, k)
        lden = 2 * m * math.log(2)
        for R in range(1, m + 1):
            lr = math.log(cum[m + R]) - lden
            ok &= lr >= -R * R / (m - R + 1) - math.log(2 * math.sqrt(m)) - 1e-9
            ok &= lr <= -R * R / m + 1e-9
            if m >= 16 and R <= math.sqrt(m):
                ok &= lr >= -64 / 9 - math.log(2) - 1e-9
            if m >= 16 and math.sqrt(m) <= R <= m / 4:
                ok &= lr >= -8 * R * R / m - math.log(2) - 1e-9
            n += 1
    verdict("[flottant] e^{−R²/(m−R+1)}/(2√m) ≤ ρ₂ ≤ e^{−R²/m}, et formes sans facteur polynomial", ok, f"{n} couples, m ≤ 300")
    # 1/12 exact
    ok = True; n = 0
    for R in range(1, 5):
        for m in range(8 * R * R, 8 * R * R + 41):
            ok &= rho2(m, R) * 12 >= 1
            for r in (2, 3, 4, 5, 6, 7):
                k = r // 2
                pi = Fraction(k * (r - k), r * (r - 1))
                if m <= 90:
                    ok &= rho_pi(m, R, pi.numerator, pi.denominator) * 12 >= 1
            n += 1
    verdict("ρ ≥ 1/12 dès que m ≥ 8R² (tirage indépendant, et équilibré pour r ≤ 7, m ≤ 90)", ok, f"{n} couples (m, R), R ≤ 4, exact")
    # contre-exemple et domination
    verdict("r = 2, m = 2, R = 1 : tirage équilibré 1/4 < 5/16 tirage indépendant",
            rho_pi(2, 1, 1, 2) == Fraction(1, 4) and rho2(2, 1) == Fraction(5, 16))
    viol = {2: 0}; ok3 = True; n = 0
    for r in range(2, 9):
        k = r // 2; pi = Fraction(k * (r - k), r * (r - 1))
        for m in range(1, 31):
            for R in range(1, m + 1):
                lo = rho_pi(m, R, pi.numerator, pi.denominator) < rho2(m, R)
                if r == 2:
                    viol[2] += lo
                else:
                    ok3 &= not lo
                n += 1
    verdict("domination ρ_π ≥ ρ₂ pour 3 ≤ r ≤ 8, m ≤ 30 (conjecture au-delà)", ok3,
            f"{n} triplets ; r = 2 : {viol[2]} violations sur 465")
    # O1 [flottant]
    ok = True; n = 0
    for Q in range(6, 301):
        m = -(-Q // 6)
        for R in range(1, m // 2 + 1):
            ok &= float(rho2(m, R)) / 5 >= math.exp(-12 * R * R / Q) / (10 * math.sqrt(m)) * (1 - 1e-9)
            if Q >= 91 and math.sqrt(m) <= R <= m / 4:
                ok &= float(rho2(m, R)) / 5 >= math.exp(-48 * R * R / Q) / 10 * (1 - 1e-9)
            n += 1
    verdict("[flottant] corollaire O1 : ρ₂(⌈Q/6⌉, R)/5 ≥ e^{−12R²/Q}/(10√m) et forme e^{−48R²/Q}/10", ok, f"{n} couples")


# ---------------------------------------------------------------- C4
def C4():
    titre("C4 · Bornes additive et locale (théorème 4, proposition 10) contre le plus grand ensemble sans cycle et la couverture par cliques")
    ok = True; exact_add = exact_loc = 0; n = 0; serre = 0
    for _ in range(220):
        r, Q = random.choice([(2, 4), (3, 3), (2, 5)])
        H = mots(r, Q)
        S = random.sample(H, random.randint(3, 8))
        X = list({(random.choice(S), random.choice(S)) for _ in range(random.randint(4, 14))})
        R = random.randint(1, 3)
        if len(eloignees(X, R)) > 13:
            continue
        add = sum(rho2(dist(a, d), R) for a, d in X)
        A = {a for a, _ in X}
        loc = sum(Fraction(1, 1 + sum(1 for y in A if dist(y, d) <= R - 1)) for a, d in X if dist(a, d) >= R)
        lo = plus_grand_sans_cycle(X, R); hi = couverture_cliques(X, R)
        ok &= math.ceil(add) <= lo and math.ceil(loc) <= lo and lo <= hi
        exact_add += math.ceil(add) == lo; exact_loc += math.ceil(loc) == lo; serre += lo == hi
        n += 1
    verdict("⌈additive⌉ ≤ plus grand sans cycle, ⌈locale⌉ ≤ plus grand sans cycle ≤ couverture", ok,
            f"{n} X ; additive atteint {exact_add}, locale {exact_loc} ; c_X exact (lo = hi) dans {serre}")
    # témoin 1/36 du cycle 89
    K = [w for w in itertools.product((0, 1), repeat=4) if sum(w) == 2]
    X = [(a, d) for a in K for d in K]
    add = sum(rho2(dist(a, d), 3) for a, d in X)
    verdict("témoin « 1/36 » (r = 4, R = 3) : borne additive 27/128, arrondie à 1 = c_X",
            add == Fraction(27, 128) and plus_grand_sans_cycle(X, 3) == 1 == couverture_cliques(X, 3))
    # code ternaire de distance 2 : borne locale exacte
    K = [w for w in itertools.product(range(3), repeat=3) if sum(w) % 3 == 0]
    X = [(a, d) for a in K for d in K]
    A = set(K)
    loc = sum(Fraction(1, 1 + sum(1 for y in A if dist(y, d) <= 1)) for a, d in X if dist(a, d) >= 2)
    verdict("code ternaire de distance 2, R = 2 : borne locale = 36 = |K|(|K|−1)/2 (valeur acquise)", loc == 36)


# ---------------------------------------------------------------- C5 et C6
def partition(P, ordre, beta, d):
    centre = {}
    for x in P:
        for p in ordre:
            if d[x][p] <= beta:
                centre[x] = p; break
    return centre


def espaces_test():
    cas = []
    for r, Q, N in [(2, 12, 4), (2, 12, 5), (2, 12, 6), (3, 10, 5), (3, 10, 6), (4, 8, 6), (2, 16, 5), (2, 8, 6)]:
        for _ in range(2):
            base = random.choice(mots(r, Q)) if r ** Q < 5000 else tuple(random.randrange(r) for _ in range(Q))
            P = {base}
            while len(P) < N:  # points groupés pour que les boules ne soient pas triviales
                x = list(random.choice(sorted(P)))
                for t in random.sample(range(Q), random.randint(1, Q // 2)):
                    x[t] = random.randrange(r)
                P.add(tuple(x))
            cas.append((r, Q, sorted(P)))
    return cas


def morceaux_beta(Delta):
    """Intervalles de [Δ/4, Δ/2] où la partition (distances entières) est constante : (longueur, représentant)."""
    a, b = Fraction(Delta, 4), Fraction(Delta, 2)
    coupures = sorted({a, b} | {Fraction(k) for k in range(math.ceil(a), math.floor(b) + 1)})
    return [(v - u, (u + v) / 2) for u, v in zip(coupures, coupures[1:]) if v > u]


def C5_C6():
    titre("C5 · Lemme de protection de la partition aléatoire (lemme 13), énumération exacte")
    ok = okc = okd = okraf = True; n = 0; rapport_min = float("inf")
    cas = espaces_test()
    for r, Q, P in cas:
        N = len(P)
        d = {x: {y: dist(x, y) for y in P} for x in P}
        perms = list(itertools.permutations(P))
        for Delta in sorted({max(2, Q // 3), Q // 2, Q}):
            pieces = morceaux_beta(Delta)
            parts = {}
            for _, b in pieces:
                parts[b] = [partition(P, o, b, d) for o in perms]
            for rho in range(0, Delta // 4 + 1):
                for x in P:
                    prob = Fraction(0)
                    for long_, b in pieces:
                        bon = sum(1 for c in parts[b] if all(c[y] == c[x] for y in P if d[x][y] <= rho))
                        pc = Fraction(bon, len(perms))
                        g = lambda u: sum(1 for y in P if d[x][y] <= u)
                        okc &= pc >= Fraction(g(b - rho), g(b + rho))
                        prob += pc * long_ / (Fraction(Delta, 4))
                    g = lambda u: sum(1 for y in P if d[x][y] <= u)
                    raf = (g(Delta / 4 - rho) / g(Delta / 2 + rho)) ** (8 * rho / Delta)
                    okraf &= float(prob) >= raf * (1 - 1e-12)
                    ok &= float(prob) >= N ** (-8 * rho / Delta) * (1 - 1e-12)
                    if rho > 0:
                        rapport_min = min(rapport_min, float(prob) / N ** (-8 * rho / Delta))
                    n += 1
            for _, b in pieces:
                for c in parts[b]:
                    okd &= all(d[x][y] < Delta for x in P for y in P if c[x] == c[y])
    verdict("P[protégé | β] ≥ g(β−ρ)/g(β+ρ) (exact)", okc)
    verdict("P[protégé] ≥ (g(Δ/4−ρ)/g(Δ/2+ρ))^{8ρ/Δ} ≥ N^{−8ρ/Δ}", ok and okraf,
            f"{n} cas (x, Δ, ρ) sur {len(cas)} espaces, N ≤ 6 ; rapport minimal {rapport_min:.3f} pour ρ ≥ 1")
    verdict("diamètre des morceaux < Δ pour β < Δ/2", okd)

    titre("C6 · Borne par partition (théorème 14) : espérance exacte contre ½·N^{−8(R−1)/⌈sQ⌉}·|Far_s|")
    ok = okacy = oklo = True; n = 0; rmin = float("inf")
    for r, Q, P in cas[:10]:
        N = len(P)
        d = {x: {y: dist(x, y) for y in P} for x in P}
        perms = list(itertools.permutations(P))
        X = list({(random.choice(P), random.choice(P)) for _ in range(random.randint(5, 12))})
        for s in (Fraction(1, 4), Fraction(1, 3), Fraction(1, 2)):
            ms = math.ceil(s * Q)
            far = [(a, dd) for a, dd in X if dist(a, dd) >= s * Q]
            if not far:
                continue
            pieces = morceaux_beta(ms)
            parts = {b: [partition(P, o, b, d) for o in perms] for _, b in pieces}
            for R in range(1, ms // 4 + 2):
                if 4 * (R - 1) > ms:
                    continue
                esp = Fraction(0)
                for a, dd in far:
                    for long_, b in pieces:
                        bon = sum(1 for c in parts[b] if c[a] != c[dd] and
                                  all(c[y] == c[dd] for y in P if d[dd][y] <= R - 1))
                        esp += Fraction(1, 2) * Fraction(bon, len(perms)) * long_ / Fraction(ms, 4)
                borne = 0.5 * N ** (-8 * (R - 1) / ms) * len(far)
                ok &= float(esp) >= borne * (1 - 1e-12)
                rmin = min(rmin, float(esp) / borne)
                if len(eloignees(X, R)) <= 12:
                    oklo &= float(esp) <= plus_grand_sans_cycle(X, R) + 1e-12
                # réalisations : ψ = rang aléatoire des morceaux, U(ψ) sans cycle
                succ = arcs(X, R)
                for _ in range(15):
                    _, b = random.choice(pieces)
                    c = partition(P, random.choice(perms), b, d)
                    rang = {p: random.random() for p in set(c.values())}
                    psi = {x: rang[c[x]] for x in P}
                    U = [i for i, (a, dd) in enumerate(X) if dist(a, dd) >= R and
                         all(psi[a] < psi[y] for y in P if dist(y, dd) <= R - 1)]
                    okacy &= sans_cycle(U, succ)
                n += 1
    verdict("espérance exacte ≥ ½·N^{−8(R−1)/⌈sQ⌉}·|Far_s|", ok, f"{n} cas (X, s, R) ; rapport minimal {rmin:.3f}")
    verdict("espérance ≤ plus grand ensemble sans cycle (cohérence)", oklo)
    verdict("chaque réalisation donne un U(ψ) sans cycle", okacy)


# ---------------------------------------------------------------- C7
def C7():
    titre("C7 · Limites de la question 1, proposition 11 (cliques à distance propre R, copies, motif au-delà de 3R − 2)")
    ok = True
    for R in range(2, 8):
        k = R // 2
        X = [(tuple(1 if i in S else 0 for i in range(R)), tuple(0 if i in S else 1 for i in range(R)))
             for S in itertools.combinations(range(R), k)]
        succ = arcs(X, R)
        ok &= all(dist(a, d) == R for a, d in X)
        ok &= all(len(succ[i]) == len(X) - 1 for i in range(len(X)))
    verdict("cliques de C(R, ⌊R/2⌋) étiquettes, distance propre R, tous les arcs (c_X = 1)", ok, "R = 2 à 7")
    ok = True
    for R in (2, 3):
        k = R // 2
        base = [(tuple(1 if i in S else 0 for i in range(R)), tuple(0 if i in S else 1 for i in range(R)))
                for S in itertools.combinations(range(R), k)]
        for g in (2, 3):
            Q = g * R
            X = []
            for c in range(g):
                for a, d in base:
                    pa = [0] * Q; pd = [0] * Q
                    pa[c * R:(c + 1) * R] = a; pd[c * R:(c + 1) * R] = d
                    X.append((tuple(pa), tuple(pd)))
            ok &= plus_grand_sans_cycle(X, R) == g == couverture_cliques(X, R)
    verdict("g copies sans marquage : c_X = g exactement (sans cycle = couverture)", ok)
    # motif interdit
    ok = okb = True; n = 0
    for _ in range(60):
        R = random.choice([2, 3]); Q = 10
        S = [tuple(random.randrange(2) for _ in range(Q)) for _ in range(7)]
        X = list({(a, d) for a in S for d in S if dist(a, d) >= 3 * R - 2})
        random.shuffle(X); X = X[:12]
        if not X:
            continue
        succ = arcs(X, R)
        for v in range(len(X)):
            Nv = list(succ[v])
            ok &= all(w not in succ[u] for u in Nv for w in Nv if u != w)
        lo = plus_grand_sans_cycle(X, R)
        okb &= lo >= math.ceil((math.sqrt(8 * len(X) + 1) - 1) / 4 - 1e-12)
        n += 1
    verdict("au-delà de 3R − 2 : voisinages sortants sans arc", ok, f"{n} X")
    verdict("au-delà de 3R − 2 : c_X ≥ ⌈(√(8|U|+1) − 1)/4⌉", okb)
    # deux groupes
    R, Q, m = 3, 14, 4
    x = (0,) * Q; y = (1,) * Q
    xs = [x] + [tuple(1 if t == i else 0 for t in range(Q)) for i in range(m - 1)]
    ys = [y] + [tuple(0 if t == i else 1 for t in range(Q)) for i in range(m - 1)]
    X = [(xs[i], ys[i]) for i in range(m)] + [(ys[i], xs[i]) for i in range(m)]
    verdict("deux groupes : 2m étiquettes très éloignées, c_X = m", plus_grand_sans_cycle(X, R) == m == couverture_cliques(X, R))


# ---------------------------------------------------------------- C8
def C8():
    titre("C8 · Cube binaire recopié (propositions 18, 19) : renumérotation, et plafond de la moyenne aveugle")
    ok = True
    for k in (2, 3):
        for b in (2, 3):
            Q = k * b
            C = mots(2, k)
            K = [tuple(x[t // b] for t in range(Q)) for x in C]
            for R in range(1, Q + 1):
                Rp = -(-R // b)
                for i in range(len(C)):
                    for j in range(len(C)):
                        for i2 in range(len(C)):
                            ok &= (dist(K[j], K[i2]) <= R - 1) == (dist(C[j], C[i2]) <= Rp - 1)
    verdict("dist ≤ R − 1 sur K équivaut à dist ≤ ⌈R/b⌉ − 1 sur {1, 2}^k (arcs et diagonale)", ok, "k = 2, 3 ; b = 2, 3")
    k = 4; C = mots(2, k)
    pot = 4 ** k * rho2(k, 2)
    lignes = []
    okc = True
    for b in (1, 4, 16, 64):
        Q = k * b; R = Q // 2
        K = [tuple(x[t // b] for t in range(Q)) for x in C]
        add = sum(rho2(dist(a, d), R) for a in K for d in K)
        okc &= float(add) <= 256 * math.exp(-R * R / Q) + 1e-12
        lignes.append(f"Q = {Q} : {float(add):.3g}")
    verdict("t = ½, k = 4 : borne additive ≤ N²·e^{−t²Q} et s'effondre ; c_X ∈ [37, 48] fixe", okc and pot == 37,
            " ; ".join(lignes))


# ---------------------------------------------------------------- C9 et C10
def heawood():
    return [frozenset({(i) % 7, (i + 1) % 7, (i + 3) % 7}) for i in range(7)]


def petersen_double():
    ext = [(i, (i + 1) % 5) for i in range(5)]
    inn = [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    ray = [(i, 5 + i) for i in range(5)]
    adj = {v: set() for v in range(10)}
    for u, v in ext + inn + ray:
        adj[u].add(v); adj[v].add(u)
    return [frozenset(adj[v]) for v in range(10)]


def partitions_ensemble(n, rmax, taille):
    def rec(i, blocs):
        if i == n:
            yield [list(b) for b in blocs]; return
        for b in blocs:
            if len(b) < taille:
                b.append(i); yield from rec(i + 1, blocs); b.pop()
        if len(blocs) < rmax:
            blocs.append([i]); yield from rec(i + 1, blocs); blocs.pop()
    yield from rec(0, [])


def C9():
    titre("C9 · Lemme de coupe (lemme 22) sur le graphe de Heawood et le double revêtement de Petersen")
    ok = True; lignes = []
    for nom, clauses, s2 in (("Heawood", heawood(), math.sqrt(2)), ("Petersen double", petersen_double(), 2.0)):
        n = len(clauses)
        B = [[1 if v in e else 0 for v in range(n)] for e in clauses]
        BtB = [[sum(B[e][v] * B[e][w] for e in range(n)) for w in range(n)] for v in range(n)]
        if nom == "Heawood":
            ident = all(BtB[v][w] == (3 if v == w else 1) for v in range(n) for w in range(n))  # 2I + J
        else:
            ident = all(BtB[v][w] == (3 if v == w else (0 if w in clauses[v] else 1)) for v in range(n) for w in range(n))
        ok &= ident and all(len(e) == 3 for e in clauses) and all(sum(B[e][v] for e in range(n)) == 3 for v in range(n))
        gamma0 = 9 - s2 ** 2
        for r in range(2, 9):
            p = 2 * n // r
            if p == 0:
                continue
            best = 0; mix_min = n
            for part in partitions_ensemble(n, r, p):
                lettre = {v: i for i, b in enumerate(part) for v in b}
                acc = sum(max(sum(1 for v in e if lettre[v] == g) for g in range(len(part))) for e in clauses)
                best = max(best, acc)
                mix_min = min(mix_min, sum(1 for e in clauses if len({lettre[v] for v in e}) > 1))
            ok &= best <= 3 * n * (2 / r + s2 / 3) + 1e-9
            ok &= mix_min >= gamma0 * (n - p) / 6 - 1e-9
            lignes.append(f"{nom} r={r}: accord max {best}/{3 * n}")
    verdict("BᵀB exact (2I + J ; J − A + 2I), accord ≤ M(2/r + σ₂/3), clauses mêlées ≥ γ₀(n − p)/6", ok,
            "; ".join(lignes[::3]))


def C10():
    titre("C10 · Des positions aux étiquettes éloignées, et simplification de h (lemmes 23, 24)")
    ok = True; n_inst = 0
    for nom, clauses, s2 in (("Heawood", heawood(), math.sqrt(2)), ("Petersen double", petersen_double(), 2.0)):
        n = len(clauses); M = 3 * n; theta = 1 - s2 / 3
        for r in (4, 5, 6, 7):
            eta = 1 - 2 / r - s2 / 3
            if eta <= 0:
                continue
            for _ in range(40):
                Q = random.randint(3, 8)
                cap = 2 * n // r
                a = {v: [0] * Q for v in range(n)}
                for t in range(Q):
                    lettres = [g for g in range(r) for _ in range(cap)]
                    random.shuffle(lettres)
                    for v in range(n):
                        a[v][t] = lettres[v]
                dsch = {}
                for i, e in enumerate(clauses):
                    if random.random() < 0.5:  # horaire de clause adverse : lettre majoritaire
                        dsch[i] = [max(range(r), key=lambda g: sum(1 for v in e if a[v][t] == g)) for t in range(Q)]
                    else:
                        dsch[i] = [random.randrange(r) for _ in range(Q)]
                occ = [(i, v) for i, e in enumerate(clauses) for v in e]
                dists = [dist(a[v], dsch[i]) for i, v in occ]
                ok &= sum(dists) >= eta * Q * M - 1e-9
                s = eta / 2
                far_occ = sum(1 for x in dists if x >= s * Q)
                ok &= far_occ >= (eta - s) * M - 1e-9
                lab = {}
                for (i, v), x in zip(occ, dists):
                    lab[(tuple(a[v]), tuple(dsch[i]))] = lab.get((tuple(a[v]), tuple(dsch[i])), 0) + 1
                h = max(lab.values())
                far_lab = sum(1 for (aa, dd) in lab if dist(aa, dd) >= s * Q)
                ok &= far_lab * h >= far_occ
                n_inst += 1
    verdict("Σ dist ≥ ηQM ; occurrences éloignées ≥ (η − s)M ; h·|Far_s(X)| ≥ occurrences éloignées", ok, f"{n_inst} instances")


# ---------------------------------------------------------------- C11
def C11():
    titre("C11 · Un seul horaire de clause ; formule à clauses disjointes (propositions 30, 31)")
    ok = True
    for _ in range(80):
        r, Q = random.choice([(3, 4), (4, 3), (2, 6)])
        d = tuple(random.randrange(r) for _ in range(Q))
        X = list({(tuple(random.randrange(r) for _ in range(Q)), d) for _ in range(random.randint(3, 15))})
        R = random.randint(1, Q)
        succ = arcs(X, R)
        Bp = eloignees(X, R)
        ok &= all(j not in succ[i] for i in Bp for j in Bp)
        Mx = [[(1 if i == j and i not in Bp else 0) for j in range(len(X))] for i in range(len(X))]
        I_M = [[(1 if i == j else 0) - Mx[i][j] for j in range(len(X))] for i in range(len(X))]
        ok &= rang_mod(I_M) == len(Bp)
    verdict("un seul horaire de clause : B' sans arc interne, matrice diagonale de rang |B'| (c_X = |B'|)", ok, "80 X")
    ok = True; lignes = []
    for n in tuple(range(1, 13)) + (30, 300, 30000):
        r = max(2, n // 3)
        groupes = [list(range(3 * j, min(3 * j + 3, n))) for j in range(-(-n // 3))]
        charge = [0] * r; lettre = {}
        for G in groupes:
            g = min(range(r), key=lambda i: charge[i]); charge[g] += len(G)
            for v in G:
                lettre[v] = g
        ok &= max(charge) <= 2 * n / r
        Q = 3 * n + 1; R = 1
        q = (3 * n * R) // Q
        E = math.log2(2 * Q * r) + 2 * n / r
        ok &= q == 0
        ok &= r >= 2 and E <= math.log2(2 * Q * r) + 8 + 1e-12
        if n in (3, 5, 8, 12, 30, 300, 30000):
            lignes.append(f"n = {n} : r = {r}, E = {E:.1f}")
    verdict("clauses disjointes, r = max(2, ⌊n/3⌋), n = 1 à 12 et grands n : r ≥ 2, équilibre tenu, q = 0, c = 0, 2n/r ≤ 8", ok, " ; ".join(lignes))


# ---------------------------------------------------------------- C12
def formule_aleatoire(n):
    """Graphe d'incidence biparti (3, 3)-régulier, clauses de trois variables distinctes (rejet)."""
    while True:
        pts = [v for v in range(n) for _ in range(3)]
        random.shuffle(pts)
        clauses = [pts[3 * i:3 * i + 3] for i in range(n)]
        if all(len(set(c)) == 3 for c in clauses):
            return clauses
        # réparation locale par échanges
        for _ in range(20 * n):
            mauvais = [i for i, c in enumerate(clauses) if len(set(c)) < 3]
            if not mauvais:
                return clauses
            i = random.choice(mauvais); j = random.randrange(n)
            a, b = random.randrange(3), random.randrange(3)
            clauses[i][a], clauses[j][b] = clauses[j][b], clauses[i][a]


def C12():
    titre("C12 · Construction des horaires de la majoration (théorème 29) : équilibre et multiplicité h")
    ok = True; lignes = []
    for r, Q, n in [(4, 2, 3000), (4, 2, 6000), (3, 3, 5000), (2, 4, 4000), (5, 2, 8000)]:
        H = mots(r, Q); N0 = len(H); D = N0 * N0
        clauses = formule_aleatoire(n)
        a = {v: H[v % N0] for v in range(n)}
        for t in range(Q):
            for g in range(r):
                ok &= sum(1 for v in range(n) if a[v][t] == g) <= 2 * n / r
        W = 3 * (-(-n // N0))
        T = (3 * W) // N0 + 1
        charge = {}
        for c in clauses:
            lignesA = {a[v] for v in c}
            mauvais = set()
            for aa in lignesA:
                for dd in H:
                    if charge.get((aa, dd), 0) >= T:
                        mauvais.add(dd)
            choix = next(dd for dd in H if dd not in mauvais)
            for v in c:
                charge[(a[v], choix)] = charge.get((a[v], choix), 0) + 1
        h = max(charge.values())
        ok &= h <= T + 2 and h <= 9 * n / D + 9 / N0 + 3
        lignes.append(f"(r, Q, n) = ({r}, {Q}, {n}) : h = {h} ≤ T + 2 = {T + 2}")
    verdict("équilibre des variables et h ≤ T + 2 ≤ 9n/D + 9/N₀ + 3", ok, " ; ".join(lignes))


# ---------------------------------------------------------------- C13
def C13():
    titre("C13 · [flottant] Évaluation des planchers et du majorant, théorèmes 26 à 29 (valeurs d'essai pour les constantes citées)")
    lam_ = 16.0; l = 2 ** lam_
    A16 = math.sqrt(2 * (2 * math.log(2) + math.log(12) / lam_) * (2 + 4 / lam_) * l / (l - 2 * lam_ - 10))
    B16 = (2 + 4 / lam_) / (math.sqrt(l) * (1 - (2 * lam_ + 10) / l))
    k1 = 3 * (A16 + B16)
    borne = k1 / 2 + 4.505 / 256
    verdict("constantes du théorème 15 du cycle 89 recalculées, et majorant avec h ≤ 9,03·n/D",
            k1 < 7.931 and borne < 3.9832, f"A(16) = {A16:.5f}, B(16) = {B16:.5f}, κ₁ = {k1:.4f}, κ₁/2 + 4,505/256 = {borne:.4f}")
    print("    ℓ = log₂ n (λ = log₂ ℓ) | sans source θ/(32 ln2)(ln Λ)²/Λ | Arora (C_e = 1, essai) 5θ/(2 ln2)·lnΛ/√Λ | [conditionnel] Chang (β = 1/256, essai) βθ/(8 ln2)(lnΛ)^{3/2}/√Λ | majorant 4λ²/√ℓ (valable ℓ ≥ 2^16) | implicite sans source")
    ok = True; seuils = []
    for theta, nom in ((1 - (2 * math.sqrt(2) + 0.01) / 3, "θ ≈ 0,0539 (2√2 + 0,01)"), (1 - math.sqrt(2) / 3, "θ = 1 − √2/3")):
        print(f"    {nom}")
        hyp = lambda ell: ell >= math.log2(32 * math.log(2) * (ell + 1) / (theta * math.log(math.log(2) * (ell + 1))))
        lmin = next(e for e in range(2, 200) if all(hyp(f) for f in range(e, 400)))
        seuils.append(f"{nom} : hypothèse du théorème 26 vraie pour log₂ n ≥ {lmin}")
        for ell in (12.0, 16.0, 64.0, 2.0 ** 10, 2.0 ** 16, 2.0 ** 32, 2.0 ** 64):
            Lam = math.log(2) * (ell + 1)
            eT = theta / (32 * math.log(2)) * math.log(Lam) ** 2 / Lam
            eA = 5 * theta / (2 * math.log(2)) * math.log(Lam) / math.sqrt(Lam)
            beta = 1 / 256
            eC = beta * theta / (8 * math.log(2)) * math.log(Lam) ** 1.5 / math.sqrt(Lam)
            up = 4 * math.log2(ell) ** 2 / math.sqrt(ell)
            ok &= hyp(ell) if ell >= lmin else True
            ctheta = 0.75 * math.log2(3) * theta
            g = lambda y: y * math.log2(2 / y)
            lo, hi = 1e-300, theta / 2
            for _ in range(200):
                mid = math.sqrt(lo * hi)
                t = theta * max(math.log(ctheta / mid ** 2), 0) / (32 * Lam)
                y = min(3 * t, 2 / math.e)
                if mid >= g(y):
                    hi = mid
                else:
                    lo = mid
            ok &= hi >= eT * (1 - 1e-9) and eT <= eA and up > eT
            print(f"    ℓ = {ell:.4g} (λ = {math.log2(ell):.3g}) | {eT:.3e} | {eA:.3e} | {eC:.3e} | {up:.3e} | {hi:.3e} (rapport {hi / eT:.2f})")
    ok &= seuils[0].endswith("≥ 12")
    print("    " + " ; ".join(seuils))
    verdict("plancher implicite ≥ plancher explicite ; hypothèse sur n tenue ; majorant > plancher", ok)


# ---------------------------------------------------------------- C14
def C14():
    titre("C14 · Obligation O1 : distance moyenne sous équilibre (lemme 8, corollaire 9), K exactement équilibrés")
    ok = True; lignes = []
    for r, Q, k0 in [(3, 24, 100), (4, 24, 75), (5, 30, 60), (8, 30, 40)]:
        K0 = [tuple(random.randrange(r) for _ in range(Q)) for _ in range(k0)]
        K = sorted({tuple((x + c) % r for x in w) for w in K0 for c in range(r)})
        for t in range(Q):
            ok &= all(sum(1 for w in K if w[t] == g) <= 2 * len(K) / r for g in range(r))
        m = -(-Q // 6)
        frac = Fraction(sum(1 for a in K for d in K if dist(a, d) >= m), len(K) ** 2)
        ok &= frac >= Fraction(1, 5)
        lignes.append(f"r = {r}, Q = {Q}, |K| = {len(K)} : fraction {float(frac):.3f}")
    verdict("K équilibré, r ≥ 3 : P[dist ≥ ⌈Q/6⌉] ≥ 1/5", ok, " ; ".join(lignes))


# ---------------------------------------------------------------- C15
def C15():
    titre("C15 · Lemme 13 sur des métriques rationnelles non entières (β intégré exactement)")
    ok = okc = okd = True; n = 0; rmin = float("inf")
    for essai in range(14):
        N = random.randint(4, 6)
        P = list(range(N))
        w = {(i, j): Fraction(random.randint(7, 70), random.randint(2, 7)) for i in P for j in P if i < j}
        d = {i: {j: (Fraction(0) if i == j else w[(min(i, j), max(i, j))]) for j in P} for i in P}
        for k in P:  # plus courts chemins : métrique
            for i in P:
                for j in P:
                    if d[i][k] + d[k][j] < d[i][j]:
                        d[i][j] = d[i][k] + d[k][j]
        perms = list(itertools.permutations(P))
        vals = sorted({d[i][j] for i in P for j in P if i != j})
        for Delta in (vals[len(vals) // 2] * 2, vals[-1], vals[-1] * Fraction(3, 2)):
            a, b = Delta / 4, Delta / 2
            for rho in sorted({Fraction(0), Delta / 8, Delta / 4 - Fraction(1, 1000), Delta / 4} |
                              {v for v in vals if v <= Delta / 4}):
                coup = {a, b} | {v for v in vals if a < v < b} | {v + e for v in vals for e in (rho, -rho) if a < v + e < b}
                coup = sorted(coup)
                pieces = [(v - u, (u + v) / 2) for u, v in zip(coup, coup[1:]) if v > u]
                parts = {bb: [partition(P, o, bb, d) for o in perms] for _, bb in pieces}
                for x in P:
                    gx = lambda u: sum(1 for y in P if d[x][y] <= u)
                    prob = Fraction(0)
                    for long_, bb in pieces:
                        bon = sum(1 for c in parts[bb] if all(c[y] == c[x] for y in P if d[x][y] <= rho))
                        pc = Fraction(bon, len(perms))
                        okc &= pc >= Fraction(gx(bb - rho), gx(bb + rho))
                        prob += pc * long_ / (b - a)
                    borne = float(gx(a - rho)) / gx(b + rho)
                    ok &= float(prob) >= borne ** float(8 * rho / Delta) * (1 - 1e-12)
                    ok &= float(prob) >= N ** (-float(8 * rho / Delta)) * (1 - 1e-12)
                    if rho > 0:
                        rmin = min(rmin, float(prob) / N ** (-float(8 * rho / Delta)))
                    n += 1
                for _, bb in pieces:
                    for c in parts[bb]:
                        okd &= all(d[x][y] <= 2 * bb < Delta for x in P for y in P if c[x] == c[y])
    verdict("distances rationnelles : P[protégé | β] ≥ g(β−ρ)/g(β+ρ) (exact)", okc)
    verdict("distances rationnelles : P[protégé] ≥ (g(Δ/4−ρ)/g(Δ/2+ρ))^{8ρ/Δ} ≥ N^{−8ρ/Δ}", ok,
            f"{n} cas (x, Δ, ρ) sur 14 métriques, N ≤ 6 ; rapport minimal {rmin:.3f} pour ρ > 0")
    verdict("distances rationnelles : diamètre des morceaux ≤ 2β < Δ", okd)


if __name__ == "__main__":
    print("CYC-0093 · expérience du rédacteur, version 2 ; Python", sys.version.split()[0])
    for f in (C1, C2, C3, C4, C5_C6, C7, C8, C9, C10, C11, C12, C13, C14, C15):
        f()
    print(f"\nBilan : {len(ECHECS)} échec(s) ; durée totale {time.time() - T0:.1f} s")
    if ECHECS:
        print("Échecs :", ECHECS)
