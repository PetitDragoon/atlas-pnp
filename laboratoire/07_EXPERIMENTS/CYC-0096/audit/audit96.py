#!/usr/bin/env python3
"""CYC-0096 · Rejeu de l'auditeur (code neuf, Python 3 standard, arithmétique exacte).

Sous-commandes (depuis la racine du projet) :
  python3 -I -B laboratoire/07_EXPERIMENTS/CYC-0096/audit/audit96.py blocs
      Lit les trois blocs « CERTIFICAT … FIN » de la v2, les développe formellement
      (aucune évaluation en un point), contrôle somme = 1, degré atteint, équilibre ;
      réduit le bloc ℤ modulo 2 ; contrôle négatif ; compare aux fichiers JSON de C
      et aux listes Lean de Degre.lean (texte des commentaires et termes).
  ... audit96.py dual
      Témoin « moitié-moitié » T/2 pour I₃ et W sur ℚ (Fraction) : L(m·f_J) = 0 pour
      tout monôme m de degré ≤ 2d − 1 en toutes les variables, sans graduation ;
      L(1) = 1 ; contrôle qu'une violation apparaît dès deg m = 2d.
  ... audit96.py contraction [graine]
      Construction du lemme 7.1 (étapes 0 à 3, lemme 6.2) programmée à neuf, sur des
      tenseurs 2⁴ tirés au hasard (orbites de W₄ et de W⊗e₁, tenseurs tangents, rang 2,
      plongements 3×2×3×2), sur ℚ, 𝔽₂, 𝔽₃, 𝔽₅, 𝔽₇, 𝔽₁₀₀₀₀₀₃ ; vérifie Φ(T) = W exactement.
  ... audit96.py exhaustif2
      Les 2¹⁶ tenseurs 2⁴ de 𝔽₂ : filtre « tous les aplatissements ≤ 2 », construction
      du lemme 7.1, et pour chaque issue « rang ≤ 2 » une décomposition explicite sur 𝔽₄.
  ... audit96.py tout
"""
import itertools
import json
import os
import random
import re
import sys
from fractions import Fraction

RACINE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
V2 = os.path.join(RACINE, "laboratoire/05_PROOFS/DRAFTS/CYC-0096-v2.md")
LEAN = os.path.join(RACINE, "laboratoire/06_LEAN/CYC-0096/Degre.lean")
CDIR = os.path.join(RACINE, "laboratoire/07_EXPERIMENTS/CYC-0096/C/certificats")

ECHECS = []


def verdict(ok, msg):
    print(("  OK    " if ok else "  ECHEC ") + msg)
    if not ok:
        ECHECS.append(msg)


# ---------------------------------------------------------------------------
# 1. Polynômes formels : dict {monôme: coefficient}, monôme = tuple trié de
#    variables (t, a, i) avec répétition ; t mode (0..d-1), a indice (0..), i ∈ {0, 1}.
# ---------------------------------------------------------------------------

def pnorm(p, mod):
    q = {}
    for m, c in p.items():
        if mod:
            c %= mod
        if c:
            q[m] = c
    return q


def padd(p, q, mod, s=1):
    r = dict(p)
    for m, c in q.items():
        r[m] = r.get(m, 0) + s * c
    return pnorm(r, mod)


def pmul(p, q, mod):
    r = {}
    for m1, c1 in p.items():
        for m2, c2 in q.items():
            m = tuple(sorted(m1 + m2))
            r[m] = r.get(m, 0) + c1 * c2
    return pnorm(r, mod)


def pdeg(p):
    return max((len(m) for m in p), default=-1)


def equations(shape, T):
    """f_J = Q_{1,J} + Q_{2,J} − T_J, construites depuis la définition de l'énoncé."""
    eqs = {}
    for J in itertools.product(*[range(n) for n in shape]):
        f = {}
        for i in (0, 1):
            m = tuple(sorted((t, J[t], i) for t in range(len(shape))))
            f[m] = f.get(m, 0) + 1
        if T.get(J, 0):
            f[()] = f.get((), 0) - T[J]
        eqs[J] = f
    return eqs


NOMS = {"x": (0, 0), "X": (0, 1), "y": (1, 0), "Y": (1, 1), "z": (2, 0), "Z": (2, 1)}


def lire_terme(s):
    """'2*x1*y1*z2' → (2, monôme) ; '1' → (1, ())."""
    coef = 1
    vs = []
    for fac in s.split("*"):
        fac = fac.strip()
        if re.fullmatch(r"\d+", fac):
            coef *= int(fac)
        else:
            mt = re.fullmatch(r"([xXyYzZ])(\d+)", fac)
            assert mt, "facteur illisible : " + fac
            t, i = NOMS[mt.group(1)]
            vs.append((t, int(mt.group(2)) - 1, i))
    return coef, tuple(sorted(vs))


def lire_poly(expr):
    expr = expr.strip()
    if expr == "0":
        return {}
    toks = re.split(r"\s*([+-])\s*", " " + expr)
    p = {}
    signe = 1
    for tok in toks:
        tok = tok.strip()
        if tok == "":
            continue
        if tok == "+":
            signe = 1
            continue
        if tok == "-":
            signe = -1
            continue
        c, m = lire_terme(tok)
        p[m] = p.get(m, 0) + signe * c
        signe = 1
    return pnorm(p, 0)


