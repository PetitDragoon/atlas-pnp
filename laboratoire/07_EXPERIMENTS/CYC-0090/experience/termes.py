# -*- coding: utf-8 -*-
"""CYC-0090, expérience indépendante : briques communes.

Écrit de zéro à partir de spec.md seulement.

Conventions
-----------
* Un point de F_2^n est l'entier x = x_1 + 2 x_2 + ... + 2^(n-1) x_n (bit j-1 = x_j).
* Un terme élémentaire est stocké, à un scalaire près, comme un tuple E de longueur 2^n :
  E[x] = -1 si x hors de A, sinon l'exposant e(x) in {0,1,2,3} de la valeur i^e(x).
  Normalisation : l'exposant au plus petit point de A vaut 0 (deux termes sont égaux à un
  scalaire près si et seulement si leurs tuples normalisés sont égaux, car les valeurs sur A
  sont des racines quatrièmes de l'unité).
* Arithmétique exacte : entiers de Gauss = couples d'entiers Python (a, b) pour a + b i ;
  rationnels de Gauss = couples de fractions.Fraction. Aucun flottant.
"""
from fractions import Fraction
from itertools import combinations
import os

ICI = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- énumération (E1)

def sous_espaces_affines(n):
    """Tous les sous-espaces affines de F_2^n, trouvés en testant les 2^(2^n) parties :
    une partie non vide est un sous-espace affine ssi elle est stable par x+y+z."""
    N = 1 << n
    res = []
    for masque in range(1, 1 << N):
        pts = [x for x in range(N) if masque >> x & 1]
        ok = True
        s = set(pts)
        for a in pts:
            for b in pts:
                for c in pts:
                    if (a ^ b ^ c) not in s:
                        ok = False
                        break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            res.append(tuple(pts))
    return res


def polynomes_degre_2(n):
    """Toutes les fonctions q données par un polynôme de degré <= 2 sur F_2 :
    coefficients sur 1, x_j, x_j x_k (j<k). Renvoie la liste des tables de valeurs."""
    N = 1 << n
    monomes = [()] + [(j,) for j in range(n)] + list(combinations(range(n), 2))
    tables = []
    for coeffs in range(1 << len(monomes)):
        t = []
        for x in range(N):
            v = 0
            for k, m in enumerate(monomes):
                if coeffs >> k & 1:
                    prod = 1
                    for j in m:
                        prod &= (x >> j) & 1
                    v ^= prod
            t.append(v)
        tables.append(t)
    return tables, len(monomes)


def formes_lineaires(n):
    N = 1 << n
    return [[bin(c & x).count("1") & 1 for x in range(N)] for c in range(N)]


def enumerer_termes(n):
    """Énumération littérale : tous A, tous l, tous q. Renvoie (termes, termes_reels, stats)."""
    N = 1 << n
    A_liste = sous_espaces_affines(n)
    Q, nmon = polynomes_degre_2(n)
    L = formes_lineaires(n)
    tous = set()
    reels = set()
    nb_triplets = 0
    for li, l in enumerate(L):
        for q in Q:
            e = [(l[x] + 2 * q[x]) & 3 for x in range(N)]
            for A in A_liste:
                nb_triplets += 1
                base = e[A[0]]
                v = [-1] * N
                for x in A:
                    v[x] = (e[x] - base) & 3
                t = tuple(v)
                tous.add(t)
                if li == 0:
                    reels.add(t)
    stats = dict(n=n, nb_A=len(A_liste), nb_l=len(L), nb_q=len(Q), nb_monomes=nmon,
                 triplets=nb_triplets)
    return sorted(tous), sorted(reels), stats


def fichier_termes(n):
    return os.path.join(ICI, "sorties", "termes-n%d.txt" % n)


def ecrire_termes(n, termes):
    os.makedirs(os.path.join(ICI, "sorties"), exist_ok=True)
    with open(fichier_termes(n), "w") as fh:
        for t in termes:
            fh.write("".join("." if e < 0 else str(e) for e in t) + "\n")


def lire_termes(n):
    out = []
    with open(fichier_termes(n)) as fh:
        for ligne in fh:
            ligne = ligne.strip()
            if ligne:
                out.append(tuple(-1 if c == "." else int(c) for c in ligne))
    return out

# ---------------------------------------------------------------- entiers de Gauss

UNITE = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1), -1: (0, 0)}


def rot(z, e):
    """z * i^e (e = -1 : produit par 0)."""
    a, b = z
    if e == 0:
        return (a, b)
    if e == 1:
        return (-b, a)
    if e == 2:
        return (-a, -b)
    if e == 3:
        return (b, -a)
    return (0, 0)


def gmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def gadd(z, w):
    return (z[0] + w[0], z[1] + w[1])


def gsub(z, w):
    return (z[0] - w[0], z[1] - w[1])


def vecteur(t):
    """Terme (tuple d'exposants) -> vecteur d'entiers de Gauss."""
    return [UNITE[e] for e in t]

