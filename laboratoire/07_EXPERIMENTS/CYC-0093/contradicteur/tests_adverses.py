"""CYC-0093 · tests adverses du contradicteur (bibliothèque standard, calcul exact quand possible).
Usage : python3 -B tests_adverses.py
T1 lemme 13 sur des métriques rationnelles non entières (intégration exacte en β)
T2 théorème 14 contre un majorant de c_X (couverture minimale par cliques bidirigées)
T3 lemme 22 sur des graphes bipartis 3-réguliers aléatoires, partages exhaustifs
T4 construction du théorème 29 sur des formules adverses (variables d'un même horaire dans une clause)
T5 constantes et seuils recalculés (théorèmes 26 à 29, C13)
T6 proposition 30 pour n = 3, 4, 5
T7 proposition 18 : la conséquence « aucune fraction constante » selon le seuil s
"""
import itertools, math, random, sys
from fractions import Fraction as F
random.seed(930093)
ECHECS = []
def verdict(nom, ok, info=""):
    print(f"  [{'OK' if ok else 'ÉCHEC'}] {nom}" + (f" — {info}" if info else ""))
    if not ok: ECHECS.append(nom)

# ------------------------------------------------------------------ T1
def metrique_aleatoire(N, mode):
    if mode == "graphe":
        INF = None
        d = [[F(0) if i == j else None for j in range(N)] for i in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                if random.random() < 0.7:
                    w = F(random.randint(1, 40), random.randint(1, 7))
                    d[i][j] = d[j][i] = w
        for i in range(N):  # connexité
            j = (i + 1) % N
            if d[i][j] is None:
                d[i][j] = d[j][i] = F(random.randint(1, 40), 3)
        for k in range(N):
            for i in range(N):
                for j in range(N):
                    if d[i][k] is not None and d[k][j] is not None:
                        s = d[i][k] + d[k][j]
                        if d[i][j] is None or s < d[i][j]:
                            d[i][j] = s
        return d
    if mode == "grappes":  # deux grappes serrées, distances proches des seuils
        d = [[F(0)] * N for _ in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                same = (i < N // 2) == (j < N // 2)
                d[i][j] = d[j][i] = F(random.randint(1, 3), 2) if same else F(random.randint(18, 22), 2)
        return d
    if mode == "etoile":
        d = [[F(0)] * N for _ in range(N)]
        rayons = [F(0)] + [F(random.randint(1, 30), 4) for _ in range(N - 1)]
        for i in range(N):
            for j in range(i + 1, N):
                d[i][j] = d[j][i] = rayons[i] + rayons[j] if i and j else abs(rayons[i] - rayons[j])
        return d

def protege(d, perm, beta, x, rho):
    N = len(d)
    def centre(y):
        for p in perm:
            if d[y][p] <= beta:
                return p
    cx = centre(x)
    return all(centre(y) == cx for y in range(N) if d[x][y] <= rho)

def T1():
    print("T1 · lemme 13 (protection), métriques rationnelles non entières, toutes les permutations, β exact")
    cas = 0; pire = None; okii = okiii = okdiam = True
    for mode in ("graphe", "grappes", "etoile"):
        for _ in range(6):
            N = random.choice([4, 5, 6])
            d = metrique_aleatoire(N, mode)
            dvals = sorted({d[i][j] for i in range(N) for j in range(N)})
            diam = dvals[-1]
            for Delta in (diam / 2, diam, diam * F(3, 2), dvals[1] * 4 if len(dvals) > 1 else diam):
                if Delta <= 0: continue
                a, b = Delta / 4, Delta / 2
                for rho in sorted({F(0), Delta / 4, Delta / 8, Delta / 4 - F(1, 1000)} | {v for v in dvals if v <= Delta / 4}):
                    if rho < 0 or rho > Delta / 4: continue
                    for x in range(N):
                        g = lambda u: sum(1 for y in range(N) if d[x][y] <= u)
                        bps = {a, b}
                        for v in dvals:
                            for c in (v, v - rho, v + rho):
                                if a < c < b: bps.add(c)
                        bps = sorted(bps)
                        tot = F(0)
                        for lo, hi in zip(bps, bps[1:]):
                            mid = (lo + hi) / 2
                            cnt = 0
                            for perm in itertools.permutations(range(N)):
                                if protege(d, perm, mid, x, rho): cnt += 1
                            pcond = F(cnt, math.factorial(N))
                            if pcond < F(g(mid - rho), g(mid + rho)): okii = False
                            tot += pcond * (hi - lo)
                            # diamètre des morceaux ≤ 2β < Δ
                        P = tot / (b - a)
                        borne = (g(a - rho) / g(b + rho)) ** float(8 * rho / Delta)
                        borneN = N ** (-float(8 * rho / Delta))
                        cas += 1
                        if not (float(P) >= borne - 1e-12 and borne >= borneN - 1e-12): okiii = False
                        if rho > 0:
                            q = float(P) / borneN
                            if pire is None or q < pire[0]: pire = (q, mode, N, float(Delta), float(rho))
    verdict("(ii) conditionnel exact", okii)
    verdict("(iii) P ≥ (g(Δ/4−ρ)/g(Δ/2+ρ))^{8ρ/Δ} ≥ N^{−8ρ/Δ}", okiii, f"{cas} cas ; rapport minimal à N^(-8ρ/Δ) pour ρ > 0 : {pire[0]:.4f} ({pire[1]}, N={pire[2]})")

# ------------------------------------------------------------------ T2
def dist(x, y): return sum(1 for s, t in zip(x, y) if s != t)

def couverture_cliques(Bp, arc):
    # plus petite partition de Bp en cliques bidirigées (exhaustif, petit)
    n = len(Bp); best = [n]
    adj = [[i != j and arc(Bp[i], Bp[j]) and arc(Bp[j], Bp[i]) for j in range(n)] for i in range(n)]
    def rec(i, cliques):
        if len(cliques) >= best[0]: return
        if i == n: best[0] = len(cliques); return
        for c in cliques:
            if all(adj[i][j] for j in c):
                c.append(i); rec(i + 1, cliques); c.pop()
        cliques.append([i]); rec(i + 1, cliques); cliques.pop()
    rec(0, [])
    return best[0]

def T2():
    print("T2 · théorème 14 contre le majorant « couverture par cliques » (proposition 8 du cycle 89)")
    viol = 0; tests = 0; serre = None
    familles = []
    # familles adverses : boules serrées autour de deux centres (prop. 11 (iv)), cliques (prop. 11 (ii)), aléatoires
    for _ in range(150):
        r = random.choice([2, 3]); Q = random.choice([6, 8, 10, 12])
        mode = random.random()
        H = [tuple(random.randrange(r) for _ in range(Q)) for _ in range(random.randint(3, 6))]
        if mode < 0.4:
            # horaires concentrés en deux grappes éloignées
            c1 = tuple(random.randrange(r) for _ in range(Q)); c2 = tuple((v + 1) % r for v in c1)
            def pert(c):
                w = list(c)
                for t in random.sample(range(Q), random.randint(0, 2)): w[t] = random.randrange(r)
                return tuple(w)
            H = [pert(c1) for _ in range(3)] + [pert(c2) for _ in range(3)]
        X = list({(random.choice(H), random.choice(H)) for _ in range(random.randint(4, 11))})
        familles.append((r, Q, X))
    for r, Q, X in familles:
        S = {h for u in X for h in u}; N = len(S)
        for s in (F(1, 4), F(1, 2), F(1)):
            ms = math.ceil(s * Q)
            far = [u for u in X if dist(*u) >= ms]
            if not far: continue
            for R in range(1, 2 + ms // 4):
                if R - 1 > F(ms, 4) or R > Q: continue
                Bp = [u for u in X if dist(*u) >= R]
                arc = lambda u, w: dist(u[1], w[0]) <= R - 1
                hi = couverture_cliques(Bp, arc)
                borne = 0.5 * N ** (-8 * (R - 1) / ms) * len(far)
                tests += 1
                if borne > hi + 1e-12: viol += 1
                q = hi / borne
                if serre is None or q < serre[0]: serre = (q, R, ms, N, len(far), hi)
    verdict("½·N^{−8(R−1)/m_s}·|Far_s| ≤ couverture par cliques", viol == 0, f"{tests} cas, {viol} violation ; rapport minimal majorant/borne {serre[0]:.3f} (R={serre[1]}, m_s={serre[2]}, N={serre[3]}, |Far|={serre[4]}, couverture={serre[5]})")

# ------------------------------------------------------------------ T3
def bipartis_3_reguliers(n):
    # configuration : chaque clause prend 3 variables distinctes, chaque variable 3 fois
    while True:
        pts = [v for v in range(n) for _ in range(3)]; random.shuffle(pts)
        cl = [pts[3 * i:3 * i + 3] for i in range(n)]
        if all(len(set(c)) == 3 for c in cl): return cl

def sigma2(cl, n):
    BtB = [[0.0] * n for _ in range(n)]
    for c in cl:
        for v in c:
            for w in c: BtB[v][w] += 1
    # Jacobi
    A = [row[:] for row in BtB]
    for _ in range(100):
        off = sum(A[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        if off < 1e-22: break
        for p in range(n):
            for q in range(p + 1, n):
                if abs(A[p][q]) < 1e-14: continue
                th = (A[q][q] - A[p][p]) / (2 * A[p][q])
                t = (1 if th >= 0 else -1) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1); s = t * c
                for k in range(n):
                    akp, akq = A[k][p], A[k][q]
                    A[k][p] = c * akp - s * akq; A[k][q] = s * akp + c * akq
                for k in range(n):
                    apk, aqk = A[p][k], A[q][k]
                    A[p][k] = c * apk - s * aqk; A[q][k] = s * apk + c * aqk
    ev = sorted((A[i][i] for i in range(n)), reverse=True)
    return math.sqrt(max(ev[1], 0.0))

def T3():
    print("T3 · lemme 22 (accord ≤ M(2/r + σ₂/3)) sur des graphes bipartis 3-réguliers aléatoires, partages exhaustifs")
    ok = True; lignes = []
    for n in (6, 7, 8):
        for _ in range(3):
            cl = bipartis_3_reguliers(n); s2 = sigma2(cl, n); M = 3 * n
            for r in (3, 4):
                cap = (2 * n) // r
                best = 0
                for lab in itertools.product(range(r), repeat=n):
                    if any(lab.count(g) > cap for g in range(r)): continue
                    acc = sum(max(sum(1 for v in c if lab[v] == g) for g in range(r)) for c in cl)
                    best = max(best, acc)
                b = M * (2 / r + s2 / 3)
                ok &= best <= b + 1e-9
                lignes.append(f"n={n} r={r} σ₂={s2:.3f} accord {best}/{M} ≤ {b:.2f}")
    verdict("accord maximal ≤ M(2/r + σ₂/3)", ok, " ; ".join(lignes[::4]))

# ------------------------------------------------------------------ T4
def T4():
    print("T4 · construction du théorème 29 (tourniquet + clauses gloutonnes) sur des formules adverses")
    ok = True; lignes = []
    for (r, Q, n, mode) in [(3, 2, 900, "meme_horaire"), (4, 2, 1600, "meme_horaire"), (2, 3, 640, "meme_horaire"),
                            (3, 2, 900, "aleatoire"), (2, 4, 1600, "petites_clauses")]:
        H = list(itertools.product(range(r), repeat=Q)); N0 = len(H); D = N0 * N0
        a = [H[v % N0] for v in range(n)]
        if mode == "meme_horaire":   # clause (v, v+N0, v+2N0) : trois variables du même horaire
            occ = [0] * n; cl = []
            for v in range(n):
                trio = [v, (v + N0) % n, (v + 2 * N0) % n]
                if len(set(trio)) == 3 and all(occ[w] < 3 for w in trio):
                    cl.append(trio)
                    for w in trio: occ[w] += 1
        elif mode == "petites_clauses":
            cl = [[v] for v in range(n)] + [[v, (v + N0) % n] for v in range(n)]
        else:
            pts = [v for v in range(n) for _ in range(3)]; random.shuffle(pts)
            cl = [list(dict.fromkeys(pts[3 * i:3 * i + 3])) for i in range(n)]
        W = 3 * (-(-n // N0)); T = (3 * W) // N0 + 1
        charge = {}
        for c in cl:
            lignes_a = [a[v] for v in c]
            for dcand in H:
                if all(charge.get((la, dcand), 0) <= T - 1 for la in set(lignes_a)):
                    break
            else:
                ok = False; break
            for la in lignes_a:
                charge[(la, dcand)] = charge.get((la, dcand), 0) + 1
        h = max(charge.values())
        equil = all(sum(1 for v in range(n) if a[v][t] == g) <= 2 * n / r for t in range(Q) for g in range(r))
        ok &= equil and h <= T + 2
        lignes.append(f"{mode} (r,Q,n)=({r},{Q},{n}) : h={h} ≤ T+2={T+2}, n/D={n/D:.1f}")
    verdict("équilibre et h ≤ T + 2, même quand une clause répète un horaire de variable", ok, " ; ".join(lignes))

# ------------------------------------------------------------------ T5
def T5():
    print("T5 · constantes recalculées")
    ln2 = math.log(2); l3 = math.log2(3)
    # théorème 26
    for theta in (1 - (2 * math.sqrt(2) + 0.01) / 3, 1 - math.sqrt(2) / 3, 1.0):
        ctheta = 0.75 * l3 * theta; kappa = theta / (32 * ln2)
        verdict(f"θ={theta:.4f} : c_θ/κ² > 584", ctheta / kappa ** 2 > 584, f"{ctheta/kappa**2:.1f}")
    verdict("max (lnΛ)⁴/Λ < 4,7 ; max (lnΛ)²/Λ < 0,55", 256 / math.e ** 4 < 4.7 and 4 / math.e ** 2 < 0.55, f"{256/math.e**4:.4f}, {4/math.e**2:.4f}")
    # hypothèse n ≥ 32Λ/(θ lnΛ) en ℓ = log₂ n (et non en λ)
    theta = 1 - (2 * math.sqrt(2) + 0.01) / 3
    seuil = None
    for ell in range(2, 40):
        Lam = ln2 * (ell + 1)
        if 2 ** ell >= 32 * Lam / (theta * math.log(Lam)):
            seuil = ell; break
    ell = 10; Lam = ln2 * 11
    print(f"    θ≈0,0539 : à ℓ = log₂ n = 10, 32Λ/(θ lnΛ) = {32*Lam/(theta*math.log(Lam)):.0f} > 2^10 ; premier ℓ où l'hypothèse tient : {seuil}")
    verdict("l'hypothèse du théorème 26 « tient pour ℓ = log₂ n ≥ 10 » (texte de C13 et du § 4.3)", seuil is not None and seuil <= 10,
            "faux pour θ ≈ 0,0539 : il faut ℓ ≥ %d ; C13 parcourt en fait λ = log₂ log₂ n ∈ {10,…,128}" % seuil)
    for ell in (16, 2 ** 16):
        Lam = ln2 * (ell + 1)
        eT = theta / (32 * ln2) * math.log(Lam) ** 2 / Lam
        print(f"    ε_T(θ≈0,0539) à log₂ n = {ell} : {eT:.3e}")
    # théorème 27, 28
    verdict("(3/2)·log₂3 ≥ 2,377", 1.5 * l3 >= 2.377, f"{1.5*l3:.5f}")
    marge = 3 / (4 * math.sqrt(2)) - 0.5
    verdict("théorème 28 : 1/33 ≤ 3/(4√2) − ½ (marge réelle de l'hypothèse n ≥ 33/(βθ√(lnΛ/Λ)))", 1 / 33 <= marge,
            f"1/33 = {1/33:.6f}, 3/(4√2) − ½ = {marge:.6f} ; le texte dit « 1/n ≤ 0,03·βθ·√… », ce que l'hypothèse ne donne pas exactement")
    # théorème 29
    lam = 16.0; l = 2 ** lam
    A = math.sqrt(2 * (2 * ln2 + math.log(12) / lam) * (2 + 4 / lam) * l / (l - 2 * lam - 10))
    B = (2 + 4 / lam) / (math.sqrt(l) * (1 - (2 * lam + 10) / l))
    k1 = 3 * (A + B)
    verdict("κ₁/2 + 4,505/256 < 3,983", k1 / 2 + 4.505 / 256 < 3.983, f"{k1/2 + 4.505/256:.5f}")
    verdict("h ≤ 9n/D + 9/N₀ + 3 ≤ 9,03·n/D si N₀ ≥ 2 et n/D ≥ 256", 4.5 + 3 <= 0.03 * 256, f"7,5 ≤ {0.03*256:.2f}")
    verdict("T₂ : 18,06/12 = 1,505", abs(2 * 9.03 / 12 - 1.505) < 1e-12)
    # proposition 31
    verdict("prop. 31 : 2√(2·log₂3/6) > 1,45", 2 * math.sqrt(2 * l3 / 6) > 1.45, f"{2*math.sqrt(2*l3/6):.4f}")
    # proposition 32
    c = 4 / (1.1077 * ln2)
    verdict("prop. 32 : 4/(1,1077 ln 2) ≥ 5,209 ; 3√(4/(1,1077 ln 2)) ≥ 6,847 (arrondi : 3√5,209 = 6,84697) ; 6,843/ln2 > 9,8", c >= 5.209 and 3 * math.sqrt(c) >= 6.847 and 6.843 / ln2 > 9.8,
            f"{c:.5f} ; {3*math.sqrt(c):.5f} ; {6.843/ln2:.4f}")

# ------------------------------------------------------------------ T6
def T6():
    print("T6 · proposition 30 (r = ⌊n/3⌋) aux petites tailles")
    bad = [n for n in range(3, 12) if n // 3 < 2]
    verdict("r = ⌊n/3⌋ ≥ 2 pour tout n ≥ 3 (hypothèse de l'énoncé)", not bad, f"r = 1 pour n ∈ {bad} : choix hors modèle (r ≥ 2) ; r = max(2, ⌊n/3⌋) répare")

# ------------------------------------------------------------------ T7
def T7():
    print("T7 · proposition 18 : |Far_s| sur le cube recopié selon s (k = 40)")
    k = 40
    for s in (F(1, 4), F(1, 2), F(3, 4), F(9, 10)):
        p = sum(math.comb(k, j) for j in range(k + 1) if j >= s * k) / 2 ** k
        print(f"    s = {s} : |Far_s|/N² = P[Bin(k,½) ≥ sk] = {p:.3e}")
    verdict("|Far_s| ≥ N²/2 seulement pour s ≤ 1/2 : la conséquence « aucune borne p·|Far_s| au-delà de 1/√log N » n'est établie que pour s ≤ 1/2", True)

if __name__ == "__main__":
    print("CYC-0093 · tests adverses du contradicteur ; Python", sys.version.split()[0])
    for f in (T5, T6, T7, T3, T4, T2, T1):
        f()
    print(f"\nBilan : {len(ECHECS)} échec(s) : {ECHECS}")