def lire_blocs(chemin):
    texte = open(chemin, encoding="utf-8").read()
    blocs = {}
    for mt in re.finditer(r"CERTIFICAT (\S+) (\S+) (\d+)\n(.*?)\nFIN", texte, re.S):
        nom = (mt.group(1), mt.group(2), int(mt.group(3)))
        g = {}
        lignes = {}
        for ligne in mt.group(4).splitlines():
            mm = re.fullmatch(r"g\[([\d,]+)\] = (.*)", ligne.strip())
            assert mm, "ligne illisible : " + ligne
            J = tuple(int(x) - 1 for x in mm.group(1).split(","))
            g[J] = lire_poly(mm.group(2))
            lignes[J] = ligne.strip()
        blocs[nom] = (g, lignes)
    return blocs


def equilibre(m, d):
    c = [[0, 0] for _ in range(d)]
    for (t, a, i) in m:
        c[t][i] += 1
    return all(c[t] == c[0] for t in range(d))


def controle_certificat(nom, shape, T, g, mod, D_attendu):
    eqs = equations(shape, T)
    total = {}
    dmax = -1
    nterm = 0
    for J, gJ in g.items():
        gJ = pnorm(gJ, mod)
        nterm += len(gJ)
        prod = pmul(gJ, eqs[J], mod)
        dmax = max(dmax, pdeg(prod))
        total = padd(total, prod, mod)
    eq1 = total == {(): 1}
    eqb = all(equilibre(m, len(shape)) for gJ in g.values() for m in pnorm(gJ, mod))
    corps = "Z" if mod == 0 else "F%d" % mod
    verdict(eq1 and dmax == D_attendu and eqb,
            "%s sur %s : somme = 1 : %s ; degré max des g_J·f_J = %d (attendu %d) ; %d termes ; multiplicateurs équilibrés : %s"
            % (nom, corps, eq1, dmax, D_attendu, nterm, eqb))
    return eq1, dmax