# ---------------------------------------------------------------- rationnels de Gauss, test exact

def _q(z):
    return (Fraction(z[0]), Fraction(z[1]))


def _qmul(z, w):
    return (z[0] * w[0] - z[1] * w[1], z[0] * w[1] + z[1] * w[0])


def _qsub(z, w):
    return (z[0] - w[0], z[1] - w[1])


def _qinv(z):
    d = z[0] * z[0] + z[1] * z[1]
    return (z[0] / d, -z[1] / d)


def _qnul(z):
    return z[0] == 0 and z[1] == 0


def representer(f, G):
    """Test exact sur Q(i). f : liste d'entiers de Gauss ; G : liste de vecteurs.
    Renvoie ('dependants', None) si les vecteurs de G sont liés,
            ('hors', None) si G est libre et f n'est pas dans leur span,
            ('ok', coeffs) si G est libre et f = sum coeffs[j] G[j] (coeffs rationnels de Gauss)."""
    r = len(G)
    N = len(f)
    M = [[_q(G[j][x]) for j in range(r)] + [_q(f[x])] for x in range(N)]
    piv = []
    ligne = 0
    for col in range(r + 1):
        p = None
        for i in range(ligne, N):
            if not _qnul(M[i][col]):
                p = i
                break
        if p is None:
            if col < r:
                return ("dependants", None)
            continue
        M[ligne], M[p] = M[p], M[ligne]
        inv = _qinv(M[ligne][col])
        M[ligne] = [_qmul(v, inv) for v in M[ligne]]
        for i in range(N):
            if i != ligne and not _qnul(M[i][col]):
                c = M[i][col]
                M[i] = [_qsub(M[i][k], _qmul(c, M[ligne][k])) for k in range(r + 1)]
        piv.append(col)
        ligne += 1
    if r in piv:
        return ("hors", None)
    coeffs = [M[j][r] for j in range(r)]
    return ("ok", coeffs)


def verifier_somme(f, G, coeffs):
    """Vérifie point par point que f = sum coeffs[j] G[j] (exact)."""
    for x in range(len(f)):
        s = (Fraction(0), Fraction(0))
        for j, g in enumerate(G):
            s = (s[0] + (coeffs[j][0] * g[x][0] - coeffs[j][1] * g[x][1]),
                 s[1] + (coeffs[j][0] * g[x][1] + coeffs[j][1] * g[x][0]))
        if s != _q(f[x]):
            return False
    return True


def texte_q(z):
    a, b = z
    if b == 0:
        return str(a)
    if a == 0:
        return "%s i" % b
    return "(%s %s %s i)" % (a, "+" if b > 0 else "-", abs(b))

# ---------------------------------------------------------------- forme canonique projective exacte

def canon_projectif(w):
    """Forme canonique exacte d'un vecteur d'entiers de Gauss non nul à un scalaire de Q(i)
    près : multiplier par le conjugué de la première coordonnée non nulle (qui devient un
    entier > 0), puis diviser par le pgcd de toutes les parties réelles et imaginaires.
    Deux vecteurs proportionnels sur Q(i) ont la même forme (u = c w => u' = |c|^2 w')."""
    from math import gcd
    k = None
    for x, z in enumerate(w):
        if z[0] or z[1]:
            k = x
            break
    if k is None:
        return None
    cr, ci = w[k][0], -w[k][1]
    v = []
    for a, b in w:
        v.append(a * cr - b * ci)
        v.append(a * ci + b * cr)
    g = gcd(*v)
    return tuple(c // g for c in v)

# ---------------------------------------------------------------- fonctions cibles

def tenseur(blocs):
    """blocs : liste de (nb_bits, table de valeurs entières ou de Gauss). Le premier bloc
    occupe les bits de poids faible."""
    n = sum(b for b, _ in blocs)
    out = []
    for x in range(1 << n):
        val = (1, 0)
        dec = 0
        for b, t in blocs:
            y = (x >> dec) & ((1 << b) - 1)
            z = t[y] if isinstance(t[y], tuple) else (t[y], 0)
            val = gmul(val, z)
            dec += b
        out.append(val)
    return n, out


C2 = [0, 1, 1, 1]               # 1 - delta sur F_2^2
DEUX_MOINS_DELTA = [1, 2, 2, 2]  # 2 - delta sur F_2^2
UN_DEUX = [1, 2]
TROIS_QUATRE = [3, 4]

CIBLES = {
    "C2xC2": [(2, C2), (2, C2)],                                  # E2, E3
    "Psi": [(2, C2), (1, TROIS_QUATRE)],                          # E4
    "E5": [(2, C2), (2, DEUX_MOINS_DELTA)],                       # E5 : (1-d) (x) (2-d)
    "E6": [(1, UN_DEUX), (1, UN_DEUX), (2, C2)],                  # E6
    "E7": [(1, UN_DEUX), (1, UN_DEUX), (1, TROIS_QUATRE)],        # E7
}


def cible(nom):
    return tenseur(CIBLES[nom])
