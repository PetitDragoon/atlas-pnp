#!/usr/bin/env python3
"""CYC-0088 · expérience R5 du rédacteur (phase 6), bibliothèque standard seulement.

Question du cycle : la branche d'étirement du manuscrit d'OpenAI « VP and VNP are different »
(Paper.tex, révision 3344da59) lit, du circuit supposé, les seules « cases du motif » de la
composante homogène de degré n de [C] : les coefficients des monômes Z_(1,x1)...Z_(n,xn)
(l. 294-296, 308, 329-330, 743). Que deviennent ces cases quand le circuit n'est juste que sur
le cube {0,1}^(2n) ?

Le programme recalcule tout depuis les définitions, pour n = 2, 3, 4, sur Z (caractéristique 0),
F_2 et F_3, avec des coefficients c_x en paramètre (graine fixe, puis tous égaux à 1) :

  1. f_n, le circuit syntaxique naïf et cinq circuits fonctionnels (témoins et contrôles) ;
  2. la justesse de chaque circuit sur les 2^(2n) points du cube (évaluation porte par porte) ;
  3. le polynôme formel [C], hom_n([C]), les cases du motif, le défaut de repliement delta ;
  4. le lemme B : B1 (sommes de support sur les coefficients), B2 (case = c - delta),
     B3 (degré <= n => delta = 0), B4 (sommes de support par Möbius sur les seules valeurs) ;
  5. l'évaluation de Kronecker de hom_n (l. 517-521) : entière exacte (caractéristique 0),
     dans GF(2^8) et dans un GF(2^k) assez grand pour séparer les exposants (caractéristique 2) ;
  6. le seuil exact : perturbations aléatoires f_n + g, g dans I, de degré formel <= n puis n + 1 ;
  7. le lemme A sur des polynômes aléatoires (I, I^m pour m <= n, et I^(n+1) dans m^(n+1)) ;
  8. pour la question Q4 : la case x du motif de prod_j l_j(Z) vaut per(M_x).

Il s'arrête avec le code 1 au premier contrôle qui échoue.

Usage : python3 -I experience.py [--nmax 4] [--graine 88] [--essais 300]
Écrit par le rédacteur du cycle 88 ; n'importe aucun code des explorateurs.
"""
import argparse
import itertools
import random
import sys
import time

NB_CONTROLES = 0


def controle(condition, message):
    """Contrôle bloquant : arrêt en erreur (code 1) au premier échec."""
    global NB_CONTROLES
    NB_CONTROLES += 1
    if not condition:
        print("ÉCHEC DU CONTRÔLE :", message)
        sys.exit(1)


# ------------------------------------------------------------------ polynômes
# Un polynôme est un dict : tuple d'exposants (longueur 2n) -> coefficient entier.
# La variable Z_(i,b), i = 1..n, b = 0/1, a l'indice 2(i-1)+b.
# p = 0 : entiers (caractéristique 0) ; p premier : coefficients réduits modulo p.


def norm(P, p):
    if p:
        return {m: a % p for m, a in P.items() if a % p}
    return {m: a for m, a in P.items() if a}


def padd(P, Q, p, s=1):
    R = dict(P)
    for m, a in Q.items():
        R[m] = R.get(m, 0) + s * a
    return norm(R, p)


def pmul(P, Q, p):
    R = {}
    for m1, a1 in P.items():
        for m2, a2 in Q.items():
            m = tuple(u + v for u, v in zip(m1, m2))
            R[m] = R.get(m, 0) + a1 * a2
    return norm(R, p)


def monome(e, a=1):
    return {tuple(e): a}


def hom(P, k):
    return {m: a for m, a in P.items() if sum(m) == k}


def degre(P):
    return max((sum(m) for m in P), default=-1)


def degre_min(P):
    return min((sum(m) for m in P), default=10 ** 9)


def support(m):
    s = 0
    for j, e in enumerate(m):
        if e:
            s |= 1 << j
    return s


def valeurs_cube(P, N, p):
    """Valeurs de P sur les 2^N points du cube : un monôme vaut 1 en un point booléen
    exactement quand son support est contenu dans l'ensemble des coordonnées à 1."""
    termes = [(support(m), a) for m, a in P.items()]
    out = []
    for masque in range(1 << N):
        s = sum(a for sm, a in termes if sm & masque == sm)
        out.append(s % p if p else s)
    return out


