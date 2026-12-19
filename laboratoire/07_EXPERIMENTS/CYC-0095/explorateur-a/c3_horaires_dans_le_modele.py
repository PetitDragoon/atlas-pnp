"""C3 · Le schéma par horaires écrit en coordonnées de variables, condition (3), rho_t.

Pour de petites instances (Heawood n = 7, double revêtement de Petersen n = 10),
des horaires tirés au hasard et M0 = V0 f(W0) restreinte aux étiquettes employées
(f de Lagrange sur une fenêtre de R entiers, cycle 89, proposition 10), ou M0 = 0 :
 - on construit P_{e,v}(T) en coordonnées de variables (copies, variables répétées) ;
 - on vérifie (a) : P(0) = e_v, deg <= R - 1 ; et (3) avec les espaces R^C_{t,g}
   engendrés par les mesures C appliquées à chaque copie puis restreintes ;
 - on calcule rho^C_t = somme_g dim R^C_{t,g}, rho^min_t (espaces minimaux),
   la borne somme_g min(h c, |S_{t,g}|), et r h c (c = rang(I_X - M0)) ;
 - on compte les occurrences dont le coefficient propre diffère de
   1 - M0[u,u] + M0[u,u] phi_{u,u}(T) ;
 - exemple limite M0 = I_X sur des horaires où toutes les étiquettes ont au plus
   R - 1 désaccords.
Tout est exact (fractions). Usage : python3 -B c3_horaires_dans_le_modele.py
"""
import itertools
import random
from fractions import Fraction as Fr
from outils import pnorm, padd, pmul, pscal, peval, pdeg, rang, prod_facteurs

random.seed(95003)

fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
pa = [(i, (i + 1) % 5) for i in range(5)] + [(i, i + 5) for i in range(5)] + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
vois = {v: set() for v in range(10)}
for a, b in pa:
    vois[a].add(b)
    vois[b].add(a)
petersen = [tuple(sorted(vois[w])) for w in range(10)]


def lagrange_f(R, fen):
    """f de degré <= R-1 avec f(j) = (-1)^j sur la fenêtre fen (R entiers)."""
    f = [Fr(0)]
    for j in fen:
        base = [Fr(1)]
        for i in fen:
            if i != j:
                base = pmul(base, [Fr(-i, j - i), Fr(1, j - i)])
        f = padd(f, pscal((-1) ** j, base))
    return f


def V0fW0(r, Q, f):
    """Coefficients de V0 f(W0) sur B = ([r]x[r])^Q, par la base propre du cycle 89 :
    on calcule l'action sur e_w comme somme sur les sous-ensembles d'échanges."""
    # W0 = somme_s (I - Pi_s)/2 ; V0 = prod_s Pi_s. On développe f(W0) = somme_k f_k W0^k
    # en utilisant que V0 f(W0) = somme_{S} coef(S) Pi_S, coef dépendant de |S| seulement.
    # Sur un vecteur propre de poids j : V0 f(W0) = (-1)^j f(j). Avec Pi_S = prod_{s in S} Pi_s,
    # Pi_S vaut (-1)^{|S cap T|} sur le vecteur de positions antisymétriques T.
    # On cherche g(k) tel que somme_k g(k) somme_{|S|=k} (-1)^{|S cap T|} = (-1)^{|T|} f(|T|)
    # pour tout T ; on le résout exactement (système de Krawtchouk).
    A = []
    b = []
    for j in range(Q + 1):
        ligne = []
        for k in range(Q + 1):
            # somme_{|S|=k} (-1)^{|S cap T|}, |T| = j : Krawtchouk K_k(j)
            val = sum((-1) ** i * _comb(j, i) * _comb(Q - j, k - i) for i in range(0, k + 1))
            ligne.append(Fr(val))
        A.append(ligne)
        b.append(Fr((-1) ** j) * peval(f, j))
    from outils import resoudre
    g, cert = resoudre(A, b)
    assert cert is None
    return g


def _comb(a, b):
    if b < 0 or b > a:
        return 0
    from math import comb
    return comb(a, b)


