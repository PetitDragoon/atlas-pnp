"""CYC-0093, explorateur B : question 1 (lemmes L1 à L7).

Contrôles exacts :
  E1  L1 : moyenne sur tous les xi = somme des rho_2 (fractions exactes)
  E2  L2 : ceil(somme rho_2) <= plus grand ensemble acyclique <= couverture par cliques,
           et valeurs exactes connues (cycle 89)
  E3  L3 : monotonie de rho_2 en m
  E4  L4 : encadrement e^{-R^2/m} >= rho_2 >= e^{-R^2/(m-R+1)}/(2 sqrt m) et formes sans facteur polynomial
  E5  L5 : tirage équilibré : identité sur toutes les étiquettes, comparaison, contre-exemple, exposants
  E6  L6 : K équilibrés : fraction des paires éloignées, comparaison au théorème 19 du cycle 89
  E7  L7 : cube binaire recopié
  E8  grille des bornes de la question 1
"""
import sys, time
from commun import *

random.seed(20261208)
t0 = time.time()
ok_global = True


def verif(cond, msg):
    global ok_global
    if not cond:
        ok_global = False
        print("  ÉCHEC :", msg)
    return cond


def ln_frac(F):
    return log(F.numerator) - log(F.denominator)


# ---------------------------------------------------------------- E1
print("E1 · L1 : moyenne exacte sur tous les tirages xi")
nb = 0
for (r, Q) in [(2, 2), (2, 3), (3, 2), (3, 3), (4, 2)]:
    H = list(product(range(r), repeat=Q))
    parties = [frozenset(s) for k in range(r + 1) for s in combinations(range(r), k)]
    tirages = list(product(parties, repeat=Q))
    for essai in range(4):
        X = list({(random.choice(H), random.choice(H)) for _ in range(random.randint(3, 9))})
        for R in range(1, Q + 1):
            total = Fraction(0)
            for xi in tirages:
                phi = lambda x: sum(1 for t in range(Q) if x[t] in xi[t])
                total += compte_potentiel(X, phi, R)
            moyenne = total / len(tirages)
            attendu = sum(rho2(dist(a, d), R) for a, d in X)
            verif(moyenne == attendu, f"L1 r={r} Q={Q} R={R} X={X}")
            nb += 1
    # 1-lipschitz de phi_xi
    for xi in random.sample(tirages, min(50, len(tirages))):
        phi = lambda x: sum(1 for t in range(Q) if x[t] in xi[t])
        for x in H:
            for y in H:
                verif(abs(phi(x) - phi(y)) <= dist(x, y), "lipschitz")
print(f"  {nb} égalités exactes contrôlées")

# ---------------------------------------------------------------- E2
print("E2 · L2 : borne <= plus grand acyclique <= couverture par cliques ; valeurs exactes")
nb = 0
for (r, Q) in [(2, 3), (3, 2), (2, 4), (3, 3)]:
    H = list(product(range(r), repeat=Q))
    for essai in range(25):
        X = list({(random.choice(H), random.choice(H)) for _ in range(random.randint(4, 13))})
        for R in range(1, Q + 1):
            if len(Bprime(X, R)) > 13:
                continue
            s = sum(rho2(dist(a, d), R) for a, d in X)
            L2 = ceil(s)
            acy = max_acyclique(X, R)
            cl = min_couverture_cliques(X, R)
            verif(L2 <= acy <= cl, f"L2 {r},{Q},{R}: {L2} {acy} {cl}")
            nb += 1
print(f"  {nb} ensembles X contrôlés")

# valeurs exactes connues
# (a) proposition 18 (iv) du cycle 89 : r = 4, K = mots de poids 2 de {0,1}^4, R = 3, c = 1
K = [x for x in product((0, 1), repeat=4) if sum(x) == 2]
X = [(a, d) for a in K for d in K]
s = sum(rho2(dist(a, d), 3) for a, d in X)
print(f"  témoin 1/36 : somme rho_2 = {s} = {float(s):.4f}, ceil = {ceil(s)}, c_X = 1 (exact, cycle 89)")
verif(ceil(s) == 1, "témoin 1/36")
# (b) c(2,3,2) = 8, c(2,4,3) = 10, c(2,Q,Q) = 1, c(2,Q,1) = (D - sqrt D)/2
for (Q, R, c_exact) in [(3, 2, 8), (4, 3, 10), (3, 3, 1), (4, 4, 1), (3, 1, 28), (4, 1, 120)]:
    H = list(product((0, 1), repeat=Q))
    s = sum(rho2(dist(a, d), R) for a in H for d in H)
    pot = len(H) ** 2 * rho2(Q, R)
    print(f"  r=2 Q={Q} R={R} : somme rho_2 = {float(s):.3f}, potentiel H = {float(pot):.3f}, c exact = {c_exact}")
    verif(ceil(s) <= c_exact, "valeur exacte")
