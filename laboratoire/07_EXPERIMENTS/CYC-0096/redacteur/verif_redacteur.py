#!/usr/bin/env python3
"""Contrôles du rédacteur de CYC-0096 (Python 3 standard, arithmétique exacte, aucun paquet).

Sous-commandes (depuis n'importe quel répertoire) :
  certificats DOC.md  lit les blocs « CERTIFICAT ... FIN » recopiés dans la démonstration
                      et vérifie chaque identité Σ g_J f_J = 1 (sur ℤ ou sur 𝔽₂) et son degré.
  base                construit et vérifie les certificats démontrés à la main :
                      I₃ en degré 6 sur ℤ (det(I + F) = 0) ; I₃ et W en degré 2d sur 𝔽₂
                      (quadrique nulle sur les tenseurs de rang un, forme polaire nulle en T).
  transport           transporte (lemme de transport) les certificats de I₃ et de W vers
                      S, ⟨3⟩, W complété, W₄ et W₅, sur ℤ et sur 𝔽₂, puis vérifie degré et identité.
  moitie              vérifie par force brute le témoin « moitié-moitié » sur I₃ et W
                      (tous les monômes de degré ≤ 2d − 1), sur ℚ et modulo 3 ; contrôle négatif.
  lemmeB [N]          exécute la construction de la preuve du lemme de contraction sur des
                      tenseurs aléatoires (𝔽_p, p ∈ {2, 3, 5, 7, 1000003}, d = 3..6, formats 1..3),
                      vérifie Φ(T) = W exactement, transporte le certificat de W et le vérifie
                      modulo p ; puis parcourt les 2¹⁶ tenseurs 2⁴ de 𝔽₂.
  tout DOC.md         enchaîne tout.
"""
import itertools
import random
import re
import sys
from fractions import Fraction

# ---------------------------------------------------------------- polynômes
# variable = (t, a, i) : mode t, coordonnée a, étiquette i (indices à partir de 0)
# monôme = tuple trié de variables ; polynôme = dict monôme -> coefficient


def red(c, p):
    if p == 0:
        return c
    if isinstance(c, Fraction):
        return (c.numerator * pow(c.denominator, p - 2, p)) % p
    return c % p


def padd(P, Q, p=0, s=1):
    R = dict(P)
    for m, c in Q.items():
        v = red(R.get(m, 0) + s * c, p)
        if v:
            R[m] = v
        else:
            R.pop(m, None)
    return R


def pmul(P, Q, p=0):
    R = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            m = tuple(sorted(m1 + m2))
            v = red(R.get(m, 0) + c1 * c2, p)
            if v:
                R[m] = v
            else:
                R.pop(m, None)
    return R


def pscal(P, c, p=0):
    return {m: red(v * c, p) for m, v in P.items() if red(v * c, p)}


def deg(P):
    return max((len(m) for m in P), default=-1)


def var(t, a, i):
    return {((t, a, i),): 1}


def Q(J, i):
    return {tuple(sorted((t, J[t], i) for t in range(len(J)))): 1}


def eqs(T, dims, p=0):
    """f_J = Q_{1,J} + Q_{2,J} - T_J pour tout J."""
    out = {}
    for J in itertools.product(*[range(n) for n in dims]):
        f = padd(Q(J, 0), Q(J, 1), p)
        if red(T.get(J, 0), p):
            f = padd(f, {(): T[J]}, p, -1)
        out[J] = f
    return out


def verifier_certificat(g, T, dims, p=0):
    """Renvoie (somme == 1, degré max des produits g_J f_J)."""
    F = eqs(T, dims, p)
    tot, dm = {}, 0
    for J, gJ in g.items():
        if not gJ:
            continue
        prod = pmul(gJ, F[J], p)
        dm = max(dm, deg(prod))
        tot = padd(tot, prod, p)
    return tot == {(): 1}, dm


def classe_nulle(P, d):
    """Composante équilibrée : à chaque étiquette, même degré dans chaque mode."""
    out = {}
    for m, c in P.items():
        ok = True
        for i in (0, 1):
            ds = [sum(1 for v in m if v[0] == t and v[2] == i) for t in range(d)]
            ok &= len(set(ds)) == 1
        if ok:
            out[m] = c
    return out


