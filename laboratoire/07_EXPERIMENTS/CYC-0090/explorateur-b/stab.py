"""CYC-0090, explorateur B : bibliotheque commune (Python, bibliotheque standard).

Termes elementaires g = 1_A * i^l * (-1)^q sur F_2^n, a un scalaire pres.
Codage d'une fonction a valeurs dans {0, 1, i, -1, -i} : tuple de longueur 2^n,
entree -1 pour zero, k dans {0,1,2,3} pour i^k.  Forme canonique : la premiere
entree non nulle vaut 0 (c'est-a-dire 1).

Coordonnees : un point de F_2^n est un entier z, le bit j de z est la
coordonnee j.
"""
from fractions import Fraction
import itertools

# ---------------------------------------------------------------- arithmetique
P = 1000000009                       # premier, P = 1 mod 4
I_MOD = None
for _g in range(2, 100):
    _c = pow(_g, (P - 1) // 4, P)
    if _c * _c % P == P - 1:
        I_MOD = _c
        break
assert I_MOD is not None
IPOW = [1, I_MOD, P - 1, P - I_MOD]   # i^k mod P


def popc(x):
    return bin(x).count("1")


# ------------------------------------------------------- sous-espaces affines
def linear_subspaces(n):
    """Tous les sous-espaces lineaires de F_2^n, chacun donne par une base
    (liste d'entiers) en forme echelonnee reduite ; unicite garantie."""
    out = []
    for d in range(n + 1):
        for pivots in itertools.combinations(range(n), d):
            # base echelonnee reduite : vecteur k a son pivot en pivots[k]
            # (bit le plus haut), les autres pivots a 0, bits libres plus bas.
            free = []
            for k, pk in enumerate(pivots):
                fr = [b for b in range(pk) if b not in pivots]
                free.append(fr)
            for choice in itertools.product(*[range(1 << len(fr)) for fr in free]):
                basis = []
                for k, pk in enumerate(pivots):
                    v = 1 << pk
                    for t, b in enumerate(free[k]):
                        if (choice[k] >> t) & 1:
                            v |= 1 << b
                    basis.append(v)
                out.append(basis)
    return out


def span(basis):
    pts = [0]
    for b in basis:
        pts = pts + [p ^ b for p in pts]
    return pts


def affine_subspaces(n):
    """Liste de (x0, base) : un representant par sous-espace affine."""
    out = []
    for basis in linear_subspaces(n):
        L = set(span(basis))
        seen = set()
        for x0 in range(1 << n):
            if x0 in seen:
                continue
            coset = {x0 ^ p for p in L}
            seen |= coset
            out.append((min(coset), basis))
    return out


# --------------------------------------------------------- forme canonique
def canon(vec):
    """vec : liste d'entrees dans {-1,0,1,2,3} ; renvoie le tuple canonique."""
    for v in vec:
        if v >= 0:
            s = v
            break
    else:
        return None
    return tuple(-1 if v < 0 else (v - s) % 4 for v in vec)


# --------------------------------------------- enumeration parametree (rapide)
def stabilizer_states(n, real=False):
    """Enumere les termes elementaires sur F_2^n a un scalaire pres, par la
    parametrisation x = x0 + sum t_k b_k, phase i^{sum c_k t_k} (-1)^{q(t)}.
    real=True : c = 0 (termes reels)."""
    N = 1 << n
    seen = set()
    out = []
    for x0, basis in affine_subspaces(n):
        d = len(basis)
        pts = []
        for t in range(1 << d):
            x = x0
            for k in range(d):
                if (t >> k) & 1:
                    x ^= basis[k]
            pts.append(x)
        pairs = [(k, l) for k in range(d) for l in range(k + 1, d)]
        nq = d + len(pairs)
        for c in ([0] if real else range(1 << d)):
            for qbits in range(1 << nq):
                vec = [-1] * N
                for t in range(1 << d):
                    e = 0
                    for k in range(d):
                        if (t >> k) & 1:
                            if (c >> k) & 1:
                                e += 1
                            if (qbits >> k) & 1:
                                e += 2
                    for j, (k, l) in enumerate(pairs):
                        if (t >> k) & 1 and (t >> l) & 1 and (qbits >> (d + j)) & 1:
                            e += 2
                    vec[pts[t]] = e % 4
                cv = canon(vec)
                if cv not in seen:
                    seen.add(cv)
                    out.append(cv)
    return out


# ---------------------------------------------- enumeration par la definition
def stabilizer_states_by_definition(n, real=False):
    """Enumeration litterale de l'enonce : A sous-espace affine, l forme
    lineaire sur F_2^n (valeur 0/1 lue comme entier), q polynome de degre <= 2
    (sans constante, absorbee dans le scalaire)."""
    N = 1 << n
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    phases = set()
    for lv in ([0] if real else range(N)):
        for qb in range(1 << (n + len(pairs))):
            ph = []
            for x in range(N):
                lval = popc(lv & x) & 1
                qval = popc(qb & x & (N - 1)) & 1
                for j, (a, b) in enumerate(pairs):
                    if (qb >> (n + j)) & 1 and (x >> a) & 1 and (x >> b) & 1:
                        qval ^= 1
                ph.append((lval + 2 * qval) % 4)
            phases.add(tuple(ph))
    seen = set()
    for x0, basis in affine_subspaces(n):
        A = set(x0 ^ p for p in span(basis))
        for ph in phases:
            vec = [ph[x] if x in A else -1 for x in range(N)]
            seen.add(canon(vec))
    return seen


def expected_count(n, real=False):
    """Formule 2^n prod_{k=1}^n (2^k + 1) ; version reelle :
    2^n prod_{k=0}^{n-1} (2^k + 1)."""
    r = 1 << n
    for k in (range(n) if real else range(1, n + 1)):
        r *= (1 << k) + 1
    return r


# ------------------------------------------------------------- symetries
def gl_matrices(k):
    """GL(k,2) : liste de matrices donnees par les images des vecteurs de base."""
    out = []
    for cols in itertools.product(range(1, 1 << k), repeat=k):
        # inversible si les colonnes engendrent tout
        if len(set(span(list(cols)))) == (1 << k):
            out.append(cols)
    return out


def apply_lin(cols, x):
    y = 0
    j = 0
    while x:
        if x & 1:
            y ^= cols[j]
        x >>= 1
        j += 1
    return y


def block_perm(blocks, mats):
    """blocks : tailles des blocs (bits bas d'abord) ; mats : une matrice par
    bloc.  Renvoie la permutation des 2^n indices."""
    n = sum(blocks)
    perm = []
    for z in range(1 << n):
        out = 0
        sh = 0
        for kb, M in zip(blocks, mats):
            part = (z >> sh) & ((1 << kb) - 1)
            out |= apply_lin(M, part) << sh
            sh += kb
        perm.append(out)
    return perm


def act(perm, vec, conj=False):
    """(sigma g)(perm[z]) = g(z), puis conjugaison eventuelle, puis canon."""
    out = [-1] * len(vec)
    for z, v in enumerate(vec):
        if v >= 0:
            out[perm[z]] = ((-v) % 4) if conj else v
    return canon(out)


def orbit_reps(states, perms, conj=True):
    """Representants d'orbites sous le groupe engendre par perms (et la
    conjugaison complexe si conj).  On parcourt l'orbite entiere par
    fermeture (BFS), donc le resultat ne depend pas d'une hypothese sur le
    groupe : chaque etat est dans l'orbite d'exactement un representant."""
    index = {s: j for j, s in enumerate(states)}
    owner = [-1] * len(states)
    reps = []
    sizes = []
    for j, s in enumerate(states):
        if owner[j] >= 0:
            continue
        owner[j] = len(reps)
        stack = [s]
        size = 1
        while stack:
            u = stack.pop()
            imgs = [act(p, u) for p in perms]
            if conj:
                imgs.append(canon([(-v) % 4 if v >= 0 else -1 for v in u]))
            for w in imgs:
                jw = index[w]          # KeyError = l'ensemble n'est pas stable
                if owner[jw] < 0:
                    owner[jw] = len(reps)
                    stack.append(w)
                    size += 1
        reps.append(j)
        sizes.append(size)
    return reps, sizes


# --------------------------------------------------------------- mod P
def to_mod(vec):
    return [0 if v < 0 else IPOW[v] for v in vec]


def gauss_to_mod(z):
    """z = (re, im) entiers (ou Fraction a denominateur premier a P)."""
    re, im = z
    re = Fraction(re)
    im = Fraction(im)
    a = re.numerator * pow(re.denominator, P - 2, P) % P
    b = im.numerator * pow(im.denominator, P - 2, P) % P
    return (a + b * I_MOD) % P


# ------------------------------------------------- arithmetique exacte Q(i)
class GQ:
    """Nombre de Q(i) : a + b i avec a, b Fraction."""
    __slots__ = ("a", "b")

    def __init__(self, a, b=0):
        self.a = Fraction(a)
        self.b = Fraction(b)

    def __add__(s, o):
        return GQ(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        return GQ(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        return GQ(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)

    def inv(s):
        nn = s.a * s.a + s.b * s.b
        return GQ(s.a / nn, -s.b / nn)

    def iszero(s):
        return s.a == 0 and s.b == 0

    def __repr__(s):
        if s.b == 0:
            return str(s.a)
        if s.a == 0:
            return f"{s.b}i"
        return f"({s.a}{'+' if s.b > 0 else '-'}{abs(s.b)}i)"


IEX = [GQ(1), GQ(0, 1), GQ(-1), GQ(0, -1)]


def to_gq(vec):
    return [GQ(0) if v < 0 else IEX[v] for v in vec]


def solve_exact(columns, target):
    """Cherche c avec sum c_j columns[j] = target sur Q(i).  columns : listes
    de GQ.  Renvoie la liste c (une solution) ou None."""
    m = len(columns)
    N = len(target)
    rows = [[columns[j][r] for j in range(m)] + [target[r]] for r in range(N)]
    piv_cols = []
    r = 0
    for c in range(m):
        pr = None
        for k in range(r, N):
            if not rows[k][c].iszero():
                pr = k
                break
        if pr is None:
            continue
        rows[r], rows[pr] = rows[pr], rows[r]
        inv = rows[r][c].inv()
        rows[r] = [x * inv for x in rows[r]]
        for k in range(N):
            if k != r and not rows[k][c].iszero():
                fac = rows[k][c]
                rows[k] = [x - fac * y for x, y in zip(rows[k], rows[r])]
        piv_cols.append(c)
        r += 1
    for k in range(r, N):
        if not rows[k][m].iszero():
            return None
    sol = [GQ(0)] * m
    for k, c in enumerate(piv_cols):
        sol[c] = rows[k][m]
    return sol


def check_identity(terms, coefs, target):
    """Verification exacte, valeur par valeur : sum coefs_j terms_j == target."""
    N = len(target)
    for z in range(N):
        s = GQ(0)
        for g, c in zip(terms, coefs):
            if g[z] >= 0:
                s = s + c * IEX[g[z]]
        if not (s - target[z]).iszero():
            return False
    return True


# ------------------------------------------------- test de rang <= 3 (mod P)
def rank3_search(target_gq, states, reps, verbose=False, stop_at_first=True):
    """Pour chaque representant g1, classe projective de chaque etat modulo
    vect(f, g1) dans F_P^N.  Une ecriture f = c1 g1 + c2 g2 + c3 g3 sur C
    (donc sur Q(i)) entraine rang_P [f, g1, g2, g3] <= 3, donc : soit g2 ou g3
    a une image nulle, soit leurs images sont proportionnelles.  Toute
    collision est ensuite verifiee en arithmetique exacte.
    Renvoie (liste des ecritures exactes trouvees, statistiques)."""
    N = len(target_gq)
    F = [gauss_to_mod((z.a, z.b)) for z in target_gq]
    mods = [to_mod(s) for s in states]
    found = []
    stats = {"reps": 0, "candidats": 0, "degeneres": 0}
    for j1 in reps:
        stats["reps"] += 1
        G = mods[j1]
        p1 = p2 = None
        det = 0
        for a in range(N):
            for b in range(a + 1, N):
                dd = (F[a] * G[b] - F[b] * G[a]) % P
                if dd:
                    p1, p2, det = a, b, dd
                    break
            if p1 is not None:
                break
        if p1 is None:
            stats["degeneres"] += 1      # f proportionnel a g1 mod P
            found.append(("degenere", j1))
            continue
        dinv = pow(det, P - 2, P)
        Fp1, Fp2, Gp1, Gp2 = F[p1], F[p2], G[p1], G[p2]
        buckets = {}
        zeros = []
        for j, v in enumerate(mods):
            v1, v2 = v[p1], v[p2]
            al = (v1 * Gp2 - v2 * Gp1) * dinv % P
            be = (Fp1 * v2 - Fp2 * v1) * dinv % P
            key = None
            sc = 0
            for z in range(N):
                w = (v[z] - al * F[z] - be * G[z]) % P
                if key is None:
                    if w:
                        sc = pow(w, P - 2, P)
                        key = [1]
                else:
                    key.append(w * sc % P)
            if key is None:
                zeros.append(j)
            else:
                k = tuple(key)
                if k in buckets:
                    buckets[k].append(j)
                else:
                    buckets[k] = [j]
        g1 = states[j1]
        cands = [(j,) for j in zeros if j != j1]
        for lst in buckets.values():
            if len(lst) > 1:
                cands.extend(itertools.combinations(lst, 2))
        for cand in cands:
            stats["candidats"] += 1
            terms = [g1] + [states[j] for j in cand]
            sol = solve_exact([to_gq(t) for t in terms], target_gq)
            if sol is not None:
                found.append((terms, sol))
                if stop_at_first:
                    return found, stats
        if verbose and stats["reps"] % 50 == 0:
            print("  ...", stats, flush=True)
    return found, stats


# ------------------------------------------------------------- cibles
def clause(k):
    """C_k = 1 - delta_0 sur F_2^k, en GQ."""
    return [GQ(0) if x == 0 else GQ(1) for x in range(1 << k)]


def tensor(*fs):
    """Produit tensoriel ; le premier facteur occupe les bits bas."""
    out = [GQ(1)]
    sizes = [1]
    for f in fs:
        new = []
        for v in f:
            for u in out:
                new.append(u * v)
        # ordre : index = idx_prec + (idx_f << bits_prec)
        out = new
    return out


def a_minus_delta(a, k=2):
    """(a - delta_0) sur F_2^k, a = GQ."""
    return [a - GQ(1) if x == 0 else a for x in range(1 << k)]


# ------------------------------------------------- test de rang <= 2 (mod P)
def rank2_search(target_gq, states):
    """f = c1 g1 + c2 g2 => les images de g1, g2 dans F_P^N / vect(f) sont
    proportionnelles (ou nulles).  Une passe sur tous les etats, sans
    symetrie ; chaque collision est verifiee exactement."""
    N = len(target_gq)
    F = [gauss_to_mod((z.a, z.b)) for z in target_gq]
    p1 = next(z for z in range(N) if F[z])
    finv = pow(F[p1], P - 2, P)
    buckets = {}
    zeros = []
    for j, s in enumerate(states):
        v = to_mod(s)
        al = v[p1] * finv % P
        key = None
        sc = 0
        for z in range(N):
            w = (v[z] - al * F[z]) % P
            if key is None:
                if w:
                    sc = pow(w, P - 2, P)
                    key = [1]
            else:
                key.append(w * sc % P)
        if key is None:
            zeros.append(j)
        else:
            buckets.setdefault(tuple(key), []).append(j)
    cands = [(j,) for j in zeros]
    for lst in buckets.values():
        if len(lst) > 1:
            cands.extend(itertools.combinations(lst, 2))
    found = []
    for cand in cands:
        terms = [states[j] for j in cand]
        sol = solve_exact([to_gq(t) for t in terms], target_gq)
        if sol is not None:
            found.append((terms, sol))
    return found, len(cands)