def generateur(j, N):
    """Z_j^2 - Z_j."""
    e2 = [0] * N
    e2[j] = 2
    e1 = [0] * N
    e1[j] = 1
    return {tuple(e2): 1, tuple(e1): -1}


# ------------------------------------------------------------------ circuits
# Un circuit est une liste de portes : ("var", j), ("const", a), ("+", i, k), ("-", i, k),
# ("*", i, k). La sortie est la dernière porte. Sa taille compte les portes +, -, *.


def taille(C):
    return sum(1 for g in C if g[0] in "+-*")


def polynome_formel(C, N, p):
    val = []
    for g in C:
        if g[0] == "var":
            e = [0] * N
            e[g[1]] = 1
            val.append(monome(e))
        elif g[0] == "const":
            val.append(norm({(0,) * N: g[1]}, p))
        elif g[0] == "+":
            val.append(padd(val[g[1]], val[g[2]], p))
        elif g[0] == "-":
            val.append(padd(val[g[1]], val[g[2]], p, -1))
        else:
            val.append(pmul(val[g[1]], val[g[2]], p))
    return val[-1]


def valeur(C, point, p):
    """Évaluation porte par porte, sans passer par le polynôme formel."""
    val = []
    for g in C:
        if g[0] == "var":
            v = point[g[1]]
        elif g[0] == "const":
            v = g[1]
        elif g[0] == "+":
            v = val[g[1]] + val[g[2]]
        elif g[0] == "-":
            v = val[g[1]] - val[g[2]]
        else:
            v = val[g[1]] * val[g[2]]
        val.append(v % p if p else v)
    return val[-1]


def idx(i, b):
    """Indice de Z_(i+1, b) pour i = 0..n-1."""
    return 2 * i + b


def mots(n):
    return list(itertools.product((0, 1), repeat=n))


def m_x(x):
    e = [0] * (2 * len(x))
    for i, b in enumerate(x):
        e[idx(i, b)] = 1
    return tuple(e)


def f_n(n, c, p):
    return norm({m_x(x): c[x] for x in mots(n)}, p)


def circuit_syntaxique(n, c):
    """Formule directe : somme des c_x Z_(1,x1)...Z_(n,xn) ; [C] = f_n."""
    C = []
    total = None
    for x in mots(n):
        C.append(("const", c[x]))
        t = len(C) - 1
        for i in range(n):
            C.append(("var", idx(i, x[i])))
            C.append(("*", t, len(C) - 1))
            t = len(C) - 1
        if total is None:
            total = t
        else:
            C.append(("+", total, t))
            total = len(C) - 1
    return C


def carres_en_entree(C, indices):
    """Remplace chaque entrée Z_j (j dans indices) par la porte Z_j * Z_j (une porte par j)."""
    D = []
    carre = {}
    for j in indices:
        D.append(("var", j))
        D.append(("*", len(D) - 1, len(D) - 1))
        carre[j] = len(D) - 1
    pos = {}
    for k, g in enumerate(C):
        if g[0] == "var" and g[1] in carre:
            pos[k] = carre[g[1]]
            continue
        if g[0] in ("var", "const"):
            D.append(g)
        else:
            D.append((g[0], pos[g[1]], pos[g[2]]))
        pos[k] = len(D) - 1
    return D


def ajoute_terme_ideal(C, j, facteurs):
    """C + (Z_j^2 - Z_j) * prod_{q dans facteurs} Z_q (forme de l'énoncé)."""
    D = list(C)
    sortie = len(D) - 1
    D.append(("var", j))
    z = len(D) - 1
    D.append(("*", z, z))
    D.append(("-", len(D) - 1, z))
    t = len(D) - 1
    for q in facteurs:
        D.append(("var", q))
        D.append(("*", t, len(D) - 1))
        t = len(D) - 1
    D.append(("+", sortie, t))
    return D


def ajoute_puissance_ideal(C, j, k):
    """C + (Z_j^2 - Z_j)^k : élément de I^k (contrôle du seuil)."""
    D = list(C)
    sortie = len(D) - 1
    D.append(("var", j))
    z = len(D) - 1
    D.append(("*", z, z))
    D.append(("-", len(D) - 1, z))
    g = len(D) - 1
    t = g
    for _ in range(k - 1):
        D.append(("*", t, g))
        t = len(D) - 1
    D.append(("+", sortie, t))
    return D