# (c) grappes et codes (théorème 17) : code ternaire x1+x2+x3 = 0 mod 3, R = 2 : c = 36
K = [x for x in product(range(3), repeat=3) if sum(x) % 3 == 0]
X = [(a, d) for a in K for d in K]
s = sum(rho2(dist(a, d), 2) for a, d in X)
print(f"  code ternaire (9 mots, distance 2), R=2 : somme rho_2 = {float(s):.3f}, c exact = 36")
verif(ceil(s) <= 36, "code")

# ---------------------------------------------------------------- E3
print("E3 · L3 : rho_2(m+1, R) >= rho_2(m, R), et l'identité de l'écart")
nb = 0
for m in range(0, 151):
    for R in range(1, m + 3):
        a, b = rho2(m, R), rho2(m + 1, R)
        # identité : rho_2(m+1,R) - rho_2(m,R) = (P[S=m+R-1] - P[S=m+R])/4, S ~ Bin(2m,1/2)
        pS = lambda k: Fraction(comb(2 * m, k), 4 ** m) if 0 <= k <= 2 * m else Fraction(0)
        verif(b - a == (pS(m + R - 1) - pS(m + R)) / 4, f"identité L3 m={m} R={R}")
        verif(b >= a, f"monotonie m={m} R={R}")
        nb += 1
print(f"  {nb} couples (m, R) contrôlés")

# ---------------------------------------------------------------- E4
print("E4 · L4 : e^{-R^2/m} >= rho_2(m,R) >= e^{-R^2/(m-R+1)}/(2 sqrt m), 1 <= R <= m")
nb = 0
pire_bas = 0.0
for m in range(1, 301):
    num = 0
    queue = [0] * (2 * m + 2)
    acc = 0
    for k in range(2 * m, -1, -1):
        acc += comb(2 * m, k)
        queue[k] = acc
    for R in range(1, m + 1):
        lr = log(queue[m + R]) - m * log(4)
        haut = -R * R / m
        bas = -R * R / (m - R + 1) - log(2 * sqrt(m))
        verif(lr <= haut + 1e-9, f"Hoeffding m={m} R={R}")
        verif(lr >= bas - 1e-9, f"L4 bas m={m} R={R}")
        if m >= 16:
            if R <= sqrt(m):
                verif(lr >= -64 / 9 - log(2) - 1e-9, f"4c petit R m={m} R={R}")
            if sqrt(m) <= R <= m / 4:
                verif(lr >= -8 * R * R / m - log(2) - 1e-9, f"4c m={m} R={R}")
        nb += 1
print(f"  {nb} couples (m, R), m <= 300, contrôlés (logarithmes en flottant de grands entiers exacts)")
print("  exposant effectif ln(1/rho_2)/(R^2/m) pour m = 1000 :")
m = 1000
acc = 0
queue = {}
for k in range(2 * m, -1, -1):
    acc += comb(2 * m, k)
    queue[k] = acc
for R in (32, 64, 128, 250, 500):
    lr = log(queue[m + R]) - m * log(4)
    print(f"    R={R:4d} : {(-lr) / (R * R / m):.4f}   (borne basse de L4 : {(R*R/(m-R+1) + log(2*sqrt(m)))/(R*R/m):.4f})")