# ---------------------------------------------------------------- tenseurs témoins
def tenseur(nom):
    if nom == "I3":
        return [3, 3], {(a, a): 1 for a in range(3)}
    if nom == "W":
        return [2, 2, 2], {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if nom == "Wc":
        return [2, 2, 3], {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    if nom == "S":
        T = {(0, 0, 0): 1, (1, 1, 1): 1}
        for a in range(2):
            for b in range(2):
                T[(a, b, 2)] = T.get((a, b, 2), 0) + 1
        return [2, 2, 3], T
    if nom == "U3":
        return [3, 3, 3], {(a, a, a): 1 for a in range(3)}
    m = re.fullmatch(r"W(\d+)", nom)
    if m:
        d = int(m.group(1))
        T = {}
        for t in range(d):
            J = [0] * d
            J[t] = 1
            T[tuple(J)] = 1
        return [2] * d, T
    raise ValueError(nom)


# ---------------------------------------------------------------- lecture des blocs du document
LETTRES = "xyzw"


def lire_monome(txt):
    if txt == "1":
        return ()
    vs = []
    for fac in txt.split("*"):
        mm = re.fullmatch(r"([xyzwXYZW])(\d+)", fac)
        if not mm:
            raise ValueError("facteur illisible : " + fac)
        L, a = mm.group(1), int(mm.group(2)) - 1
        vs.append((LETTRES.index(L.lower()), a, 0 if L.islower() else 1))
    return tuple(sorted(vs))


def lire_poly(txt):
    txt = txt.replace(" ", "")
    if txt == "0":
        return {}
    termes = re.findall(r"[+-]?[^+-]+", txt)
    P = {}
    for te in termes:
        s = -1 if te.startswith("-") else 1
        te = te.lstrip("+-")
        mm = re.fullmatch(r"(\d+)\*(.+)", te)
        c, mon = (int(mm.group(1)), mm.group(2)) if mm else (1, te)
        if re.fullmatch(r"\d+", mon):
            c, mon = int(mon), "1"
        m = lire_monome(mon)
        P[m] = P.get(m, 0) + s * c
    return {m: c for m, c in P.items() if c}


def blocs(doc):
    texte = open(doc, encoding="utf-8").read()
    for mm in re.finditer(r"CERTIFICAT (\S+) (\S+) (\d+)\n(.*?)\nFIN", texte, re.S):
        nom, corps, D, corps_txt = mm.group(1), mm.group(2), int(mm.group(3)), mm.group(4)
        g = {}
        for ligne in corps_txt.splitlines():
            ligne = ligne.strip()
            if not ligne:
                continue
            gauche, droite = ligne.split("=", 1)
            J = tuple(int(x) - 1 for x in re.findall(r"\d", gauche))
            g[J] = lire_poly(droite)
        yield nom, corps, D, g


def cmd_certificats(doc):
    ok_global, n = True, 0
    for nom, corps, D, g in blocs(doc):
        n += 1
        dims, T = tenseur(nom)
        p = 0 if corps == "Z" else int(corps[1:])
        entiers = all(isinstance(c, int) for P in g.values() for c in P.values())
        nb = sum(len(P) for P in g.values())
        ok, dm = verifier_certificat(g, T, dims, p)
        equil = all(classe_nulle(P, len(dims)) == P for P in g.values())
        bon = ok and dm == D and entiers
        ok_global &= bon
        print(f"  bloc {nom} sur {corps} : {nb} termes, somme = 1 : {ok}, degré des produits = {dm} "
              f"(annoncé {D}), coefficients entiers : {entiers}, multiplicateurs équilibrés : {equil}"
              + ("" if p else f" ; réduit modulo 2 : {verifier_certificat({J: {m: c % 2 for m, c in P.items() if c % 2} for J, P in g.items()}, T, dims, 2)[0]}"))
    print(f"  {n} blocs lus ; verdict :", "OK" if ok_global and n else "ÉCHEC")
    return ok_global and n > 0


# ---------------------------------------------------------------- certificats de base, par la preuve
def cert_I3_det():
    """1 = -(tr F + σ₂(F) + det F) : chaque produit de s facteurs f est écrit
    f_{a,σ(a)} (a = plus petit indice de S) × le reste."""
    dims, T = tenseur("I3")
    F = eqs(T, dims)
    g = {J: {} for J in F}
    for s in (1, 2, 3):
        for S in itertools.combinations(range(3), s):
            for perm in itertools.permutations(S):
                sg = 1
                for x in range(s):
                    for y in range(x + 1, s):
                        if perm[x] > perm[y]:
                            sg = -sg
                a0 = S[0]
                mult = {(): -sg}
                for k in range(1, s):
                    mult = pmul(mult, F[(S[k], perm[k])])
                g[(a0, perm[0])] = padd(g[(a0, perm[0])], mult)
    return g


def polaire(q, X, Y, p=0):
    """q : dict {(J, K): coef} forme quadratique Σ c x_J x_K ; renvoie B(X, Y) = Σ c (X_J Y_K + Y_J X_K)
    pour X, Y dict J -> polynôme."""
    out = {}
    for (J, K), c in q.items():
        out = padd(out, pscal(padd(pmul(X[J], Y[K], p), pmul(Y[J], X[K], p), p), c, p), p)
    return out


def cert_quadrique(nom, q, p=2):
    """Certificat de niveau 1 en caractéristique 2 : q(T)·1 = B(U, F) - q(F) quand q est nulle sur
    les tenseurs de rang un et B(T, ·) = 0. Renvoie (g, contrôles)."""
    dims, T = tenseur(nom)
    d = len(dims)
    F = eqs(T, dims, 0)
    idx = list(F)
    U = {J: Q(J, 0) for J in idx}
    # contrôle 1 : q(U) = 0 identiquement (q nulle sur les tenseurs de rang un)
    qU = {}
    for (J, K), c in q.items():
        qU = padd(qU, pscal(pmul(U[J], U[K]), c))
    # contrôle 2 : B(T, e_K) pour tout K, sur ℤ (doit être pair) ; q(T) impair
    BT = {}
    for K in idx:
        s = 0
        for (J1, J2), c in q.items():
            s += c * (T.get(J1, 0) * (1 if J2 == K else 0) + (1 if J1 == K else 0) * T.get(J2, 0))
        BT[K] = s
    qT = sum(c * T.get(J, 0) * T.get(K, 0) for (J, K), c in q.items())
    # identité sur ℤ : q(T) - B(U,T) = B(U,F) - q(F) - B(T,F)
    TT = {J: ({(): T[J]} if T.get(J) else {}) for J in idx}
    gauche = padd({(): qT} if qT else {}, polaire(q, U, TT), 0, -1)
    BUF = polaire(q, U, F)
    qF = {}
    for (J, K), c in q.items():
        qF = padd(qF, pscal(pmul(F[J], F[K]), c))
    droite = padd(padd(BUF, qF, 0, -1), polaire(q, TT, F), 0, -1)
    identite_Z = gauche == droite
    # certificat modulo 2 : g_K = Σ_J B_{JK} U_J - (termes de q(F) rangés sur leur second facteur)
    g = {K: {} for K in idx}
    for (J, K), c in q.items():
        g[K] = padd(g[K], pscal(U[J], c, p), p)
        g[J] = padd(g[J], pscal(U[K], c, p), p)
        g[K] = padd(g[K], pscal(F[J], -c, p), p)
    g = {K: {m: red(v, p) for m, v in P.items() if red(v, p)} for K, P in g.items()}
    ok, dm = verifier_certificat(g, T, dims, p)
    return g, dict(q_rang_un_nul=(qU == {}), BT_pair=all(v % 2 == 0 for v in BT.values()),
                   qT=qT, identite_Z=identite_Z, somme_1_mod2=ok, degre=dm, attendu=2 * d)


def quadrique_I3():
    q = {}
    for a, b in itertools.combinations(range(3), 2):
        q[((a, a), (b, b))] = q.get(((a, a), (b, b)), 0) + 1
        q[((a, b), (b, a))] = q.get(((a, b), (b, a)), 0) - 1
    return q


def quadrique_W():
    e = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    q = {}
    for s, t in itertools.combinations(range(3), 2):
        q[(e[s], e[t])] = q.get((e[s], e[t]), 0) + 1
        st = tuple(e[s][k] + e[t][k] for k in range(3))
        q[((0, 0, 0), st)] = q.get(((0, 0, 0), st), 0) - 1
    return q


def cmd_base():
    ok_all = True
    g = cert_I3_det()
    dims, T = tenseur("I3")
    ok, dm = verifier_certificat(g, T, dims, 0)
    print(f"  I₃, det(I + F) = 0 : somme = 1 sur ℤ : {ok}, degré = {dm} (attendu 6)")
    ok_all &= ok and dm == 6
    for nom, q in (("I3", quadrique_I3()), ("W", quadrique_W())):
        g, c = cert_quadrique(nom, q)
        print(f"  {nom}, quadrique : q nulle sur le rang un : {c['q_rang_un_nul']}, B(T,·) pair : {c['BT_pair']}, "
              f"q(T) = {c['qT']}, identité sur ℤ q(T) − B(U,T) = B(U,F) − q(F) − B(T,F) : {c['identite_Z']}, "
              f"certificat modulo 2 : {c['somme_1_mod2']}, degré {c['degre']} (attendu {c['attendu']})")
        ok_all &= all([c['q_rang_un_nul'], c['BT_pair'], c['qT'] % 2 == 1, c['identite_Z'],
                       c['somme_1_mod2'], c['degre'] == c['attendu']])
    print("  verdict :", "OK" if ok_all else "ÉCHEC")
    return ok_all


# ---------------------------------------------------------------- lemme de transport
def transport(cert, dims_cible, blocs_modes, A, dims, p=0):
    """cert : certificat du tenseur T' d'ordre m = len(blocs_modes) (variables (s, b, i)) ;
    T d'ordre d, de format dims ; A[s] : matrice n'_s × N_s, l'indice groupé α_s parcourant
    itertools.product des modes du bloc s dans l'ordre de blocs_modes[s].
    Renvoie le certificat transporté de T."""
    m = len(blocs_modes)
    d = len(dims)
    groupes = [list(itertools.product(*[range(dims[t]) for t in P])) for P in blocs_modes]
    image = {}

    def phi_var(s, b, i):
        cle = (s, b, i)
        if cle not in image:
            P = {}
            for k, alpha in enumerate(groupes[s]):
                c = red(A[s][b][k], p)
                if c:
                    mono = tuple(sorted((t, alpha[u], i) for u, t in enumerate(blocs_modes[s])))
                    P = padd(P, {mono: c}, p)
            image[cle] = P
        return image[cle]

    memo = {}

    def phi_mono(mono):
        if mono not in memo:
            R = {(): 1}
            for v in mono:
                R = pmul(R, phi_var(*v), p)
            memo[mono] = R
        return memo[mono]

    g = {}
    for Jp, gp in cert.items():
        gp = classe_nulle(gp, m)        # composante équilibrée (première étape de la preuve)
        img = {}
        for mono, c in gp.items():
            img = padd(img, pscal(phi_mono(mono), c, p), p)
        if not img:
            continue
        for ks in itertools.product(*[range(len(G)) for G in groupes]):
            coef = 1
            for s in range(m):
                coef = red(coef * A[s][Jp[s]][ks[s]], p)
                if not coef:
                    break
            if not coef:
                continue
            a = [0] * d
            for s in range(m):
                for u, t in enumerate(blocs_modes[s]):
                    a[t] = groupes[s][ks[s]][u]
            a = tuple(a)
            g[a] = padd(g.get(a, {}), pscal(img, coef, p), p)
    return g


def appliquer(T, dims, blocs_modes, A, p=0):
    """(A_1 ⊗ ... ⊗ A_m)(T regroupé)."""
    groupes = [list(itertools.product(*[range(dims[t]) for t in P])) for P in blocs_modes]
    pos = [{al: k for k, al in enumerate(G)} for G in groupes]
    out = {}
    for J, v in T.items():
        if not red(v, p):
            continue
        ks = [pos[s][tuple(J[t] for t in P)] for s, P in enumerate(blocs_modes)]
        for b in itertools.product(*[range(len(A[s])) for s in range(len(A))]):
            c = v
            for s in range(len(A)):
                c = red(c * A[s][b[s]][ks[s]], p)
            if c:
                out[b] = red(out.get(b, 0) + c, p)
    return {k: v for k, v in out.items() if red(v, p)}


def cert_doc(doc, nom, corps):
    for n, c, D, g in blocs(doc):
        if n == nom and c == corps:
            return g
    raise KeyError((nom, corps))


def ident(n):
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def cmd_transport(doc):
    """Certificats de base : I₃ (det, ℤ ; quadrique, 𝔽₂) ; W (bloc ℤ du document ; bloc 𝔽₂ du document)."""
    base = {("I3", 0): cert_I3_det(), ("I3", 2): cert_quadrique("I3", quadrique_I3())[0],
            ("W", 0): cert_doc(doc, "W", "Z"), ("W", 2): cert_doc(doc, "W", "F2")}
    cas = []
    # S : aplatissement (12|3), lignes (a1,a2) ∈ {00,01,10,11}, colonnes a3 ; mineur colonnes = toutes,
    # lignes (00, 11, 01) : on construit A1 = M0^{-1} · sélection, A2 = identité 3×3.
    dimsS, TS = tenseur("S")
    lignes = [(0, 0), (1, 1), (0, 1)]
    G = list(itertools.product(range(2), range(2)))
    M0 = [[TS.get((a, b, c), 0) for c in range(3)] for (a, b) in lignes]
    M0inv = inverse(M0, 0)
    sel = [[1 if G[k] == lignes[r] else 0 for k in range(4)] for r in range(3)]
    A1 = matmul(M0inv, sel, 0)
    cas.append(("S depuis I₃, aplatissement (12|3)", "S", "I3", [[0, 1], [2]], [A1, ident(3)]))
    # ⟨3⟩ : aplatissement (1|23), colonnes (00, 11, 22)
    G3 = list(itertools.product(range(3), range(3)))
    sel3 = [[1 if G3[k] == (c, c) else 0 for k in range(9)] for c in range(3)]
    cas.append(("⟨3⟩ depuis I₃, aplatissement (1|23)", "U3", "I3", [[0], [1, 2]], [ident(3), sel3]))
    # W complété : projection du troisième mode F³ → F²
    cas.append(("W complété depuis W, projection", "Wc", "W", [[0], [1], [2]],
                [ident(2), ident(2), [[1, 0, 0], [0, 1, 0]]]))
    # W_d : bloc 1 = {1, 4, ..., d}, forme e1* sur les modes ≥ 4
    for d in (4, 5):
        Gd = list(itertools.product(*[range(2)] * (d - 2)))
        A1 = [[1 if (al[0] == b and all(x == 0 for x in al[1:])) else 0 for al in Gd] for b in range(2)]
        cas.append((f"W{d} depuis W, formes e₁* sur les modes 4..{d}", f"W{d}", "W",
                    [[0] + list(range(3, d)), [1], [2]], [A1, ident(2), ident(2)]))
    ok_all = True
    for titre, cible, source, bl, A in cas:
        dims, T = tenseur(cible)
        dimsp, Tp = tenseur(source)
        image = appliquer(T, dims, bl, A, 0)
        assert image == {k: v for k, v in Tp.items()}, (titre, image)
        d, m = len(dims), len(dimsp)
        for p in (0, 2):
            g = transport(base[(source, p)], dimsp, bl, A, dims, p)
            ok, dm = verifier_certificat(g, T, dims, p)
            k = 3 if p == 0 else 2
            print(f"  {titre} : Φ(T) = {source} exact ; sur {'ℤ' if p == 0 else '𝔽₂'} somme = 1 : {ok}, "
                  f"degré {dm} (borne {k}·{d} = {k * d})")
            ok_all &= ok and dm <= k * d
    print("  verdict :", "OK" if ok_all else "ÉCHEC")
    return ok_all


# ---------------------------------------------------------------- témoin moitié-moitié
def cmd_moitie():
    ok_all = True
    for nom in ("I3", "W"):
        dims, T = tenseur(nom)
        d = len(dims)
        idx = list(itertools.product(*[range(n) for n in dims]))
        variables = [(t, a, i) for t in range(d) for a in range(dims[t]) for i in (0, 1)]
        for p in (0, 3):
            half = Fraction(1, 2)
            L = {(): Fraction(1)}
            for J in idx:
                for i in (0, 1):
                    L[list(Q(J, i))[0]] = half * T.get(J, 0)
            for K in idx:
                for J in idx:
                    mono = tuple(sorted(list(Q(K, 0))[0] + list(Q(J, 1))[0]))
                    L[mono] = half * T.get(K, 0) * T.get(J, 0)
            F = eqs(T, dims, 0)

            def Lval(P):
                return red(sum(c * L.get(m, 0) for m, c in P.items()), p) if p else sum(c * L.get(m, 0) for m, c in P.items())

            viol, total = 0, 0
            for e in range(0, 2 * d):
                for mono in itertools.combinations_with_replacement(variables, e):
                    mono = tuple(sorted(mono))
                    for J in idx:
                        total += 1
                        if Lval(pmul({mono: 1}, F[J])) != 0:
                            viol += 1
            # contrôle négatif : degré 2d (m de degré 2d) doit violer
            neg = 0
            for mono in itertools.combinations_with_replacement(variables, 2 * d):
                mono = tuple(sorted(mono))
                for J in idx:
                    if Lval(pmul({mono: 1}, F[J])) != 0:
                        neg += 1
                        break
                if neg:
                    break
            ok = viol == 0 and neg > 0 and L[()] == 1
            print(f"  {nom} sur {'ℚ' if p == 0 else '𝔽₃'} : {total} couples (m, J), deg m ≤ {2 * d - 1}, "
                  f"violations : {viol} ; au degré {2 * d} une violation trouvée : {neg > 0}")
            ok_all &= ok
    print("  verdict :", "OK" if ok_all else "ÉCHEC")
    return ok_all


# ---------------------------------------------------------------- algèbre linéaire sur 𝔽_p
def inv(x, p):
    return pow(x % p, p - 2, p)


def matmul(A, B, p):
    n, k, m = len(A), len(B), len(B[0])
    return [[red(sum(A[i][l] * B[l][j] for l in range(k)), p) if p else
             sum(A[i][l] * B[l][j] for l in range(k)) for j in range(m)] for i in range(n)]


def inverse(M, p):
    n = len(M)
    if p == 0:
        A = [[Fraction(x) for x in row] + [Fraction(1 if i == j else 0) for j in range(n)] for i, row in enumerate(M)]
    else:
        A = [[x % p for x in row] + [1 if i == j else 0 for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[piv] = A[piv], A[c]
        iv = (1 / A[c][c]) if p == 0 else inv(A[c][c], p)
        A[c] = [red(x * iv, p) for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [red(x - f * y, p) for x, y in zip(A[r], A[c])]
    out = [row[n:] for row in A]
    if p == 0:
        out = [[int(x) if x.denominator == 1 else x for x in row] for row in out]
    return out


def base_colonnes(M, p):
    """Base de l'espace engendré par les colonnes de M (liste de vecteurs colonnes)."""
    if not M or not M[0]:
        return []
    cols = [[M[i][j] % p for i in range(len(M))] for j in range(len(M[0]))]
    base, red_rows = [], []
    for v in cols:
        w = v[:]
        for (piv, b) in red_rows:
            if w[piv]:
                f = w[piv]
                w = [(x - f * y) % p for x, y in zip(w, b)]
        if any(w):
            piv = next(i for i, x in enumerate(w) if x)
            iw = inv(w[piv], p)
            w = [(x * iw) % p for x in w]
            # garder la forme réduite
            for k, (pv, b) in enumerate(red_rows):
                if b[piv]:
                    f = b[piv]
                    red_rows[k] = (pv, [(x - f * y) % p for x, y in zip(b, w)])
            red_rows.append((piv, w))
            base.append(v)
    return base


def rang(M, p):
    return len(base_colonnes(M, p))


def aplatissement(T, dims, P, p):
    Qm = [t for t in range(len(dims)) if t not in P]
    rows = list(itertools.product(*[range(dims[t]) for t in P]))
    cols = list(itertools.product(*[range(dims[t]) for t in Qm]))
    M = []
    for r in rows:
        ligne = []
        for c in cols:
            J = [0] * len(dims)
            for u, t in enumerate(P):
                J[t] = r[u]
            for u, t in enumerate(Qm):
                J[t] = c[u]
            ligne.append(T.get(tuple(J), 0) % p)
        M.append(ligne)
    return M


def appliquer_par_mode(T, dims, maps, p):
    """maps[t] : matrice k_t × n_t ; renvoie le tenseur image (dict) et ses dimensions."""
    cur = {J: v % p for J, v in T.items() if v % p}
    for t, M in enumerate(maps):
        new = {}
        for J, v in cur.items():
            for b in range(len(M)):
                c = (M[b][J[t]] * v) % p
                if c:
                    K = J[:t] + (b,) + J[t + 1:]
                    new[K] = (new.get(K, 0) + c) % p
        cur = {k: v for k, v in new.items() if v}
    return cur, [len(M) for M in maps]


class RangAuPlus2(Exception):
    pass


def lemme_P(T, p):
    """T concis dans K²⊗K²⊗K² (dict). Renvoie (G1, G2, G3) avec (G1⊗G2⊗G3)T = W, ou lève RangAuPlus2.
    Suit le § « faisceaux » de la démonstration."""
    M = [[[T.get((a, b, k), 0) % p for b in range(2)] for a in range(2)] for k in range(2)]

    def det2(X):
        return (X[0][0] * X[1][1] - X[0][1] * X[1][0]) % p

    def comb(s, t):
        return [[(s * M[0][a][b] + t * M[1][a][b]) % p for b in range(2)] for a in range(2)]

    points = [(1, 0), (0, 1)] + [(1, t) for t in range(1, min(p, 50))]
    st = next(((s, t) for s, t in points if det2(comb(s, t))), None)
    if st is None:
        raise AssertionError("faisceau singulier pour un tenseur concis : contredit le cas (a)")
    s0, t0 = st
    s1, t1 = (0, 1) if s0 != 0 else (1, 0)
    G3 = [[s0, t0], [s1, t1]]
    N1, N2 = comb(s0, t0), comb(s1, t1)
    A = inverse(N1, p)
    N = matmul(A, N2, p)
    if N[0][1] == 0 and N[1][0] == 0 and N[0][0] == N[1][1]:
        raise AssertionError("N scalaire : contredit l'indépendance des tranches")
    tr, dt = (N[0][0] + N[1][1]) % p, det2(N)
    disc = tr % p if p == 2 else (tr * tr - 4 * dt) % p
    if disc:
        raise RangAuPlus2("deux valeurs propres distinctes dans K")
    lam = dt % 2 if p == 2 else (tr * inv(2, p)) % p
    assert (lam * lam - dt) % p == 0 and (2 * lam - tr) % p == 0
    G3 = matmul([[1, 0], [(-lam) % p, 1]], G3, p)
    Z = [[(N[a][b] - (lam if a == b else 0)) % p for b in range(2)] for a in range(2)]
    v = [1, 0] if (Z[0][0] or Z[1][0]) else [0, 1]
    Zv = [(Z[0][0] * v[0] + Z[0][1] * v[1]) % p, (Z[1][0] * v[0] + Z[1][1] * v[1]) % p]
    P = [[Zv[0], v[0]], [Zv[1], v[1]]]
    Pinv = inverse(P, p)
    G1 = matmul(Pinv, A, p)
    Pt = [[P[0][0], P[1][0]], [P[0][1], P[1][1]]]
    G2 = matmul([[0, 1], [1, 0]], Pt, p)
    img, _ = appliquer_par_mode(T, [2, 2, 2], [G1, G2, G3], p)
    W = tenseur("W")[1]
    assert img == W, "le faisceau n'aboutit pas à W"
    return G1, G2, G3


def contraction_vers_W(T, dims, p, rng):
    """Construction de la démonstration (lemme de contraction). Renvoie (modes, maps par mode) avec
    Φ(T) = W sur les modes (m1, m2, m3) et des formes sur les autres, ou lève RangAuPlus2."""
    d = len(dims)
    for P in itertools.chain.from_iterable(itertools.combinations(range(d), k) for k in range(1, d)):
        if rang(aplatissement(T, dims, list(P), p), p) > 2:
            raise ValueError("un aplatissement est de rang ≥ 3 : hors du cas B")
    # étape 0 : concision
    lam_maps, r = [], []
    for t in range(d):
        B = base_colonnes(aplatissement(T, dims, [t], p), p)
        if not B:
            raise RangAuPlus2("tenseur nul")
        iota = [[B[k][i] for k in range(len(B))] for i in range(dims[t])]   # n_t × r_t
        rows = None
        for cand in itertools.combinations(range(dims[t]), len(B)):
            sub = [iota[i] for i in cand]
            if rang(sub, p) == len(B):
                rows = cand
                break
        subinv = inverse([iota[i] for i in rows], p)
        sel = [[1 if j == rows[k] else 0 for j in range(dims[t])] for k in range(len(B))]
        lam_maps.append(matmul(subinv, sel, p))       # r_t × n_t, λ_t ι_t = id
        r.append(len(B))
    Tt, dt = appliquer_par_mode(T, dims, lam_maps, p)
    actifs = [t for t in range(d) if r[t] == 2]
    if len(actifs) <= 2:
        raise RangAuPlus2("au plus deux modes de dimension 2")
    # tenseur concis T̂ sur les modes actifs (les modes de dimension 1 sont contractés par [1])
    That = {}
    for J, v in Tt.items():
        K = tuple(J[t] for t in actifs)
        That[K] = (That.get(K, 0) + v) % p
    That = {k: v for k, v in That.items() if v}
    e = len(actifs)
    if e == 3:
        G = lemme_P(That, p)
        cmaps = {actifs[0]: G[0], actifs[1]: G[1], actifs[2]: G[2]}
        triple = tuple(actifs)
    else:
        # étape 1 : regroupement des modes 3..e
        Ylist = list(itertools.product(*[range(2)] * (e - 2)))
        M3 = [[That.get((a1, a2) + y, 0) for (a1, a2) in itertools.product(range(2), range(2))] for y in Ylist]
        BU = base_colonnes(M3, p)
        if len(BU) == 1:
            raise RangAuPlus2("paquet regroupé de dimension 1")
        iota = [[BU[k][i] for k in range(2)] for i in range(len(Ylist))]
        rows = next(c for c in itertools.combinations(range(len(Ylist)), 2) if rang([iota[i] for i in c], p) == 2)
        lamY = matmul(inverse([iota[i] for i in rows], p),
                      [[1 if j == rows[k] else 0 for j in range(len(Ylist))] for k in range(2)], p)
        T2 = {}
        for (a1, a2) in itertools.product(range(2), range(2)):
            for c in range(2):
                v = sum(lamY[c][yk] * That.get((a1, a2) + y, 0) for yk, y in enumerate(Ylist)) % p
                if v:
                    T2[(a1, a2, c)] = v
        # T̂' ∈ K²⊗K²⊗U : contrôle
        for (a1, a2) in itertools.product(range(2), range(2)):
            for yk, y in enumerate(Ylist):
                v = sum(iota[yk][c] * T2.get((a1, a2, c), 0) for c in range(2)) % p
                assert v == That.get((a1, a2) + y, 0) % p
        G1, G2, G3 = lemme_P(T2, p)       # peut lever RangAuPlus2 (étape 2)
        H3 = inverse(G3, p)
        C0 = [sum(iota[yk][c] * H3[c][0] for c in range(2)) % p for yk in range(len(Ylist))]
        C1 = [sum(iota[yk][c] * H3[c][1] for c in range(2)) % p for yk in range(len(Ylist))]
        # étape 3 : C0 de rang un
        C0t = {y: C0[k] for k, y in enumerate(Ylist) if C0[k]}
        vs, Bs, Binv = [], [], []
        for s in range(e - 2):
            Ms = aplatissement(C0t, [2] * (e - 2), [s], p)
            Bc = base_colonnes(Ms, p)
            assert len(Bc) == 1, "C0 n'est pas de rang un : contredit l'inégalité par blocs"
            v = Bc[0]
            w = [1, 0] if v[1] % p else [0, 1]
            Bmat = [[v[0], w[0]], [v[1], w[1]]]
            vs.append(v)
            Bs.append(Bmat)
            Binv.append(inverse(Bmat, p))       # lignes : v*, w*
        # coordonnées γ_R de C1 dans la base produit
        gam = {}
        for R in itertools.product(range(2), repeat=e - 2):
            s_ = 0
            for k, y in enumerate(Ylist):
                if C1[k]:
                    c = C1[k]
                    for s in range(e - 2):
                        c = c * Binv[s][R[s]][y[s]] % p
                    s_ += c
            gam[R] = s_ % p
        nonvides = [R for R in gam if gam[R] and any(R)]
        assert nonvides, "C1 proportionnel à C0 : contredit l'indépendance"
        Rstar = rng.choice(nonvides)
        j = rng.choice([s for s in range(e - 2) if Rstar[s]])
        R0 = set(s for s in range(e - 2) if Rstar[s] and s != j)
        ordre = list(R0)
        rng.shuffle(ordre)
        for s in ordre:               # descente vers un ensemble minimal pour l'inclusion
            essai = R0 - {s}
            R = tuple(1 if (x in essai or x == j) else 0 for x in range(e - 2))
            if gam[R]:
                R0 = essai
        for s in R0:                  # contrôle de minimalité
            R = tuple(1 if (x in R0 - {s} or x == j) else 0 for x in range(e - 2))
            assert gam[R] == 0
        formes = {}
        for s in range(e - 2):
            if s == j:
                continue
            vstar, wstar = Binv[s][0], Binv[s][1]
            formes[s] = [[(vstar[a] + (wstar[a] if s in R0 else 0)) % p for a in range(2)]]
        # Λ(C0), Λ(C1)
        def Lam(C):
            out = [0, 0]
            for k, y in enumerate(Ylist):
                if C[k]:
                    c = C[k]
                    for s in range(e - 2):
                        if s != j:
                            c = c * formes[s][0][y[s]] % p
                    out[y[j]] = (out[y[j]] + c) % p
            return out
        c0, c1 = Lam(C0), Lam(C1)
        # C0 = κ·v_3⊗…⊗v_d (κ ≠ 0 : scalaire absorbé dans un facteur) ; Λ(C0) = κ·v_j
        assert any(c0) and (c0[0] * vs[j][1] - c0[1] * vs[j][0]) % p == 0
        Bj = Binv[j]
        wcoord = (Bj[1][0] * c1[0] + Bj[1][1] * c1[1]) % p
        assert wcoord == gam[tuple(1 if (x in R0 or x == j) else 0 for x in range(e - 2))] and wcoord
        A3 = inverse([[c0[0], c1[0]], [c0[1], c1[1]]], p)
        cmaps = {actifs[0]: G1, actifs[1]: G2, actifs[2 + j]: A3}
        for s, fm in formes.items():
            cmaps[actifs[2 + s]] = fm
        triple = (actifs[0], actifs[1], actifs[2 + j])
    maps = []
    for t in range(d):
        if r[t] == 1:
            maps.append(lam_maps[t])                 # forme [1] ∘ λ_t
        else:
            maps.append(matmul(cmaps[t], lam_maps[t], p))
    return triple, maps


def verifie_W(T, dims, triple, maps, p):
    img, _ = appliquer_par_mode(T, dims, maps, p)
    W = tenseur("W")[1]
    out = {}
    for J, v in img.items():
        K = tuple(J[t] for t in triple)
        out[K] = (out.get(K, 0) + v) % p
    return {k: v for k, v in out.items() if v} == W


def tangent_aleatoire(d, p, rng, actifs_min=3):
    """λ v1⊗...⊗vd + Σ_t v1⊗..⊗u_t⊗..⊗vd, puis plongement aléatoire des modes (dimensions 1..3)."""
    while True:
        v = [[rng.randrange(p), rng.randrange(p)] for _ in range(d)]
        if all(any(x) for x in v):
            break
    act = rng.sample(range(d), rng.randint(actifs_min, d))
    u = []
    for t in range(d):
        if t in act:
            while True:
                w = [rng.randrange(p), rng.randrange(p)]
                if (v[t][0] * w[1] - v[t][1] * w[0]) % p:
                    break
            u.append(w)
        else:
            c = rng.randrange(p)
            u.append([c * v[t][0] % p, c * v[t][1] % p])
    lam = rng.randrange(p)
    T = {}
    for J in itertools.product(range(2), repeat=d):
        s = lam
        for t in range(d):
            s = s * v[t][J[t]] % p
        for t0 in range(d):
            c = 1
            for t in range(d):
                c = c * (u[t][J[t]] if t == t0 else v[t][J[t]]) % p
            s = (s + c) % p
        if s:
            T[J] = s
    # plongements : modes inactifs éventuellement réduits à la dimension 1
    maps, dims = [], []
    for t in range(d):
        if t not in act and rng.random() < 0.4:
            # projection sur la droite de v_t : la forme φ avec φ(v_t) = 1
            if v[t][0] % p:
                maps.append([[inv(v[t][0], p), 0]])
            else:
                maps.append([[0, inv(v[t][1], p)]])
            dims.append(1)
        else:
            n = rng.choice([2, 2, 3])
            while True:
                E = [[rng.randrange(p) for _ in range(2)] for _ in range(n)]
                if rang(E, p) == 2:
                    break
            maps.append(E)
            dims.append(n)
    T2, _ = appliquer_par_mode(T, [2] * d, maps, p)
    return T2, dims, len(act)


def rang_au_plus_2_aleatoire(d, p, rng):
    T = {}
    for _ in range(2):
        vs = [[rng.randrange(p), rng.randrange(p)] for _ in range(d)]
        for J in itertools.product(range(2), repeat=d):
            c = 1
            for t in range(d):
                c = c * vs[t][J[t]] % p
            T[J] = (T.get(J, 0) + c) % p
    return {k: v for k, v in T.items() if v}, [2] * d


def cmd_lemmeB(N=60, graine=96):
    rng = random.Random(graine)
    Wcert = None
    ok_all = True
    stats = {}
    for p in (2, 3, 5, 7, 1000003):
        for d in (3, 4, 5, 6):
            n_ok = n_tot = 0
            for _ in range(N if d < 6 else N // 3):
                T, dims, na = tangent_aleatoire(d, p, rng)
                n_tot += 1
                try:
                    triple, maps = contraction_vers_W(T, dims, p, rng)
                except RangAuPlus2 as ex:
                    print("  ÉCHEC : rang ≤ 2 annoncé pour un tangent à", na, "modes actifs", ex)
                    ok_all = False
                    continue
                if verifie_W(T, dims, triple, maps, p):
                    n_ok += 1
                else:
                    ok_all = False
            # tenseurs de rang ≤ 2 : la construction doit conclure « rang ≤ 2 »
            n_r2 = 0
            for _ in range(10):
                T, dims = rang_au_plus_2_aleatoire(d, p, rng)
                if not T:
                    n_r2 += 1
                    continue
                try:
                    contraction_vers_W(T, dims, p, rng)
                    ok_all = False
                except RangAuPlus2:
                    n_r2 += 1
            stats[(p, d)] = (n_ok, n_tot, n_r2)
            print(f"  p = {p}, d = {d} : Φ(T) = W vérifié pour {n_ok}/{n_tot} tangents (≥ 3 modes actifs, "
                  f"formats 1..3) ; rang ≤ 2 reconnu pour {n_r2}/10 tenseurs de rang ≤ 2")
    # transport du certificat de W (bloc du document, ou reconstruit) sur quelques cas, formats 2
    return ok_all, stats


def cmd_lemmeB_transport(doc, graine=7):
    rng = random.Random(graine)
    WZ = cert_doc(doc, "W", "Z")
    WF2 = cert_doc(doc, "W", "F2")
    ok_all = True
    for p, d in ((3, 4), (5, 4), (7, 5), (1000003, 4), (2, 4), (2, 5), (3, 5)):
        while True:
            T, dims, na = tangent_aleatoire(d, p, rng)
            if all(n <= 2 for n in dims):
                break
        triple, maps = contraction_vers_W(T, dims, p, rng)
        assert verifie_W(T, dims, triple, maps, p)
        autres = [t for t in range(d) if t not in triple]
        bl = [[triple[0]] + autres, [triple[1]], [triple[2]]]
        G = list(itertools.product(*[range(dims[t]) for t in bl[0]]))
        A1 = []
        for b in range(2):
            ligne = []
            for al in G:
                c = maps[triple[0]][b][al[0]]
                for u, t in enumerate(autres):
                    c = c * maps[t][0][al[1 + u]] % p
                ligne.append(c)
            A1.append(ligne)
        A = [A1, maps[triple[1]], maps[triple[2]]]
        assert appliquer(T, dims, bl, A, p) == tenseur("W")[1]
        cert = WF2 if p == 2 else WZ
        g = transport(cert, [2, 2, 2], bl, A, dims, p)
        ok, dm = verifier_certificat(g, T, dims, p)
        k = 2 if p == 2 else 3
        print(f"  p = {p}, d = {d}, format {dims}, modes retenus {tuple(x + 1 for x in triple)} : "
              f"certificat transporté, somme = 1 mod p : {ok}, degré {dm} (borne {k * d})")
        ok_all &= ok and dm <= k * d
    return ok_all


def cmd_exhaustif_F2():
    p = 2
    d = 4
    bip = [list(P) for k in (1, 2) for P in itertools.combinations(range(d), k) if not (k == 2 and 0 not in P)]
    rng = random.Random(1)
    cnt = {"aplat<=2": 0, "W": 0, "rang<=2": 0}
    idx = list(itertools.product(range(2), repeat=d))
    for code in range(1 << 16):
        T = {idx[k]: 1 for k in range(16) if code >> k & 1}
        if any(rang(aplatissement(T, [2] * d, P, p), p) > 2 for P in bip):
            continue
        cnt["aplat<=2"] += 1
        try:
            triple, maps = contraction_vers_W(T, [2] * d, p, rng)
            assert verifie_W(T, [2] * d, triple, maps, p)
            cnt["W"] += 1
        except RangAuPlus2:
            cnt["rang<=2"] += 1
    print(f"  2⁴ sur 𝔽₂ : {cnt['aplat<=2']} tenseurs à aplatissements ≤ 2 ; construction aboutie à W "
          f"(Φ(T) = W vérifié) : {cnt['W']} ; conclusion « rang ≤ 2 » : {cnt['rang<=2']} "
          f"(A et B : 3 328, 810, 2 518)")
    return cnt == {"aplat<=2": 3328, "W": 810, "rang<=2": 2518}


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "tout"
    doc = sys.argv[2] if len(sys.argv) > 2 else None
    res = True
    if cmd in ("certificats", "tout"):
        print("== Certificats recopiés dans la démonstration")
        res &= cmd_certificats(doc)
    if cmd in ("base", "tout"):
        n = 1000003
        premier = all(n % k for k in range(2, int(n ** 0.5) + 1))
        print("== 1 000 003 est premier (divisions d'essai jusqu'à 1000) :", premier)
        res &= premier
        print("== Certificats de base démontrés à la main")
        res &= cmd_base()
    if cmd in ("transport", "tout"):
        print("== Lemme de transport sur les témoins")
        res &= cmd_transport(doc)
    if cmd in ("moitie", "tout"):
        print("== Témoin moitié-moitié (force brute)")
        res &= cmd_moitie()
    if cmd in ("lemmeB", "tout"):
        print("== Construction du lemme de contraction")
        N = int(sys.argv[3]) if len(sys.argv) > 3 else 60
        ok, _ = cmd_lemmeB(N)
        res &= ok
        print("== Transport du certificat de W par la contraction construite")
        res &= cmd_lemmeB_transport(doc)
        print("== Parcours exhaustif 2⁴ sur 𝔽₂")
        res &= cmd_exhaustif_F2()
    print("VERDICT GLOBAL :", "OK" if res else "ÉCHEC")
    sys.exit(0 if res else 1)


if __name__ == "__main__":
    main()