# ------------------------------------------------------------------ lectures


def cases_motif(P, n):
    """Cases du motif de hom_n(P) : ce que lisent l'identification et F (l. 743)."""
    return {x: P.get(m_x(x), 0) for x in mots(n)}


def defaut(P, n, p):
    """delta_x = somme des coefficients des monômes de support S_x autres que m_x."""
    out = {}
    for x in mots(n):
        sx = support(m_x(x))
        s = sum(a for m, a in P.items() if support(m) == sx and m != m_x(x))
        out[x] = s % p if p else s
    return out


def sommes_support_coeffs(P, n, p):
    out = {}
    for x in mots(n):
        sx = support(m_x(x))
        s = sum(a for m, a in P.items() if support(m) == sx)
        out[x] = s % p if p else s
    return out


def sommes_support_mobius(C, n, p):
    """B4 : somme_{T sous-ensemble de [n]} (-1)^(n-|T|) C(e_(x,T)), sur les seules valeurs."""
    out = {}
    for x in mots(n):
        s = 0
        for T in mots(n):
            pt = [0] * (2 * n)
            for i in range(n):
                if T[i]:
                    pt[idx(i, x[i])] = 1
            s += (-1) ** (n - sum(T)) * valeur(C, pt, p)
        out[x] = s % p if p else s
    return out


def exposant_kronecker(nu, n):
    """e(nu) = somme_j nu_j (n+1)^(j-1) (l. 456), variables réindexées de 1 à 2n (l. 352)."""
    return sum(e * (n + 1) ** j for j, e in enumerate(nu))


def kronecker_entier(H, n, a):
    """somme_nu a^(e(nu)) y_nu = T(a^((n+1)^0), ..., a^((n+1)^(2n-1))) (l. 520), exact sur Z."""
    return sum(y * a ** exposant_kronecker(nu, n) for nu, y in H.items())


# GF(2^k) : éléments codés par des entiers, réduction par un polynôme irréductible.


def gf_mul(a, b, k, module):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> k:
            a ^= module
    return r


def gf_puissance(a, e, k, module):
    r = 1
    while e:
        if e & 1:
            r = gf_mul(r, a, k, module)
        a = gf_mul(a, a, k, module)
        e >>= 1
    return r


def reste_f2(a, b):
    db = b.bit_length()
    while a.bit_length() >= db:
        a ^= b << (a.bit_length() - db)
    return a