def instance(nom, clauses, n, r, Q, R, mode_M0, graine):
    rnd = random.Random(graine)
    # horaires de variables équilibrés par position
    a = {}
    for v in range(n):
        a[v] = tuple(rnd.randrange(r) for _ in range(Q))
    # horaires de clauses : lettre majoritaire des variables de la clause, position par position
    d = {}
    for e, cl in enumerate(clauses):
        d[e] = tuple(max(range(r), key=lambda g: (sum(1 for v in cl if a[v][s] == g), rnd.random())) for s in range(Q))
    occ = [(e, v) for e, cl in enumerate(clauses) for v in cl]
    lab = {o: (a[o[1]], d[o[0]]) for o in occ}
    X = sorted(set(lab.values()))
    idx = {u: i for i, u in enumerate(X)}
    pts = list(range(1, Q + 1))

    def E(u, w):  # positions (1..Q) où a_w(t) != d_u(t)
        return [s + 1 for s in range(Q) if w[0][s] != u[1][s]]

    # M0 sur X x X
    if mode_M0 == "0":
        M0 = {}
    elif mode_M0 == "I":
        M0 = {(u, u): Fr(1) for u in X}
    else:
        p = Fr(r - 1, 2 * r)
        centre = int(Q * p)
        fen = list(range(max(0, centre - (R - 1) // 2), max(0, centre - (R - 1) // 2) + R))
        f = lagrange_f(R, fen)
        g = V0fW0(r, Q, f)
        # V0 f(W0) = somme_S g(|S|) Pi_S ; coefficient (u, w) = somme des g(|S|) sur les S avec Pi_S u = w
        M0 = {}
        for u in X:
            for w in X:
                # Pi_S u = w : sur s dans S, w_s = swap(u_s) ; hors de S, w_s = u_s
                val = Fr(0)
                compatible = True
                libres = 0
                fixes_S = 0
                for s in range(Q):
                    us = (u[0][s], u[1][s])
                    ws = (w[0][s], w[1][s])
                    sw = (us[1], us[0])
                    if ws == us and ws == sw:
                        libres += 1      # s dans S ou non
                    elif ws == us:
                        pass             # s hors de S
                    elif ws == sw:
                        fixes_S += 1     # s dans S
                    else:
                        compatible = False
                        break
                if not compatible:
                    continue
                for k in range(libres + 1):
                    val += _comb(libres, k) * g[fixes_S + k]
                if val != 0:
                    M0[(u, w)] = val
    # admissibilité
    adm = all(len(E(u, w)) <= R - 1 for (u, w), x in M0.items() if x != 0)
    IM = [[(Fr(1) if u == w else Fr(0)) - M0.get((u, w), Fr(0)) for w in X] for u in X]
    c = rang(IM)
    # copies
    mult = {}
    copie = {}
    for o in occ:
        copie[o] = mult.get(lab[o], 0)
        mult[lab[o]] = copie[o] + 1
    h = max(mult.values())
    # W_j(v') : étiquettes de la copie j occupées par v'
    W = {}
    for o in occ:
        W.setdefault((copie[o], o[1]), []).append(lab[o])

    def Pu(u, w):
        m = M0.get((u, w), Fr(0))
        base = Fr(1 if u == w else 0) - m
        if m == 0:
            return [base]
        return padd([base], pscal(m, prod_facteurs(E(u, w))))

    P = {}
    for o in occ:
        j, u = copie[o], lab[o]
        vec = []
        for vp in range(n):
            p = [Fr(0)]
            for w in W.get((j, vp), []):
                p = padd(p, Pu(u, w))
            vec.append(pnorm(p))
        P[o] = vec
    okA = all(peval(P[o][vp], 0) == (1 if vp == o[1] else 0) for o in occ for vp in range(n)) and \
        all(pdeg(P[o][vp]) <= R - 1 for o in occ for vp in range(n))
    # coefficient propre
    diff = 0
    for o in occ:
        u = lab[o]
        attendu = Pu(u, u)
        if pnorm(P[o][o[1]]) != pnorm(attendu):
            diff += 1
    # par point
    ok3 = True
    lignes = []
    for t in pts:
        S = {g: [v for v in range(n) if a[v][t - 1] == g] for g in range(r)}
        rhoC = rhomin = borne = 0
        for g in range(r):
            if not S[g]:
                continue
            # R^C : L_j^T (x restreint aux étiquettes w avec a_w(t) = g), x lignes de I - M0, toutes copies j
            gen = []
            for j in range(h):
                for x in IM:
                    vec = []
                    for vp in S[g]:
                        vec.append(sum((x[idx[w]] for w in W.get((j, vp), [])), Fr(0)))
                    gen.append(vec)
            dimC = rang(gen) if gen else 0
            etr = [[peval(P[o][vp], t) for vp in S[g]] for o in occ if d[o[0]][t - 1] != g]
            dimmin = rang(etr) if etr else 0
            # (3) : chaque restriction étrangère dans R^C
            if etr and rang(gen + etr) != dimC:
                ok3 = False
            rhoC += dimC
            rhomin += dimmin
            borne += min(h * c, len(S[g]))
        lignes.append((t, rhoC, rhomin, borne))
    return dict(nom=nom, n=n, r=r, Q=Q, R=R, mode=mode_M0, X=len(X), h=h, c=c, rhc=r * h * c, adm=adm,
                okA=okA, ok3=ok3, diff=diff, lignes=lignes, M=len(occ))


ok = True
print("instance | |X| h c r*h*c | (t, rho^C_t, rho^min_t, somme min(hc,|S|)) | (a) (3) admissible | coeff. propres différents")
for (nom, cl, n) in [("Heawood", fano, 7), ("Petersen", petersen, 10)]:
    for (r, Q, R) in [(2, 3, 2), (2, 3, 3), (3, 2, 2), (2, 4, 2), (2, 4, 3)]:
        for mode in ["Vf", "0"]:
            for graine in [1, 2]:
                res = instance(nom, cl, n, r, Q, R, mode, graine * 100 + Q * 10 + R)
                ok = ok and res["okA"] and res["ok3"] and res["adm"]
                assert all(rc <= min(res["rhc"], n) and rm <= rc and rc <= b for (_, rc, rm, b) in res["lignes"])
                print(f"{nom} r={r} Q={Q} R={R} M0={mode} g={graine} | {res['X']} {res['h']} {res['c']} {res['rhc']} | "
                      f"{[(t, a, b, c) for (t, a, b, c) in res['lignes']]} | {res['okA']} {res['ok3']} {res['adm']} | {res['diff']}/{res['M']}")

# exemple limite M0 = I_X : horaires où chaque étiquette a au plus R - 1 désaccords
print("Exemple limite M0 = I_X :")
for (nom, cl, n) in [("Heawood", fano, 7)]:
    r, Q, R = 2, 3, 2
    rnd = random.Random(7)
    # variables : horaire constant par bloc ; clauses : horaire égal à celui de leur première variable
    # sauf à une position ; toutes les étiquettes ont alors au plus 1 = R - 1 désaccord ? on le vérifie.
    res = None
    for graine in range(200):
        res = instance(nom, cl, n, r, Q, R, "I", graine)
        if res["adm"]:
            break
    print(f"  admissible trouvée : {res['adm']} (graine {graine}), c = {res['c']}, rho^C = {[x[1] for x in res['lignes']]}, "
          f"rho^min = {[x[2] for x in res['lignes']]}, (a) {res['okA']}, (3) {res['ok3']}")
print("C3 :", "SUCCES" if ok else "ECHEC")


# Régime h*c < |S_{t,g}| : formules biparties (3,3)-régulières aléatoires plus grandes.
def formule_aleatoire(n, graine):
    rnd = random.Random(graine)
    while True:
        pts = [v for v in range(n) for _ in range(3)]
        rnd.shuffle(pts)
        cl = [tuple(pts[3 * i:3 * i + 3]) for i in range(n)]
        if all(len(set(c)) == 3 for c in cl):
            return cl


print("Régime h c < |S| (formules aléatoires) :")
ok2 = True
for n in [48, 72]:
    cl = formule_aleatoire(n, n)
    for (r, Q, R) in [(2, 4, 3), (2, 5, 4), (3, 3, 3)]:
        res = instance(f"alea{n}", cl, n, r, Q, R, "Vf", 1000 + n + Q)
        ok2 = ok2 and res["okA"] and res["ok3"] and res["adm"]
        print(f"  n={n} r={r} Q={Q} R={R} : |X|={res['X']} h={res['h']} c={res['c']} r*h*c={res['rhc']} ; "
              f"(t, rho^C, rho^min, somme min(hc,|S|)) = {res['lignes']} ; (a) {res['okA']} (3) {res['ok3']}")
print("C3 bis :", "SUCCES" if ok2 else "ECHEC")
