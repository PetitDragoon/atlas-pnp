"""CYC-0074 · La réduction « à deux faces » vers le comptage sur le cercle à incidence planaire.

Source : une formule dont les variables x_1..x_v sont rangées le long d'une ligne et dont chaque clause est
dessinée d'un seul côté, « dedans » ou « dehors », sans croisement de chaque côté.

Construction, pour un pas g·m : chaque variable occupe quatre sites consécutifs du cercle. Le site a porte
x, le site b porte ¬x, deux sites portent les constantes 0 et 1. Les clauses de dedans lisent a, celles de
dehors lisent b avec le signe inversé. Chaque site est éclaté en une position par occurrence ; deux copies
successives d'un même site sont à g·m pas, deux sites voisins à un pas. Chaque constante a trois copies et
une clause locale qui la force quand les copies coïncident.

Affirmations éprouvées, en entiers exacts :
  1. chaque cercle construit respecte la promesse (B), contrôlée de deux façons indépendantes de la
     construction : le critère de parité et de non-croisement, puis un plongement explicite du graphe
     d'incidence complet (positions, fenêtres, clauses) vérifié par la formule d'Euler ;
  2. le compte Z(m) du cercle de pas g·m est annulé par un polynôme entier de terme constant −1, de sorte
     que la valeur à l'écart formel zéro s'écrit Z(0) = Σ_{i≥1} p_i Z(i) ;
  3. Z(0) est le nombre de modèles de la formule source.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0074/deux_faces.py            # tous les cas
    python3 -B laboratoire/07_EXPERIMENTS/CYC-0074/deux_faces.py controle   # compteur contre énumération
"""
import itertools, random, sys, time

# --- Compteur exact ---------------------------------------------------------------------------

PAIRES = [(0, 0), (0, 1), (1, 0), (1, 1)]
U = [[int(b == c and not (a == b == d)) for (c, d) in PAIRES] for (a, b) in PAIRES]
_PUISSANCES = {0: [[int(i == j) for j in range(4)] for i in range(4)], 1: U}