def est_irreductible_f2(f):
    """f (degré k) est irréductible sur F_2 s'il n'a aucun diviseur de degré 1 à k/2."""
    k = f.bit_length() - 1
    return all(reste_f2(f, d) for d in range(2, 1 << (k // 2 + 1)))


def irreductible_f2(k):
    """Plus petit polynôme irréductible de degré k sur F_2."""
    for cand in range((1 << k) | 1, 1 << (k + 1), 2):
        if est_irreductible_f2(cand):
            return cand
    raise RuntimeError("aucun irréductible trouvé")


def kronecker_gf2(H, n, a, k, module):
    r = 0
    for nu, y in H.items():
        if y % 2:
            r ^= gf_puissance(a, exposant_kronecker(nu, n), k, module)
    return r


def egal(u, v, p):
    return (u - v) % p == 0 if p else u == v


def permanent(M):
    n = len(M)
    s = 0
    for sigma in itertools.permutations(range(n)):
        t = 1
        for j in range(n):
            t *= M[j][sigma[j]]
        s += t
    return s


# ------------------------------------------------------------------ expérience


def temoins(n, c):
    """Circuit syntaxique, témoins de rupture et contrôles."""
    Cs = circuit_syntaxique(n, c)
    zeros = [idx(i, 0) for i in range(1, n)]
    return [
        ("C_syn", "syntaxique, [C] = f_n", Cs),
        ("T1", "entrée Z_(1,0) remplacée par Z_(1,0)^2", carres_en_entree(Cs, [idx(0, 0)])),
        ("C0", "entrées du groupe 1 au carré", carres_en_entree(Cs, [idx(0, 0), idx(0, 1)])),
        ("T2", "C_syn + (Z10^2-Z10) Z20...Zn0", ajoute_terme_ideal(Cs, idx(0, 0), zeros)),
        ("T3", "C_syn + (Z10^2-Z10) Z20...Z(n-1)0", ajoute_terme_ideal(Cs, idx(0, 0), zeros[:-1])),
        ("C_ord", "C_syn + (Z10^2-Z10)^(n+1)", ajoute_puissance_ideal(Cs, idx(0, 0), n + 1)),
    ]


def attendu(nom, n, c, p):
    """Cases du motif fausses attendues pour chaque circuit (calcul à la main de la rédaction)."""
    red = {x: (c[x] % p if p else c[x]) for x in mots(n)}
    if nom in ("C_syn", "T3", "C_ord"):
        return set()
    if nom == "T1":
        return {x for x in mots(n) if x[0] == 0 and red[x] != 0}
    if nom == "C0":
        return {x for x in mots(n) if red[x] != 0}
    if nom == "T2":
        return {(0,) * n}
    raise ValueError(nom)


def une_taille(n, c, p, rng, essais, k_grand, module_grand, journal):
    N = 2 * n
    corps = {0: "Z", 2: "F2", 3: "F3"}[p]
    f = f_n(n, c, p)
    cible = {x: (c[x] % p if p else c[x]) for x in mots(n)}
    vf = valeurs_cube(f, N, p)
    taille_syn = None
    for nom, description, C in temoins(n, c):
        P = polynome_formel(C, N, p)
        H = hom(P, n)
        # (V) justesse sur tout le cube, porte par porte
        fonctionnel = all(valeur(C, [(masque >> j) & 1 for j in range(N)], p) == vf[masque]
                          for masque in range(1 << N))
        controle(fonctionnel, f"{nom} n={n} {corps} : pas juste sur le cube")
        controle(valeurs_cube(P, N, p) == vf, f"{nom} n={n} {corps} : [C] et f_n diffèrent sur le cube")
        # c_x = C(e_x) : la valeur booléenne que compte l'exécution vive (l. 62, 736)
        controle(all(valeur(C, list(m_x(x)), p) == cible[x] for x in mots(n)),
                 f"{nom} n={n} {corps} : C(e_x) != c_x")
        cm = cases_motif(P, n)
        dl = defaut(P, n, p)
        fausses = {x for x in mots(n) if cm[x] != cible[x]}
        # lemme B
        controle(sommes_support_coeffs(P, n, p) == cible, f"{nom} n={n} {corps} : B1")
        controle(all(egal(cm[x], cible[x] - dl[x], p) for x in mots(n)),
                 f"{nom} n={n} {corps} : B2")
        if degre(P) <= n:
            controle(all(v == 0 for v in dl.values()), f"{nom} n={n} {corps} : B3")
        controle(sommes_support_mobius(C, n, p) == cible, f"{nom} n={n} {corps} : B4")
        controle(fausses == {x for x in mots(n) if dl[x] != 0},
                 f"{nom} n={n} {corps} : lecture juste <=> delta nul")
        # résultats attendus des témoins
        controle(fausses == attendu(nom, n, c, p), f"{nom} n={n} {corps} : cases fausses inattendues")
        if nom == "C_syn":
            taille_syn = taille(C)
            controle(P == f, f"C_syn n={n} {corps} : [C] != f_n")
        if nom == "T1":
            controle(taille(C) == taille_syn + 1, "T1 : taille")
            controle(all(dl[x] == (cible[x] if x[0] == 0 else 0) for x in mots(n)), "T1 : delta")
        if nom == "C0":
            controle(taille(C) == taille_syn + 2 and H == {}, "C0 : taille ou hom_n non nul")
        if nom == "T2":
            controle(taille(C) == taille_syn + n + 2, "T2 : taille")
            z = (0,) * n
            controle(egal(cm[z], cible[z] - 1, p), "T2 : case (0...0)")
        if nom == "T3":
            controle(degre(P) == n and H != f, "T3 : degré n et hom_n != f_n attendus")
        if nom == "C_ord":
            controle(all(hom(P, k) == hom(f, k) for k in range(n + 1)), "C_ord : composantes <= n")
        # (E) Kronecker sur le format (l. 520), ici appliqué à hom_n([C])
        if p == 0:
            diff = padd(H, f, 0, -1)
            a = 2 * max([abs(v) for v in diff.values()] + [1]) + 1
            kc, kf = kronecker_entier(H, n, a), kronecker_entier(f, n, a)
            controle((kc == kf) == (H == f), f"{nom} n={n} : Kronecker entier non injectif")
            kron = f"a={a} change={kc != kf}"
        elif p == 2:
            fid8 = n * (n + 1) ** (2 * n - 1) < 255
            v8 = kronecker_gf2(H, n, 3, 8, 0x11B) != kronecker_gf2(f, n, 3, 8, 0x11B)
            points = (2, 3, 5, 7)
            vk = [kronecker_gf2(H, n, a, k_grand, module_grand) != kronecker_gf2(f, n, a, k_grand, module_grand)
                  for a in points]
            if H == f:
                controle(not any(vk) and not v8, f"{nom} n={n} F2 : Kronecker change sans raison")
            else:
                controle(any(vk), f"{nom} n={n} F2 : Kronecker ne sépare pas dans GF(2^{k_grand})")
            kron = f"GF(2^8) change={v8} (fidèle={fid8}) ; GF(2^{k_grand}) change={any(vk)}"
        else:
            kron = "n/a"
        journal.append(
            f"{corps:2} n={n} {nom:5} ({description:36}) taille={taille(C):4} deg={degre(P):2} "
            f"juste sur le cube=oui  hom_n=f_n:{'oui' if H == f else 'non'}  "
            f"cases fausses={len(fausses):2}/{2 ** n}  delta non nul={sum(1 for v in dl.values() if v):2}  "
            f"B1 B2 B4=oui  Kronecker: {kron}")

    # seuil exact : f_n + g, g = somme (Z_j^2 - Z_j) Q_j, de degré formel <= n puis n + 1
    viol = {n: 0, n + 1: 0}
    for _ in range(essais):
        for D in (n, n + 1):
            g = {}
            for _t in range(rng.randint(1, 3)):
                j = rng.randrange(N)
                Q = {}
                for _u in range(rng.randint(1, 4)):
                    dq = rng.randint(0, D - 2)
                    e = [0] * N
                    for _v in range(dq):
                        e[rng.randrange(N)] += 1
                    Q = padd(Q, monome(e, rng.randint(-3, 3)), p)
                if D == n + 1:  # forcer au moins un terme de degré exactement n + 1
                    e = [0] * N
                    for _v in range(n - 1):
                        e[rng.randrange(N)] += 1
                    Q = padd(Q, monome(e, rng.choice([1, 2, -1]) if p != 2 else 1), p)
                g = padd(g, pmul(generateur(j, N), Q, p), p)
            P = padd(f, g, p)
            controle(valeurs_cube(P, N, p) == vf, f"seuil n={n} {corps} : perturbation non fonctionnelle")
            controle(degre(P) <= max(D, n), f"seuil n={n} {corps} : degré")
            cm = cases_motif(P, n)
            dl = defaut(P, n, p)
            fausses = {x for x in mots(n) if cm[x] != cible[x]}
            controle(sommes_support_coeffs(P, n, p) == cible, f"seuil n={n} {corps} : B1")
            controle(fausses == {x for x in mots(n) if dl[x] != 0}, f"seuil n={n} {corps} : B2")
            if degre(P) <= n:
                controle(not fausses, f"seuil n={n} {corps} : case fausse en degré <= n (B3)")
            viol[D] += bool(fausses)
    controle(viol[n] == 0, f"seuil n={n} {corps} : violations en degré <= n")
    controle(viol[n + 1] > 0, f"seuil n={n} {corps} : aucun témoin en degré n + 1")
    journal.append(f"{corps:2} n={n} seuil : perturbations de degré <= n : {viol[n]}/{essais} avec case fausse ; "
                   f"de degré n+1 : {viol[n + 1]}/{essais} avec case fausse")

    # lemme A : tout H homogène de degré n est hom_n d'un élément de I, d'un élément de I^m (m <= n)
    monomes_n = [m for m in itertools.product(range(n + 1), repeat=N) if sum(m) == n]
    for _ in range(25):
        Hc = {}
        for m in rng.sample(monomes_n, min(6, len(monomes_n))):
            Hc = padd(Hc, monome(m, rng.randint(-4, 4)), p)
        g = {}
        for m, a in Hc.items():
            k = next(j for j in range(N) if m[j])
            reste = list(m)
            reste[k] -= 1
            g = padd(g, pmul(generateur(k, N), monome(reste, -a), p), p)
        controle(hom(g, n) == Hc, f"lemme A n={n} {corps} : hom_n(g) != H")
        controle(all(v == 0 for v in valeurs_cube(g, N, p)), f"lemme A n={n} {corps} : g non nul sur le cube")
        m = rng.choice(monomes_n)
        mm = rng.randint(1, n)
        facteurs = [j for j in range(N) for _ in range(m[j])]
        choisis = rng.sample(facteurs, mm)
        reste = list(m)
        prod = monome([0] * N, (-1) ** mm)
        for j in choisis:
            reste[j] -= 1
            prod = pmul(prod, generateur(j, N), p)
        g = pmul(prod, monome(reste), p)
        controle(hom(g, n) == norm(monome(m), p) and degre_min(g) == n,
                 f"lemme A n={n} {corps} : version I^m, m={mm}")
        R = {}
        for _u in range(3):
            e = [rng.randint(0, 1) for _v in range(N)]
            R = padd(R, monome(e, rng.randint(1, 3)), p)
        R = padd(R, monome([0] * N, 1), p)
        h = R
        for _t in range(n + 1):
            h = pmul(h, generateur(rng.randrange(N), N), p)
        controle(degre_min(h) >= n + 1, f"lemme A n={n} {corps} : I^(n+1) dans m^(n+1)")
    # version au motif : -(Z10^2 - Z10) Z20...Zn0 a pour composante de degré n le monôme m_(0...0)
    e = [0] * N
    for i in range(1, n):
        e[idx(i, 0)] = 1
    g = pmul(generateur(idx(0, 0), N), monome(e, -1), p)
    controle(hom(g, n) == monome(m_x((0,) * n)), f"lemme A n={n} {corps} : version au motif")

    # Q4 : la case x du motif de prod_j l_j(Z) vaut per(M_x), M_x[j][i] = A[j][(i, x_i)]
    for _ in range(4):
        A = [[rng.randint(-2, 2) for _ in range(N)] for _ in range(n)]
        P = monome([0] * N)
        for j in range(n):
            lj = {}
            for q in range(N):
                e = [0] * N
                e[q] = 1
                lj = padd(lj, monome(e, A[j][q]), p)
            P = pmul(P, lj, p)
        cm = cases_motif(P, n)
        for x in mots(n):
            M = [[A[j][idx(i, x[i])] for i in range(n)] for j in range(n)]
            per = permanent(M)
            controle(egal(cm[x], per, p), f"Q4 n={n} {corps} : case != per(M_x)")
    journal.append(f"{corps:2} n={n} lemme A (I, I^m, I^(n+1), motif) : 25 tirages conformes ; "
                   f"cases de prod l_j = per(M_x) : 4 tirages conformes")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--nmax", type=int, default=4)
    ap.add_argument("--graine", type=int, default=88)
    ap.add_argument("--essais", type=int, default=300)
    args = ap.parse_args()
    t0 = time.perf_counter()
    print("CYC-0088 · expérience R5 du rédacteur · graine", args.graine, "(mode « uns » : graine + 1) · essais", args.essais)
    module8 = 0x11B
    controle(est_irreductible_f2(module8), "le module de GF(2^8) n'est pas irréductible")
    for mode in ("graine", "uns"):
        rng = random.Random(args.graine if mode == "graine" else args.graine + 1)
        print()
        print(f"=== coefficients c_x : {'tirés au hasard dans 1..8 (graine fixe)' if mode == 'graine' else 'tous égaux à 1'}")
        for n in range(2, args.nmax + 1):
            c = {x: (rng.randint(1, 8) if mode == "graine" else 1) for x in mots(n)}
            emax = n * (n + 1) ** (2 * n - 1)
            k = max(8, emax.bit_length() + 1)
            module = irreductible_f2(k)
            print(f"--- n={n}  c={ {''.join(map(str, x)): v for x, v in c.items()} }  "
                  f"max e(nu)={emax}  GF(2^{k}) de module {bin(module)}")
            for p in (0, 2, 3):
                journal = []
                une_taille(n, c, p, rng, args.essais, k, module, journal)
                for ligne in journal:
                    print(ligne)
    print()
    print(f"Contrôles passés : {NB_CONTROLES}. Temps mesuré : {time.perf_counter() - t0:.2f} s.")
    print("Verdict : sur tout le cube les témoins sont justes ; l'étape d'identification lit des cases fausses "
          "pour T1, C0 et T2 ; justes pour T3 et C_ord ; aucune case fausse en degré formel <= n.")


if __name__ == "__main__":
    main()