# ---------------------------------------------------------------- E5
print("E5 · L5 : tirage équilibré (parties de taille floor(r/2))")
# (a) identité sur toutes les étiquettes
nb = 0
for r in range(2, 6):
    p = Fraction(r // 2, r)
    pi = pi_equilibre(r)
    for Q in range(1, 6):
        N = r ** Q
        loi = [Fraction(comb(Q, j)) * p ** j * (1 - p) ** (Q - j) for j in range(Q + 1)]
        for R in range(1, Q + 1):
            PY = sum(loi[i] * loi[j] for i in range(Q + 1) for j in range(Q + 1) if i - j >= R)
            somme = sum(N * comb(Q, m) * (r - 1) ** m * rho_pi(m, R, pi) for m in range(Q + 1))
            verif(N * N * PY == somme, f"identité équilibrée r={r} Q={Q} R={R}")
            nb += 1
print(f"  (a) D·P[Y - Y' >= R] = moyenne équilibrée : {nb} égalités exactes (r = 2..5, Q <= 5)")
# énumération directe : chaque xi de tailles floor(r/2) donne exactement D·P[Y-Y'>=R]
for (r, Q) in [(3, 2), (4, 2), (2, 3), (3, 3)]:
    H = list(product(range(r), repeat=Q))
    p = Fraction(r // 2, r)
    loi = [Fraction(comb(Q, j)) * p ** j * (1 - p) ** (Q - j) for j in range(Q + 1)]
    parties = [frozenset(s) for s in combinations(range(r), r // 2)]
    for R in range(1, Q + 1):
        PY = sum(loi[i] * loi[j] for i in range(Q + 1) for j in range(Q + 1) if i - j >= R)
        for xi in product(parties, repeat=Q):
            phi = lambda x: sum(1 for t in range(Q) if x[t] in xi[t])
            cnt = sum(1 for a in H for d in H if phi(d) - phi(a) >= R)
            verif(cnt == len(H) ** 2 * PY, "chaque xi équilibré")
print("  (a') chaque tirage équilibré donne exactement D·P[Y - Y' >= R] (énumération r=3,4 Q=2 ; r=2,3 Q=3)")
# (b) comparaison
print("  (b) comparaison rho_pi(m,R) (équilibré) et rho_2(m,R) (indépendant), m <= 30 :")
for r in range(2, 9):
    pi = pi_equilibre(r)
    pires = []
    nb_moins = 0
    tot = 0
    for m in range(1, 31):
        for R in range(1, m + 1):
            a, b = rho_pi(m, R, pi), rho2(m, R)
            tot += 1
            if a < b:
                nb_moins += 1
                if len(pires) < 3:
                    pires.append((m, R, a, b))
    print(f"    r={r} pi={pi} : équilibré < indépendant dans {nb_moins}/{tot} cas ; premiers : "
          + ", ".join(f"(m={m},R={R}: {a} < {b})" for m, R, a, b in pires))
# (c) exposants
print("  (c) exposant ln(1/rho)/(R^2/m) pour m = 400 (attendu : 1/(4 pi) pour l'équilibré, 1 pour l'indépendant)")
m = 400
for r in (2, 3, 4, 6, 10):
    pi = pi_equilibre(r)
    ligne = []
    for R in (40, 80, 120):
        a = rho_pi(m, R, pi)
        ligne.append(f"R={R}: {(-ln_frac(a)) / (R * R / m):.3f}")
    print(f"    r={r:2d} 1/(4pi)={float(1 / (4 * pi)):.3f} : " + " ; ".join(ligne))
for R in (40, 80, 120):
    print(f"    indépendant R={R}: {(-ln_frac(rho2(m, R))) / (R * R / m):.3f}")
# (d) r = 2 : borne explicite rho_{1/2}(m,R) >= e^{-(R+2)^2/(2(m-R-1))}/sqrt(2m), 1 <= R <= m-3
nb = 0
for m in range(4, 201):
    for R in range(1, m - 2):
        a = Fraction(sum(comb(m, k) for k in range(-(-(m + R) // 2), m + 1)), 2 ** m)
        verif(a == rho_pi(m, R, Fraction(1, 2)) if m <= 40 else True, "rho_1/2 formule")
        verif(ln_frac(a) >= -(R + 2) ** 2 / (2 * (m - R - 1)) - log(sqrt(2 * m)) - 1e-9, f"r=2 borne m={m} R={R}")
        nb += 1
print(f"  (d) borne explicite r = 2 : {nb} couples contrôlés")

# ---------------------------------------------------------------- E6
print("E6 · L6 : K équilibrés")


def K_equilibre(r, Q, taille):
    """K de 'taille' mots ; à chaque position, chaque lettre apparaît taille/r fois (taille multiple de r)."""
    while True:
        colonnes = []
        for t in range(Q):
            col = [g for g in range(r) for _ in range(taille // r)]
            random.shuffle(col)
            colonnes.append(col)
        K = [tuple(colonnes[t][i] for t in range(Q)) for i in range(taille)]
        if len(set(K)) == taille:
            return K


for (r, Q, taille) in [(3, 12, 60), (3, 30, 90), (4, 24, 80), (5, 20, 100), (8, 16, 80)]:
    K = K_equilibre(r, Q, taille)
    for t in range(Q):
        for g in range(r):
            verif(sum(1 for x in K if x[t] == g) <= 2 * len(K) / r, "équilibre")
    D = [dist(a, d) for a in K for d in K]
    moy = Fraction(sum(D), len(D))
    m6 = -(-Q // 6)
    frac = Fraction(sum(1 for x in D if x >= m6), len(D))
    verif(moy >= Q * (1 - Fraction(2, r)), "distance moyenne")
    verif(frac >= Fraction(1, 5), "fraction 1/5")
    lignes = []
    for R in sorted({1, max(1, int(0.5 * sqrt(Q * (1 - 2 / r)))), max(1, m6 // 2), m6}):
        L6 = Fraction(len(K) ** 2, 5) * rho2(m6, R)
        L2 = sum(rho2(x, R) for x in D)
        th19 = (1 - Fraction(2, r)) * len(K) ** 2 / (16 * Q) if R <= 0.5 * sqrt(Q * (1 - 2 / r)) else None
        verif(L2 >= L6, "L2 >= L6")
        lignes.append(f"R={R}: L2={float(L2)/len(K)**2:.4f}, L6={float(L6)/len(K)**2:.4f}, th.19="
                      + (f"{float(th19)/len(K)**2:.4f}" if th19 is not None else "hors plage"))
    print(f"  r={r} Q={Q} |K|={len(K)} : dist. moyenne/Q = {float(moy)/Q:.3f} (>= {1-2/r:.3f}), "
          f"fraction dist >= ceil(Q/6) = {float(frac):.3f} (>= 0.2)")
    print("     (bornes divisées par |K|^2) " + " ; ".join(lignes))

# ---------------------------------------------------------------- E7
print("E7 · L7 : cube binaire recopié, k = 4 (N = 16 horaires), Q = 4, 8, 16, 64, 256")
c_connu = {1: (120, 120), 2: (37, 48), 3: (10, 10), 4: (1, 1)}  # (min, max) de c(2,4,R')
# vérification de l'encadrement de c(2,4,2) : 37 = potentiel H, 48 = cliques (prop. 8 (i))
verif(16 * 16 * rho2(4, 2) == 37, "potentiel c(2,4,2)")
k = 4
cube = list(product((0, 1), repeat=k))
from collections import Counter
cnt_delta = Counter(dist(a, d) for a in cube for d in cube)
for Q in (4, 8, 16, 64, 256):
    b = Q // k
    lignes = []
    for t in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1)):
        R = int(t * Q)
        if R < 1:
            continue
        Rp = -(-R // b)
        L2 = sum(cnt_delta[dl] * rho2(b * dl, R) for dl in cnt_delta)
        cmin, cmax = c_connu[Rp]
        verif(ceil(L2) <= cmin, "L2 <= c")
        verif(L2 <= 256 * exp(-R * R / Q) + 1e-12, "L2 <= N^2 e^{-t^2 Q}")
        lignes.append(f"t={t}: R={R}, R'={Rp}, L2={float(L2):.3g}, c in [{cmin},{cmax}]")
    print(f"  Q={Q:3d} : " + " ; ".join(lignes))
print("  -> à t fixé, la borne L2 décroît comme e^{-t^2 Q} alors que c_X = c(2, 4, ceil(tk)) ne dépend pas de Q.")

# ---------------------------------------------------------------- E8
print("E8 · grille des bornes de la question 1 : rho_2(m,R) exact et ses minorants (m, R)")
print("   m    R   rho_2 exact      L4 (2 sqrt m)     L4' (sans poly)   Hoeffding e^{-R^2/m}")
for m in (16, 64, 256, 1024):
    for R in sorted({1, int(sqrt(m)) // 2, int(sqrt(m)), m // 8, m // 4, m // 2}):
        if R < 1:
            continue
        rr = rho2(m, R)
        b1 = exp(-R * R / (m - R + 1)) / (2 * sqrt(m))
        if R <= sqrt(m):
            b2 = exp(-64 / 9) / 2
        elif R <= m / 4:
            b2 = exp(-8 * R * R / m) / 2
        else:
            b2 = float('nan')
        print(f"  {m:5d} {R:4d}   {float(rr):.4e}     {b1:.4e}        {b2:.4e}        {exp(-R*R/m):.4e}")

print(f"\nTous les contrôles de q1 : {'OK' if ok_global else 'ÉCHEC'} ({time.time()-t0:.1f} s)")