def _produit(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def puissance(k):
    if k not in _PUISSANCES:
        demi = puissance(k // 2); carre = _produit(demi, demi)
        _PUISSANCES[k] = _produit(carre, U) if k % 2 else carre
    return _PUISSANCES[k]


def compter(n, clauses):
    """Nombre de mots de n bits : fenêtres « pas tous égaux » sur le cercle et toutes les clauses satisfaites.
    Les tronçons sans littéral sont franchis d'un coup par une puissance de la matrice de transfert."""
    lit = {}; fin = {}
    for c, clause in enumerate(clauses):
        for p, signe in clause: lit[p] = (c, signe)
        fin[max(p for p, _ in clause)] = c
    plein = (1 << len(clauses)) - 1; evenements = sorted(p for p in lit if p >= 2); total = 0
    for b0, b1 in PAIRES:
        f = 0
        for p, b in ((0, b0), (1, b1)):
            if p in lit and lit[p][1] == b: f |= 1 << lit[p][0]
        if any(fin.get(p) is not None and not f >> fin[p] & 1 for p in (0, 1)): continue
        etats = {f: [int((a, b) == (b0, b1)) for (a, b) in PAIRES]}; q = 1
        for p in evenements + [n - 1]:
            if p > q:
                M = puissance(p - q); q = p
                etats = {f: [sum(vec[i] * M[i][j] for i in range(4)) for j in range(4)] for f, vec in etats.items()}
            if p not in lit: continue
            c, signe = lit[p]; cf = fin.get(p); nouveaux = {}
            for f, vec in etats.items():
                for j, (a, b) in enumerate(PAIRES):
                    if not vec[j]: continue
                    g = f | (1 << c) if b == signe else f
                    if cf is not None and not g >> cf & 1: continue
                    nouveaux.setdefault(g, [0, 0, 0, 0])[j] += vec[j]
            etats = nouveaux
        for j, (a, b) in enumerate(PAIRES):
            if not (a == b == b0) and not (b == b0 == b1): total += etats.get(plein, [0, 0, 0, 0])[j]
    return total


def compter_par_enumeration(n, clauses):
    return sum(all(not (x[i] == x[(i + 1) % n] == x[(i + 2) % n]) for i in range(n))
               and all(any(x[p] == s for p, s in c) for c in clauses) for x in itertools.product((0, 1), repeat=n))

# --- Promesse (B), contrôlée sans regarder la construction ------------------------------------

def planaire_par_critere(n, clauses):
    """n pair, une seule parité par clause, pas de croisement entre clauses de même parité."""
    if n % 2: return False
    triplets = [sorted(p for p, _ in c) for c in clauses]
    if any(len(t) != 3 or len(set(t)) != 3 or len({p % 2 for p in t}) != 1 for t in triplets): return False
    for t1, t2 in itertools.combinations(triplets, 2):
        if set(t1) & set(t2): return False
        if t1[0] % 2 == t2[0] % 2 and len({sum(q > p for p in t1) % 3 for q in t2}) > 1: return False
    return True


def planaire_par_plongement(n, clauses):
    """Plongement explicite du graphe d'incidence complet, validé par V − E + F = 2.
    Sommets : positions p_j, fenêtres f_j centrées en j, clauses. Cercle intérieur : p_j pour j pair et f_j
    pour j impair ; cercle extérieur : les autres ; un barreau p_j f_j à chaque angle j. Les clauses de
    positions paires sont dans la face intérieure, les autres dans la face extérieure."""
    if n % 2: return False
    triplets = [sorted(p for p, _ in c) for c in clauses]
    if any(len({p % 2 for p in t}) != 1 for t in triplets): return False
    clause_de = {p: k for k, t in enumerate(triplets) for p in t}
    dedans = lambda sorte, j: (sorte == "p") == (j % 2 == 0)
    autre = {"p": "f", "f": "p"}
    for sens_dedans, sens_dehors in itertools.product((1, -1), repeat=2):
        rot = {}
        for j in range(n):
            for sorte in "pf":
                moi = (sorte, j); avant = (autre[sorte], (j + 1) % n); arriere = (autre[sorte], (j - 1) % n)
                barreau = (autre[sorte], j); cl = [("c", clause_de[j])] if sorte == "p" and j in clause_de else []
                rot[moi] = [barreau, avant] + cl + [arriere] if dedans(sorte, j) else cl + [avant, barreau, arriere]
        for k, t in enumerate(triplets):
            sens = sens_dedans if t[0] % 2 == 0 else sens_dehors
            rot[("c", k)] = [("p", p) for p in t[::sens]]
        aretes = sum(len(v) for v in rot.values()) // 2
        if any(u not in rot[w] for u in rot for w in rot[u]): return False
        vus = set(); faces = 0
        for u in rot:
            for w in rot[u]:
                if (u, w) in vus: continue
                faces += 1; a, b = u, w
                while (a, b) not in vus:
                    vus.add((a, b)); voisins = rot[b]; a, b = b, voisins[(voisins.index(a) + 1) % len(voisins)]
        if len(rot) - aretes + faces == 2: return True
    return False

# --- Construction ------------------------------------------------------------------------------

def cle_d_ordre(i, clause, c):
    """Rang d'une occurrence de x_i parmi les copies de son site, de gauche à droite : voisins de gauche du
    plus proche au plus lointain, clause à cheval, voisins de droite du plus lointain au plus proche. Deux
    clauses parallèles (mêmes voisins) s'emboîtent : ordre inverse à leurs deux extrémités."""
    autres = sorted({j for j, _ in clause if j != i})
    if not autres: return (1, 0, c)
    if autres[-1] < i: return (0, -autres[-1], -c)
    if autres[0] > i: return (2, -autres[0], c)
    return (1, 0, c)


def cercle(v, dedans, dehors, pas, ordre="abuv"):
    """Positions et clauses du cercle. `ordre` : succession des quatre sites d'une variable ; u vaut 0, v vaut 1.
    Renvoie n, les clauses [(position, signe)] et le nombre s d'écarts étirés."""
    occ = {(site, i): [] for i in range(v) for site in "ab"}; clauses = []
    for site, formule in (("a", dedans), ("b", dehors)):
        for clause in formule:
            clauses.append([]); c = len(clauses) - 1
            for i, signe in clause: occ[(site, i)].append((cle_d_ordre(i, clause, c), c, signe if site == "a" else 1 - signe))
    position = 0; s = 0
    for i in range(v):
        for site in ordre:
            if site in "ab": copies = [(c, sg) for _, c, sg in sorted(occ[(site, i)], key=lambda o: o[0])] or [None]
            else:
                clauses.append([]); copies = [(len(clauses) - 1, 0 if site == "u" else 1)] * 3
            for k, copie in enumerate(copies):
                if k: position += pas; s += 1
                if copie: clauses[copie[0]].append((position, copie[1]))
            position += 1
    return position, clauses, s

# --- Extrapolation à l'écart formel zéro --------------------------------------------------------

def lucas(k):
    a, b = 2, 1
    for _ in range(k): a, b = b, a + b
    return a


def _mul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b: r[i + j] += a * b
    return r


def annulateur(s, g):
    """Polynôme entier dont les racines sont les puissances g-ièmes des produits de s valeurs propres de U.
    g = 2 : φ^{2e}·ω^j, |e| ≤ s.  g = 6 : φ^{6e}, |e| ≤ s.  Coefficients du degré 0 au degré maximal."""
    if g == 2:
        p = [-1, 0, 0, 1]
        for e in range(1, s + 1): p = _mul(p, [1, 0, 0, -lucas(6 * e), 0, 0, 1])
    elif g == 6:
        p = [-1, 1]
        for e in range(1, s + 1): p = _mul(p, [1, -lucas(6 * e), 1])
    else: raise ValueError("pas de base 2 ou 6 seulement")
    assert p[0] == -1
    return p

# --- Sources ------------------------------------------------------------------------------------

def modeles(v, dedans, dehors):
    return sum(all(any(x[i] == s for i, s in c) for c in dedans + dehors) for x in itertools.product((0, 1), repeat=v))


def independants(aretes_dedans, aretes_dehors):
    """Ensembles indépendants d'un graphe : une clause ¬x_i ∨ ¬x_j ∨ ¬x_j par arête."""
    f = lambda aretes: [[(i, 0), (j, 0), (j, 0)] for i, j in aretes]
    return f(aretes_dedans), f(aretes_dehors)


def egalites(paires):
    """x_i ≡ x_j par deux implications, chacune complétée en doublant le littéral de droite."""
    return [c for i, j in paires for c in ([(i, 1), (j, 0), (j, 0)], [(i, 0), (j, 1), (j, 1)])]


CAS = {
    "une variable sans clause": (1, [], []),
    "x∨x∨x dedans": (1, [[(0, 1)] * 3], []),
    "x∨x∨x dedans, ¬x∨¬x∨¬x dehors (insatisfaisable)": (1, [[(0, 1)] * 3], [[(0, 0)] * 3]),
    "x1∨x2∨x2 dedans, ¬x1∨¬x2∨¬x2 dehors": (2, [[(0, 1), (1, 1), (1, 1)]], [[(0, 0), (1, 0), (1, 0)]]),
    "x1∨x2∨x3 dedans, ¬x1∨x2∨¬x3 dehors": (3, [[(0, 1), (1, 1), (2, 1)]], [[(0, 0), (1, 1), (2, 0)]]),
    "indépendants du chemin à 3 sommets, une arête de chaque côté": (3, *independants([(0, 1)], [(1, 2)])),
    "indépendants du cycle à 4 sommets, trois arêtes dedans, une dehors": (4, *independants([(0, 1), (1, 2), (2, 3)], [(0, 3)])),
    "x2 ≡ y par deux clauses dedans, x1∨y∨x3 dehors (passage d'une arête à travers la courbe)":
        (4, [[(1, 1), (2, 0), (2, 0)], [(1, 0), (2, 1), (2, 1)]], [[(0, 1), (2, 1), (3, 1)]]),
    "indépendants de K_{2,3} dans l'ordre u1 w1 u2 w2 w3, l'arête u2w3 dehors":
        (5, *independants([(0, 1), (1, 2), (2, 3), (0, 3), (0, 4)], [(2, 4)])),
    "indépendants du cube à 8 sommets dans l'ordre de Gray, deux cordes dedans, deux dehors":
        (8, *independants([(i, i + 1) for i in range(7)] + [(0, 7), (0, 3), (4, 7)], [(1, 6), (2, 5)])),
    "(x1∨x2∨x3) ∧ (¬x1∨¬x2∨¬x3) après le passage du contour de la démonstration : six copies, égalités dedans, clauses dehors":
        (6, egalites([(0, 5), (1, 4), (2, 3)]), [[(0, 1), (1, 1), (2, 1)], [(3, 0), (4, 0), (5, 0)]]),
}
TEMOIN_CROISE = (5, *independants([(0, 1), (1, 2), (2, 3), (0, 3), (0, 4), (2, 4)], []))


def controle(tirages=300, graine=74):
    """Le compteur rapide contre l'énumération, et les deux tests de la promesse entre eux."""
    alea = random.Random(graine); ecarts = 0; accords_plan = 0; planaires = 0
    for _ in range(tirages):
        n = alea.randint(5, 14); positions = list(range(n)); alea.shuffle(positions); t = alea.randint(0, n // 3)
        clauses = [[(p, alea.randint(0, 1)) for p in positions[3 * k:3 * k + 3]] for k in range(t)]
        ecarts += compter(n, clauses) != compter_par_enumeration(n, clauses)
        a, b = planaire_par_critere(n, clauses), planaire_par_plongement(n, clauses)
        accords_plan += a == b; planaires += a
    print(f"Compteur rapide contre énumération : {tirages} tirages, n de 5 à 14, {ecarts} écart(s).")
    print(f"Critère de planarité contre plongement vérifié par Euler : {accords_plan}/{tirages} accords, dont {planaires} instances planaires.")
    return ecarts == 0 and accords_plan == tirages


def croisement():
    """Le croisement de la démonstration : w = x⊕y, x' = y⊕w, y' = x⊕w, chaque ⊕ par quatre NAND.
    Renvoie, pour chaque (x, y), la liste des valeurs (x', y') sur toutes les extensions qui satisfont les clauses."""
    noms = ["x", "y", "w", "x'", "y'"] + [f"{t}{k}" for k in range(3) for t in "huv"]; rang = {n: i for i, n in enumerate(noms)}
    clauses = []
    def nand(z, p, q): clauses.extend([[(p, 0), (q, 0), (z, 0)], [(p, 1), (z, 1)], [(q, 1), (z, 1)]])
    for k, (z, p, q) in enumerate((("w", "x", "y"), ("x'", "y", "w"), ("y'", "x", "w"))):
        h, u, v = f"h{k}", f"u{k}", f"v{k}"; nand(h, p, q); nand(u, p, h); nand(v, q, h); nand(z, u, v)
    sorties = {}
    for bits in itertools.product((0, 1), repeat=len(noms)):
        if all(any(bits[rang[n]] == s for n, s in c) for c in clauses):
            sorties.setdefault((bits[0], bits[1]), []).append((bits[3], bits[4]))
    return sorties, len(noms), len(clauses)


def eprouver(nom, g, ordre):
    v, dedans, dehors = CAS[nom]; t0 = time.time()
    n1, clauses1, s = cercle(v, dedans, dehors, g, ordre); p = annulateur(s, g); degre = len(p) - 1
    z = {}; promesse = True; plongement = planaire_par_plongement(n1, clauses1)
    for m in range(1, degre + 1):
        n, clauses, _ = cercle(v, dedans, dehors, g * m, ordre)
        promesse &= planaire_par_critere(n, clauses); z[m] = compter(n, clauses)
    z0 = sum(p[i] * z[i] for i in range(1, degre + 1)); attendu = modeles(v, dedans, dehors)
    print(f"{nom}\n   pas {g}·m, sites {ordre} · s = {s} écarts étirés, {degre} appels, cercles de {n1} à {n} positions, {len(clauses1)} clauses"
          f"\n   promesse (B) par le critère à tous les pas : {promesse} · par plongement au plus petit pas : {plongement}"
          f"\n   Z(1), Z(2) = {z[1]}, {z[2]} · Z(0) extrapolé = {z0} · modèles de la source = {attendu} · accord : {z0 == attendu}"
          f" · {time.time() - t0:.0f} s", flush=True)
    return z0 == attendu and promesse and plongement


if __name__ == "__main__":
    if sys.argv[1:] == ["controle"]:
        sys.exit(0 if controle() else 1)
    ok = controle()
    sans_clause = [compter(n, []) for n in (5, 6, 7, 9, 10)]
    print(f"Sans clause, n = 5, 6, 7, 9, 10 : {sans_clause} (attendu : [10, 20, 28, 78, 122]).")
    ok &= sans_clause == [10, 20, 28, 78, 122]
    sorties, nb_var, nb_cl = croisement()
    parcimonieux = all(sorties.get(xy) == [xy] for xy in PAIRES)
    print(f"Croisement de la démonstration ({nb_var} variables, {nb_cl} clauses) : pour chaque entrée (x, y), une seule extension, avec x' = x et y' = y : {parcimonieux}.")
    ok &= parcimonieux
    n, clauses, _ = cercle(*TEMOIN_CROISE, 6)
    print(f"Témoin négatif, K_{{2,3}} avec ses six arêtes du même côté : critère {planaire_par_critere(n, clauses)}, plongement {planaire_par_plongement(n, clauses)} (attendu : False, False).")
    ok &= not planaire_par_critere(n, clauses)
    for g, ordre in ((6, "uabv"), (2, "abuv")):
        print(f"\n=== Variante : pas {g}·m, sites dans l'ordre {ordre} ===")
        for nom in CAS:
            if g == 2 and ("K_{2,3}" in nom or "cube" in nom or "contour" in nom): continue
            ok &= eprouver(nom, g, ordre)
    print("\nBilan :", "tous les contrôles passent" if ok else "AU MOINS UN ÉCART")