def tenseurs():
    I3 = {(a, a): 1 for a in range(3)}
    W = {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
    return {"I3": ([3, 3], I3), "W": ([2, 2, 2], W)}


def lire_json_C(nom):
    dat = json.load(open(os.path.join(CDIR, nom), encoding="utf-8"))
    var = {int(k): tuple(v) for k, v in dat["variables"].items()}
    g = {}
    for terme in dat["certificat"]:
        J = tuple(terme["a"])
        m = []
        for v in terme["mu"]:
            t, a, i = var[v]
            m.append((t, a, i))
        m = tuple(sorted(m))
        c = Fraction(terme["coef"])
        assert c.denominator == 1
        g.setdefault(J, {})
        g[J][m] = g[J].get(m, 0) + int(c)
    return {J: pnorm(p, 0) for J, p in g.items()}


def egal_famille(g1, g2, mod):
    cles = set(g1) | set(g2)
    return all(pnorm(g1.get(J, {}), mod) == pnorm(g2.get(J, {}), mod) for J in cles)


def lire_lean():
    """Listes gW9, gW6, gI4 de Degre.lean : commentaires et termes."""
    texte = open(LEAN, encoding="utf-8").read()
    res = {}
    for nomlean, d in (("gW9", 3), ("gW6", 3), ("gI4", 2)):
        mt = re.search(r"def %s : List \(List \(Int × List Nat\)\) := \[\n(.*?)\]\]\n" % nomlean, texte, re.S)
        corps = mt.group(1) + "]"
        coms, polys = [], []
        for ligne in corps.splitlines():
            ligne = ligne.strip()
            if ligne.startswith("--"):
                coms.append(ligne[2:].strip())
            elif ligne.startswith("["):
                p = {}
                for c, vs in re.findall(r"\((-?\d+), \[([^\]]*)\]\)", ligne):
                    m = []
                    for v in re.findall(r"([xXyYzZ]) (\d+)", vs):
                        t, i = NOMS[v[0]]
                        m.append((t, int(v[1]) - 1, i))
                    m = tuple(sorted(m))
                    p[m] = p.get(m, 0) + int(c)
                polys.append(pnorm(p, 0))
        Js = list(itertools.product(*[range(3 if d == 2 else 2)] * d))
        res[nomlean] = ({J: polys[k] for k, J in enumerate(Js)}, {J: coms[k] for k, J in enumerate(Js)})
    return res


def cmd_blocs():
    print("== Certificats recopiés dans la v2 (", os.path.relpath(V2, RACINE), ")")
    blocs = lire_blocs(V2)
    print("  blocs trouvés :", sorted(blocs))
    T = tenseurs()
    gW9, lW9 = blocs[("W", "Z", 9)]
    gW6, lW6 = blocs[("W", "F2", 6)]
    gI4, lI4 = blocs[("I3", "F2", 4)]
    controle_certificat("bloc W Z 9", *T["W"], gW9, 0, 9)
    for p in (3, 5, 7, 1000003):
        controle_certificat("bloc W Z 9", *T["W"], gW9, p, 9)
    controle_certificat("bloc W Z 9 réduit mod 2", *T["W"], gW9, 2, 6)
    controle_certificat("bloc W F2 6", *T["W"], gW6, 2, 6)
    controle_certificat("bloc I3 F2 4", *T["I3"], gI4, 2, 4)
    # contrôles négatifs
    eqs = equations(*T["W"])
    mut = {J: dict(p) for J, p in gW9.items()}
    m222 = list(mut[(1, 1, 1)])[0]
    mut[(1, 1, 1)][m222] = -2
    tot = {}
    for J, gJ in mut.items():
        tot = padd(tot, pmul(gJ, eqs[J], 0), 0)
    verdict(tot != {(): 1}, "contrôle négatif : bloc W Z 9 avec −2 au lieu de −4 dans g[2,2,2] → somme ≠ 1 (%d monômes non nuls hors de 1)" % len([m for m in tot if m != ()]))
    tot = {}
    for J, gJ in gW6.items():
        tot = padd(tot, pmul(gJ, eqs[J], 0), 0)
    verdict(tot != {(): 1}, "contrôle négatif : bloc W F2 6 lu sur ℤ → somme ≠ 1 (coefficient constant %s)" % tot.get((), 0))
    mut = {J: dict(p) for J, p in gW6.items()}
    vieux = ((0, 0, 0), (1, 0, 0), (2, 0, 0))
    del mut[(0, 1, 1)][vieux]
    mut[(0, 1, 1)][tuple(sorted(vieux + ((0, 0, 0),)))] = 1
    tot = {}
    for J, gJ in mut.items():
        tot = padd(tot, pmul(gJ, eqs[J], 2), 2)
    verdict(tot != {(): 1}, "contrôle négatif : x1*y1*z1 → x1²*y1*z1 dans g[1,2,2] du bloc F2 (égal comme fonction sur 𝔽₂) → somme ≠ 1 dans 𝔽₂[V]")
    # comparaison avec les fichiers de C
    print("== Comparaison avec les fichiers JSON de l'explorateur C")
    verdict(egal_famille(gW9, lire_json_C("W_p0_K2.json"), 0), "bloc W Z 9 = C/certificats/W_p0_K2.json, multiplicateur par multiplicateur, sur ℤ")
    verdict(egal_famille(gW6, lire_json_C("W_p2_K1.json"), 2), "bloc W F2 6 = C/certificats/W_p2_K1.json, modulo 2")
    verdict(egal_famille(gI4, lire_json_C("I3_p2_K1.json"), 2), "bloc I3 F2 4 = C/certificats/I3_p2_K1.json, modulo 2")
    # comparaison avec Lean
    print("== Comparaison avec Degre.lean (", os.path.relpath(LEAN, RACINE), ")")
    lean = lire_lean()
    for nomlean, (g, lignes), mod in (("gW9", (gW9, lW9), 0), ("gW6", (gW6, lW6), 0), ("gI4", (gI4, lI4), 0)):
        gl, cl = lean[nomlean]
        verdict(egal_famille(g, gl, mod), "%s : termes Lean = bloc de la v2, sur ℤ (coefficients entiers recopiés)" % nomlean)
        verdict(all(cl[J] == lignes.get(J, cl[J]) for J in cl) and all(J in cl for J in lignes),
                "%s : commentaires Lean = lignes de la v2, caractère pour caractère" % nomlean)


# ---------------------------------------------------------------------------
# 2. Témoin dual « moitié-moitié »
# ---------------------------------------------------------------------------

def cmd_dual():
    print("== Témoin T/2 sur ℚ, sans graduation, tous monômes de degré ≤ 2d − 1")
    for nom, (shape, T) in tenseurs().items():
        d = len(shape)
        Js = list(itertools.product(*[range(n) for n in shape]))
        variables = [(t, a, i) for t in range(d) for a in range(shape[t]) for i in (0, 1)]
        Q = {(i, J): tuple(sorted((t, J[t], i) for t in range(d))) for i in (0, 1) for J in Js}
        L = {(): Fraction(1)}
        for J in Js:
            for i in (0, 1):
                L[Q[(i, J)]] = Fraction(T.get(J, 0), 2)
        for K in Js:
            for J in Js:
                L[tuple(sorted(Q[(0, K)] + Q[(1, J)]))] = Fraction(T.get(K, 0) * T.get(J, 0), 2)

        def ev(m):
            return L.get(m, 0)

        for dm, attendu in ((2 * d - 1, True), (2 * d, False)):
            couples = 0
            viol = 0
            for k in range(dm + 1):
                for m in itertools.combinations_with_replacement(variables, k):
                    for J in Js:
                        couples += 1
                        val = ev(tuple(sorted(m + Q[(0, J)]))) + ev(tuple(sorted(m + Q[(1, J)]))) - T.get(J, 0) * ev(m)
                        if val != 0:
                            viol += 1
            if attendu:
                verdict(viol == 0 and L[()] == 1,
                        "%s (d = %d) : %d couples (m, J) avec deg m ≤ %d, %d violation ; L(1) = 1 ; dénominateur 2 ; exclut tout certificat de degré ≤ %d"
                        % (nom, d, couples, dm, viol, 3 * d - 1))
            else:
                verdict(viol > 0, "%s : au degré deg m ≤ %d, %d violations (le témoin ne va pas plus loin)" % (nom, dm, viol))
        # réduction modulo 3 : même contrôle, 1/2 = 2 dans 𝔽₃
        viol = 0
        for k in range(2 * d):
            for m in itertools.combinations_with_replacement(variables, k):
                for J in Js:
                    val = ev(tuple(sorted(m + Q[(0, J)]))) + ev(tuple(sorted(m + Q[(1, J)]))) - T.get(J, 0) * ev(m)
                    if (val.numerator * pow(val.denominator, -1, 3)) % 3:
                        viol += 1
        verdict(viol == 0, "%s : même témoin réduit dans 𝔽₃ (1/2 = 2) : %d violation" % (nom, viol))


# ---------------------------------------------------------------------------
# 3. Corps et algèbre linéaire
# ---------------------------------------------------------------------------

class Corps:
    def __init__(self, p):
        self.p = p

    def c(self, x):
        return Fraction(x) if self.p == 0 else x % self.p

    def inv(self, x):
        if self.p == 0:
            return 1 / Fraction(x)
        return pow(x, -1, self.p) if self.p > 2 else 1

    def nul(self, x):
        return x == 0 if self.p == 0 else x % self.p == 0

    def __repr__(self):
        return "Q" if self.p == 0 else "F%d" % self.p


def red(K, x):
    return K.c(x)


def mat_rang(K, M):
    M = [[red(K, x) for x in ligne] for ligne in M]
    r = 0
    nl = len(M)
    nc = len(M[0]) if M else 0
    for c in range(nc):
        piv = next((i for i in range(r, nl) if not K.nul(M[i][c])), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = K.inv(M[r][c])
        M[r] = [red(K, x * iv) for x in M[r]]
        for i in range(nl):
            if i != r and not K.nul(M[i][c]):
                f = M[i][c]
                M[i] = [red(K, a - f * b) for a, b in zip(M[i], M[r])]
        r += 1
    return r


def base_colonnes(K, M):
    """Colonnes de M formant une base de son espace des colonnes (n × r)."""
    nl = len(M)
    cols = []
    for c in range(len(M[0])):
        essai = cols + [[M[i][c] for i in range(nl)]]
        if mat_rang(K, [[col[i] for col in essai] for i in range(nl)]) == len(essai):
            cols = essai
    return [[cols[k][i] for k in range(len(cols))] for i in range(nl)]


def mat_inv(K, M):
    n = len(M)
    A = [[red(K, x) for x in ligne] + [red(K, 1 if i == j else 0) for j in range(n)] for i, ligne in enumerate(M)]
    for c in range(n):
        piv = next((i for i in range(c, n) if not K.nul(A[i][c])), None)
        if piv is None:
            return None
        A[c], A[piv] = A[piv], A[c]
        iv = K.inv(A[c][c])
        A[c] = [red(K, x * iv) for x in A[c]]
        for i in range(n):
            if i != c and not K.nul(A[i][c]):
                f = A[i][c]
                A[i] = [red(K, a - f * b) for a, b in zip(A[i], A[c])]
    return [ligne[n:] for ligne in A]


def mat_mul(K, A, B):
    return [[red(K, sum(A[i][k] * B[k][j] for k in range(len(B)))) for j in range(len(B[0]))] for i in range(len(A))]


def inverse_gauche(K, iota):
    """iota : n × r de rang r. Rend λ : r × n avec λ·iota = I_r (r lignes pivots)."""
    n, r = len(iota), len(iota[0])
    lignes = []
    for i in range(n):
        essai = lignes + [i]
        if mat_rang(K, [iota[k] for k in essai]) == len(essai):
            lignes = essai
        if len(lignes) == r:
            break
    R = [iota[k] for k in lignes]
    Ri = mat_inv(K, R)
    lam = [[0] * n for _ in range(r)]
    for a in range(r):
        for b, k in enumerate(lignes):
            lam[a][k] = Ri[a][b]
    return lam


# Tenseurs : (shape, dict J → valeur non nulle)

def t_get(T, J):
    return T[1].get(J, 0)


def aplatir(K, T, P):
    shape, _ = T
    d = len(shape)
    Q = [t for t in range(d) if t not in P]
    lig = list(itertools.product(*[range(shape[t]) for t in P]))
    col = list(itertools.product(*[range(shape[t]) for t in Q]))
    M = []
    for l in lig:
        ligne = []
        for c in col:
            J = [0] * d
            for t, v in zip(P, l):
                J[t] = v
            for t, v in zip(Q, c):
                J[t] = v
            ligne.append(t_get(T, tuple(J)))
        M.append(ligne)
    return M


def appliquer(K, T, t, A):
    """Applique la matrice A (n' × n_t) au mode t."""
    shape, val = T
    nouv = {}
    for J, v in val.items():
        for b in range(len(A)):
            c = A[b][J[t]]
            if not K.nul(c):
                J2 = J[:t] + (b,) + J[t + 1:]
                nouv[J2] = nouv.get(J2, 0) + v * c
    shape2 = list(shape)
    shape2[t] = len(A)
    return (shape2, {J: red(K, v) for J, v in nouv.items() if not K.nul(v)})


def egal_t(K, T1, T2):
    if list(T1[0]) != list(T2[0]):
        return False
    cles = set(T1[1]) | set(T2[1])
    return all(K.nul(T1[1].get(J, 0) - T2[1].get(J, 0)) for J in cles)


WT = ([2, 2, 2], {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1})


def tous_aplatissements(T):
    d = len(T[0])
    for k in range(1, d):
        for P in itertools.combinations(range(d), k):
            if 0 in P:  # (P | Q) et (Q | P) ont même rang
                yield list(P)


def appl_spec(K, T, spec):
    """Φ(T) : trois modes retenus (p, q, j) avec A_p, A_q, A_j (2 × n), formes ℓ_k sur les autres."""
    shape, val = T
    p, q, j = spec["modes"]
    Ap, Aq, Aj = spec["A"]
    formes = spec["formes"]
    res = {}
    for J, v in val.items():
        f = v
        for k, l in formes.items():
            f = f * l[J[k]]
        if K.nul(f):
            continue
        for a in range(2):
            for b in range(2):
                for c in range(2):
                    x = f * Ap[a][J[p]] * Aq[b][J[q]] * Aj[c][J[j]]
                    if not K.nul(x):
                        res[(a, b, c)] = res.get((a, b, c), 0) + x
    return ([2, 2, 2], {J: red(K, v) for J, v in res.items() if not K.nul(v)})


# ---------------------------------------------------------------------------
# 4. Lemme 6.2 (faisceaux 2 × 2 × 2) et lemme 7.1 (contraction)
# ---------------------------------------------------------------------------

def det2(K, M):
    return red(K, M[0][0] * M[1][1] - M[0][1] * M[1][0])


def faisceau(K, T):
    """T concis 2×2×2. Rend ('W', (G1, G2, G3)) avec (G1⊗G2⊗G3)T = W, ou ('rang<=2', motif), ou ('ECHEC', motif)."""
    M = [[[t_get(T, (a, b, k)) for b in range(2)] for a in range(2)] for k in range(2)]

    def comb(s, t):
        return [[red(K, s * M[0][a][b] + t * M[1][a][b]) for b in range(2)] for a in range(2)]

    points = [(1, 0), (0, 1), (1, 1)]
    if K.p == 0 or K.p > 2:
        points += [(1, t) for t in range(2, 6)]
    s0t0 = next((pt for pt in points if not K.nul(det2(K, comb(*pt)))), None)
    if s0t0 is None:
        return ("ECHEC", "p(s,t) nul : contredit la concision (cas (a) du lemme 6.2)")
    s0, t0 = s0t0
    s1, t1 = (0, 1) if s0 != 0 else (1, 0)
    G3 = [[red(K, s0), red(K, t0)], [red(K, s1), red(K, t1)]]
    N1, N2 = comb(s0, t0), comb(s1, t1)
    N1i = mat_inv(K, N1)
    N = mat_mul(K, N1i, N2)
    tr = red(K, N[0][0] + N[1][1])
    de = det2(K, N)
    if N[0][1] == 0 and N[1][0] == 0 and K.nul(N[0][0] - N[1][1]):
        return ("ECHEC", "N scalaire : contredit l'indépendance des tranches")
    disc = red(K, tr * tr - 4 * de)
    if not K.nul(disc):
        return ("rang<=2", "valeurs propres distinctes sur la clôture")
    lam = red(K, tr * K.inv(2)) if K.p != 2 else red(K, de)
    Z = [[red(K, N[0][0] - lam), N[0][1]], [N[1][0], red(K, N[1][1] - lam)]]
    v = [1, 0] if not (K.nul(Z[0][0]) and K.nul(Z[1][0])) else [0, 1]
    Zv = [red(K, Z[0][0] * v[0] + Z[0][1] * v[1]), red(K, Z[1][0] * v[0] + Z[1][1] * v[1])]
    P = [[Zv[0], v[0]], [Zv[1], v[1]]]
    Pi = mat_inv(K, P)
    if Pi is None:
        return ("ECHEC", "Zv et v liés")
    E = [[1, 0], [red(K, -lam), 1]]
    G3 = mat_mul(K, E, G3)
    G1 = mat_mul(K, Pi, N1i)
    Pt = [[P[0][0], P[1][0]], [P[0][1], P[1][1]]]
    S = [[0, 1], [1, 0]]
    G2 = mat_mul(K, S, Pt)
    X = appliquer(K, appliquer(K, appliquer(K, T, 0, G1), 1, G2), 2, G3)
    if not egal_t(K, X, WT):
        return ("ECHEC", "forme normale ≠ W")
    return ("W", (G1, G2, G3))


def produit_tensoriel(K, vecteurs):
    res = {}
    for J in itertools.product(*[range(len(v)) for v in vecteurs]):
        x = 1
        for v, a in zip(vecteurs, J):
            x = x * v[a]
        if not K.nul(x):
            res[J] = red(K, x)
    return res


def contraction(K, T, rng, stats):
    """Construction du lemme 7.1 sur T (ordre d ≥ 3, format quelconque).
    Rend ('W', spec) avec Φ_spec(T) = W, ('rang<=2', motif) ou ('ECHEC', motif)."""
    shape, _ = T
    d = len(shape)
    # Étape 0 : concision
    iotas, lams = [], []
    for t in range(d):
        M = aplatir(K, T, [t])
        if mat_rang(K, M) == 0:
            return ("ECHEC", "tenseur nul")
        iota = base_colonnes(K, M)
        iotas.append(iota)
        lams.append(inverse_gauche(K, iota))
    Tt = T
    for t in range(d):
        Tt = appliquer(K, Tt, t, lams[t])
    r = [len(l) for l in lams]
    if max(r) > 2:
        return ("ECHEC", "aplatissement par mode de rang > 2 : hors hypothèses")

    def relever(spec):
        """(S1) : composer avec les λ_t."""
        p, q, j = spec["modes"]
        A = [mat_mul(K, spec["A"][k], lams[m]) for k, m in enumerate((p, q, j))]
        formes = {k: mat_mul(K, [l], lams[k])[0] for k, l in spec["formes"].items()}
        return {"modes": (p, q, j), "A": A, "formes": formes}

    if 1 in r:
        i = r.index(1)
        stats["mode de dimension 1"] = stats.get("mode de dimension 1", 0) + 1
        if d - 1 == 2:
            return ("rang<=2", "ordre 2 atteint (matrice de rang ≤ 2)")
        shape_h = [n for t, n in enumerate(Tt[0]) if t != i]
        val_h = {J[:i] + J[i + 1:]: v for J, v in Tt[1].items()}
        res = contraction(K, (shape_h, val_h), rng, stats)
        if res[0] != "W":
            return res
        sp = res[1]
        renum = [t for t in range(d) if t != i]
        p, q, j = (renum[m] for m in sp["modes"])
        formes = {renum[k]: l for k, l in sp["formes"].items()}
        formes[i] = [1]
        return ("W", relever({"modes": (p, q, j), "A": sp["A"], "formes": formes}))
    # concis, format 2^d
    if d == 3:
        res = faisceau(K, Tt)
        if res[0] != "W":
            return res
        G1, G2, G3 = res[1]
        return ("W", relever({"modes": (0, 1, 2), "A": [G1, G2, G3], "formes": {}}))
    # Étape 1 : regroupement des modes 3..d
    Y = list(itertools.product(range(2), repeat=d - 2))
    MY = aplatir(K, Tt, list(range(2, d)))  # lignes : Y, colonnes : (J1, J2)
    u = mat_rang(K, MY)
    if u == 1:
        return ("ECHEC", "paquet regroupé de dimension 1 (exclu par l'étape 1)")
    iota = base_colonnes(K, MY)  # |Y| × 2
    lamY = inverse_gauche(K, iota)  # 2 × |Y|
    T2 = {}
    for J, v in Tt[1].items():
        y = Y.index(J[2:])
        for c in range(2):
            x = v * lamY[c][y]
            if not K.nul(x):
                T2[(J[0], J[1], c)] = T2.get((J[0], J[1], c), 0) + x
    T2 = ([2, 2, 2], {J: red(K, v) for J, v in T2.items() if not K.nul(v)})
    for t in range(3):
        if mat_rang(K, aplatir(K, T2, [t])) != 2:
            return ("ECHEC", "T'' non concis")
    res = faisceau(K, T2)
    if res[0] == "ECHEC":
        return res
    if res[0] == "rang<=2":
        stats["étape 2 (T'' de rang ≤ 2)"] = stats.get("étape 2 (T'' de rang ≤ 2)", 0) + 1
        return ("rang<=2", "étape 2 : T'' de rang ≤ 2")
    G1, G2, G3 = res[1]
    H1, H2, H3 = (mat_inv(K, G) for G in (G1, G2, G3))
    a = [[H1[0][k], H1[1][k]] for k in range(2)]
    b = [[H2[0][k], H2[1][k]] for k in range(2)]
    cc = [[H3[0][k], H3[1][k]] for k in range(2)]
    C = [[red(K, iota[y][0] * cc[k][0] + iota[y][1] * cc[k][1]) for y in range(len(Y))] for k in range(2)]
    # Étape 3 : C0 de rang un
    C0 = {Y[y]: C[0][y] for y in range(len(Y)) if not K.nul(C[0][y])}
    Jst = next(iter(C0))
    vs = []
    for s in range(d - 2):
        vs.append([C0.get(Jst[:s] + (x,) + Jst[s + 1:], 0) for x in range(2)])
    f = K.inv(C0[Jst]) ** (d - 3) if K.p == 0 else pow(C0[Jst], -(d - 3), K.p) if K.p > 2 else 1
    vs[0] = [red(K, x * f) for x in vs[0]]
    if produit_tensoriel(K, vs) != {J: red(K, v) for J, v in C0.items()}:
        return ("ECHEC", "C0 n'est pas de rang un")
    ws = [[0, 1] if not K.nul(v[0]) else [1, 0] for v in vs]
    Bs = [[[v[0], w[0]], [v[1], w[1]]] for v, w in zip(vs, ws)]
    Bi = [mat_inv(K, B) for B in Bs]
    gamma = {Y[y]: C[1][y] for y in range(len(Y))}
    for s in range(d - 2):
        g2 = {}
        for J, x in gamma.items():
            for e in range(2):
                yv = x * Bi[s][e][J[s]]
                if not K.nul(yv):
                    J2 = J[:s] + (e,) + J[s + 1:]
                    g2[J2] = g2.get(J2, 0) + yv
        gamma = {J: red(K, x) for J, x in g2.items() if not K.nul(x)}
    nonvides = [J for J in gamma if any(J)]
    if not nonvides:
        return ("ECHEC", "C1 ∈ K·C0")
    taille = max(sum(J) for J in nonvides)
    stats["max |R| avec γ_R ≠ 0 : %d" % taille] = stats.get("max |R| avec γ_R ≠ 0 : %d" % taille, 0) + 1
    Rstar = rng.choice(nonvides)
    jloc = rng.choice([s for s in range(d - 2) if Rstar[s]])
    fam = [frozenset(s for s in range(d - 2) if J[s] and s != jloc) for J in gamma if J[jloc]]
    minimaux = [R for R in fam if not any(R2 < R for R2 in fam)]
    R0 = rng.choice(minimaux)
    formes = {}
    for s in range(d - 2):
        if s == jloc:
            continue
        vstar, wstar = Bi[s][0], Bi[s][1]
        formes[s + 2] = [red(K, vstar[x] + (wstar[x] if s in R0 else 0)) for x in range(2)]
    j = jloc + 2

    def Lam(vec):
        out = [0, 0]
        for y, J in enumerate(Y):
            x = vec[y]
            if K.nul(x):
                continue
            for s in range(d - 2):
                if s != jloc:
                    x = x * formes[s + 2][J[s]]
            out[J[jloc]] += x
        return [red(K, o) for o in out]

    c0p, c1p = Lam(C[0]), Lam(C[1])
    if [red(K, x) for x in c0p] != [red(K, x) for x in vs[jloc]]:
        return ("ECHEC", "Λ(C0) ≠ v_j")
    coord_w = red(K, Bi[jloc][1][0] * c1p[0] + Bi[jloc][1][1] * c1p[1])
    attendu = gamma.get(tuple(1 if (s in R0 or s == jloc) else 0 for s in range(d - 2)), 0)
    if not K.nul(coord_w - attendu):
        return ("ECHEC", "coordonnée sur w_j ≠ γ_{R0∪{j}}")
    A3 = mat_inv(K, [[c0p[0], c1p[0]], [c0p[1], c1p[1]]])
    if A3 is None:
        return ("ECHEC", "Λ(C0), Λ(C1) liés")
    A1 = mat_inv(K, [[a[0][0], a[1][0]], [a[0][1], a[1][1]]])
    A2 = mat_inv(K, [[b[0][0], b[1][0]], [b[0][1], b[1][1]]])
    stats["R0 de taille %d" % len(R0)] = stats.get("R0 de taille %d" % len(R0), 0) + 1
    return ("W", relever({"modes": (0, 1, j), "A": [A1, A2, A3], "formes": formes}))


def decider(K, T, rng, stats):
    """Filtre (tous les aplatissements ≤ 2), construction, puis contrôle Φ(T) = W sur le T d'origine."""
    if any(mat_rang(K, aplatir(K, T, P)) > 2 for P in tous_aplatissements(T)):
        return ("hors", None)
    res = contraction(K, T, rng, stats)
    if res[0] == "W":
        if not egal_t(K, appl_spec(K, T, res[1]), WT):
            return ("ECHEC", "Φ(T) ≠ W sur le tenseur d'origine")
        nmodes = len(T[0])
        if sorted(list(res[1]["modes"]) + list(res[1]["formes"])) != list(range(nmodes)):
            return ("ECHEC", "la spécification ne couvre pas tous les modes")
    return res


def gl_aleatoire(K, n, rng):
    while True:
        A = [[red(K, rng.randrange(K.p if K.p else 7) - (0 if K.p else 3)) for _ in range(n)] for _ in range(n)]
        if mat_inv(K, A) is not None:
            return A


def mat_aleatoire(K, m, n, rng):
    return [[red(K, rng.randrange(K.p if K.p else 7) - (0 if K.p else 3)) for _ in range(n)] for _ in range(m)]


def injection_aleatoire(K, m, n, rng):
    while True:
        A = mat_aleatoire(K, m, n, rng)
        if mat_rang(K, A) == n:
            return A


def W_d(K, d):
    val = {}
    for t in range(d):
        J = tuple(1 if s == t else 0 for s in range(d))
        val[J] = red(K, 1)
    return ([2] * d, val)


def rang_un(K, vecteurs):
    return ([len(v) for v in vecteurs], produit_tensoriel(K, vecteurs))


def somme_t(K, T1, T2):
    val = dict(T1[1])
    for J, v in T2[1].items():
        val[J] = val.get(J, 0) + v
    return (T1[0], {J: red(K, v) for J, v in val.items() if not K.nul(v)})


def cmd_contraction(graine=20261212):
    rng = random.Random(graine)
    print("== Construction du lemme 7.1 sur des tenseurs 2⁴ tirés au hasard (graine %d)" % graine)
    corps = [Corps(0), Corps(2), Corps(3), Corps(5), Corps(7), Corps(1000003)]
    familles = ["orbite W4", "orbite W⊗e1", "tangent aléatoire", "rang 2 aléatoire", "plongé 3×2×3×2", "orbite W5"]
    total = {}
    for K in corps:
        stats = {}
        for fam in familles:
            n = 40 if fam != "orbite W5" else 8
            for _ in range(n):
                if fam == "orbite W4":
                    T = W_d(K, 4)
                    for t in range(4):
                        T = appliquer(K, T, t, gl_aleatoire(K, 2, rng))
                    attendu = "W"
                elif fam == "orbite W⊗e1":
                    W3 = W_d(K, 3)
                    m = rng.randrange(4)
                    val = {}
                    for J, v in W3[1].items():
                        val[J[:m] + (0,) + J[m:]] = v
                    T = ([2, 2, 2, 2], val)
                    for t in range(4):
                        T = appliquer(K, T, t, gl_aleatoire(K, 2, rng))
                    attendu = "W"
                elif fam == "tangent aléatoire":
                    av = [mat_aleatoire(K, 1, 2, rng)[0] for _ in range(4)]
                    bv = [mat_aleatoire(K, 1, 2, rng)[0] for _ in range(4)]
                    T = ([2] * 4, {})
                    for t in range(4):
                        T = somme_t(K, T, rang_un(K, [bv[s] if s == t else av[s] for s in range(4)]))
                    attendu = None
                elif fam == "rang 2 aléatoire":
                    T = somme_t(K, rang_un(K, [mat_aleatoire(K, 1, 2, rng)[0] for _ in range(4)]),
                                rang_un(K, [mat_aleatoire(K, 1, 2, rng)[0] for _ in range(4)]))
                    attendu = "rang<=2"
                elif fam == "plongé 3×2×3×2":
                    T = W_d(K, 4)
                    for t, n2 in enumerate((3, 2, 3, 2)):
                        T = appliquer(K, T, t, injection_aleatoire(K, n2, 2, rng))
                    attendu = "W"
                else:
                    T = W_d(K, 5)
                    for t in range(5):
                        T = appliquer(K, T, t, gl_aleatoire(K, 2, rng))
                    attendu = "W"
                if not T[1]:
                    continue
                res = decider(K, T, rng, stats)
                cle = (fam, res[0])
                total[(repr(K),) + cle] = total.get((repr(K),) + cle, 0) + 1
                if res[0] == "ECHEC" or (attendu and res[0] not in (attendu, "hors")) or (attendu == "W" and res[0] != "W"):
                    verdict(False, "%s %s : issue %s (attendu %s) : %s" % (K, fam, res[0], attendu, res[1]))
        print("  %s : %s ; %s" % (K, ", ".join("%s → %s : %d" % (k[1], k[2], v) for k, v in sorted(total.items()) if k[0] == repr(K)),
                                 ", ".join("%s : %d" % kv for kv in sorted(stats.items()))))
    nW = sum(v for k, v in total.items() if k[2] == "W")
    nE = sum(v for k, v in total.items() if k[2] == "ECHEC")
    verdict(nE == 0, "%d contractions Φ(T) = W vérifiées exactement sur le tenseur d'origine, %d échec" % (nW, nE))


# ---------------------------------------------------------------------------
# 5. Parcours exhaustif 2⁴ sur 𝔽₂, avec décompositions explicites sur 𝔽₄
# ---------------------------------------------------------------------------

F4MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]  # 0, 1, ω, ω² ; addition = XOR


def code_f4(vecs):
    """u1⊗u2⊗u3⊗u4 sur 𝔽₄, codé sur 32 bits (2 bits par coefficient, ordre lexicographique)."""
    code = 0
    for k, J in enumerate(itertools.product(range(2), repeat=4)):
        x = 1
        for v, a in zip(vecs, J):
            x = F4MUL[x][v[a]]
        code |= x << (2 * k)
    return code


def cmd_exhaustif2():
    print("== Parcours des 2¹⁶ tenseurs 2⁴ de 𝔽₂")
    K = Corps(2)
    pts = [(1, 0), (0, 1), (1, 1), (1, 2), (1, 3)]
    rangs1 = {0}
    for vecs in itertools.product(pts, repeat=4):
        for c in (1, 2, 3):
            v0 = tuple(F4MUL[c][x] for x in vecs[0])
            rangs1.add(code_f4((v0,) + vecs[1:]))
    rangs1 = list(rangs1)
    rang2 = set()
    haut = 0xAAAAAAAA
    for x in rangs1:
        for y in rangs1:
            s = x ^ y
            if not (s & haut):
                rang2.add(s)
    print("  %d tenseurs de rang ≤ 1 sur 𝔽₄ ; %d tenseurs de 𝔽₂ somme de deux d'entre eux" % (len(rangs1), len(rang2)))
    Js = list(itertools.product(range(2), repeat=4))
    rng = random.Random(1)
    stats = {}
    nb = {"hors": 0, "W": 0, "rang<=2": 0, "ECHEC": 0}
    sans_decomp = 0
    for code in range(1 << 16):
        T = ([2, 2, 2, 2], {J: 1 for k, J in enumerate(Js) if (code >> k) & 1})
        if not T[1]:
            res = ("rang<=2", "nul")
        else:
            res = decider(K, T, rng, stats)
        nb[res[0]] += 1
        if res[0] == "rang<=2":
            c32 = 0
            for k in range(16):
                if (code >> k) & 1:
                    c32 |= 1 << (2 * k)
            if c32 not in rang2:
                sans_decomp += 1
        if res[0] == "ECHEC":
            verdict(False, "tenseur %04x : %s" % (code, res[1]))
    tous = nb["W"] + nb["rang<=2"]
    print("  tous les aplatissements ≤ 2 : %d ; contraction Φ(T) = W : %d ; « rang ≤ 2 » : %d (dont le tenseur nul) ; échecs : %d"
          % (tous, nb["W"], nb["rang<=2"], nb["ECHEC"]))
    verdict(nb["ECHEC"] == 0 and sans_decomp == 0,
            "dichotomie sur 𝔽₂ : chaque issue « rang ≤ 2 » a une décomposition en deux termes sur 𝔽₄ (%d sans décomposition) ; chaque issue W est vérifiée" % sans_decomp)
    verdict((tous, nb["W"], nb["rang<=2"]) in ((3328, 810, 2518), (3329, 810, 2519)),
            "effectifs : %d / %d / %d, à comparer à 3 328 / 810 / 2 518 (v2 §7, expérience)" % (tous, nb["W"], nb["rang<=2"]))
    print("  ", ", ".join("%s : %d" % kv for kv in sorted(stats.items())))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "tout"
    if cmd in ("blocs", "tout"):
        cmd_blocs()
    if cmd in ("dual", "tout"):
        cmd_dual()
    if cmd in ("contraction", "tout"):
        cmd_contraction(int(sys.argv[2]) if len(sys.argv) > 2 and cmd == "contraction" else 20261212)
    if cmd in ("exhaustif2", "tout"):
        cmd_exhaustif2()
    print("VERDICT :", "OK" if not ECHECS else "ECHEC (%d)" % len(ECHECS))
    return 0 if not ECHECS else 1


if __name__ == "__main__":
    sys.exit(main())
