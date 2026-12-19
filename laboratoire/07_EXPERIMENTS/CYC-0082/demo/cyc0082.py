"""CYC-0082 · programme unique du démonstrateur.

Reproduit O1 (recompte), O2 aux arités 5 à 7 (mesures exactes), O4 (familles à blocs, fonctions
du poids, majorités signées) et contrôle les énoncés démontrés dans
`laboratoire/05_PROOFS/DRAFTS/CYC-0082.md`. Bibliothèque standard, plus `cadical` (et `kissat`
pour un second avis sur les verdicts UNSAT).

Deux chemins de calcul indépendants :
  * le chemin « clauses » (génération des 6^n matrices, clauses, solveur ou énumérateur DPLL) ;
  * le chemin « contrôle » : `controle_table` (rencontre au milieu sur les colonnes, par ensembles
    de bits) ou `controle_blocs` (compositions des blocs), qui ne construit jamais de clause.
Chaque témoin trouvé par le premier chemin est recontrôlé par le second.

Usage :  python3 -B cyc0082.py            (tout, environ 10 à 15 minutes)
         python3 -B cyc0082.py rapide     (sans les requêtes SAT de l'arité 7 ni les blocs t >= 11)
Conventions : table f = liste de 0/1 indexée par x = somme x_i 2^i ; A dans l'ordre
a1..a6 = 00111, 01011, 01100, 01101, 10001, 10010 (position j = ligne j de la matrice).
"""
import itertools, math, os, subprocess, sys, tempfile, time
from fractions import Fraction as F

A = ["00111", "01011", "01100", "01101", "10001", "10010"]
W = [tuple(int(c) for c in w) for w in A]
T0 = time.time()
RAPIDE = len(sys.argv) > 1 and sys.argv[1] == "rapide"


def dire(*a):
    print(*a, flush=True)


def titre(s):
    dire("\n===== %s  [%.0f s]" % (s, time.time() - T0))


def verifier(cond, msg):
    dire(("  OK   " if cond else "  ÉCHEC ") + msg)
    if not cond:
        verifier.echecs += 1
verifier.echecs = 0

# ---------------------------------------------------------------- chemin « contrôle » (sans clauses)

_PREP = {}


def _preparer(n):
    """Structures indépendantes de f : lignes des combinaisons de gauche et ensembles de bits
    S[j][R] des combinaisons de droite dont la ligne j vaut R."""
    if n in _PREP:
        return _PREP[n]
    n1 = n // 2; n2 = n - n1
    droite = list(itertools.product(range(6), repeat=n2))
    S = [dict() for _ in range(5)]
    for j in range(5):
        tmp = {}
        for idx, cols in enumerate(droite):
            r = 0
            for i, c in enumerate(cols):
                r |= W[c][j] << i
            tmp.setdefault(r, []).append(idx)
        for r, lst in tmp.items():
            b = 0
            for idx in lst:
                b |= 1 << idx
            S[j][r] = b
    gauche = []
    for cols in itertools.product(range(6), repeat=n1):
        Ls = []
        for j in range(5):
            r = 0
            for i, c in enumerate(cols):
                r |= W[c][j] << i
            Ls.append(r)
        gauche.append((cols, tuple(Ls)))
    _PREP.clear()
    _PREP[n] = (n1, droite, S, gauche)
    return _PREP[n]


def controle_table(f, n):
    """(True, None) si f (table de 2^n bits) envoie toute matrice 5 x n à colonnes dans A sur un
    mot non nul ; sinon (False, matrice violante). Rencontre au milieu : colonnes 0..n1-1 à gauche,
    n1..n-1 à droite ; ensembles de bits sur les combinaisons de droite. Aucune clause."""
    n1, droite, S, gauche = _preparer(n)
    B = [[0] * (1 << n1) for _ in range(5)]
    for j in range(5):
        for L in range(1 << n1):
            b = 0
            for r, bits in S[j].items():
                if f[L | (r << n1)] == 0:
                    b |= bits
            B[j][L] = b
    B0, B1, B2, B3, B4 = B
    for cols, Ls in gauche:
        b = B0[Ls[0]] & B1[Ls[1]] & B2[Ls[2]] & B3[Ls[3]] & B4[Ls[4]]
        if b:
            idx = (b & -b).bit_length() - 1
            return False, cols + droite[idx]
    return True, None


def comps(m, parts=6):
    if parts == 1:
        yield (m,)
        return
    for i in range(m + 1):
        for r in comps(m - i, parts - 1):
            yield (i,) + r


def lignes(c):
    return tuple(sum(c[t] * W[t][j] for t in range(6)) for j in range(5))


_LIG = {}


def lignes_de(m):
    """Vecteurs de lignes distincts des multiensembles de m colonnes (injectif : [A ; 1] unimodulaire)."""
    if m not in _LIG:
        _LIG[m] = sorted(set(lignes(c) for c in comps(m)))
    return _LIG[m]


def controle_blocs(g, tailles, sans_ligne_nulle=False):
    """f(x) = g(k_1[, k_2]) où k_i = poids sur le bloc i. Contrôle direct par compositions :
    renvoie None si aucune matrice n'envoie les cinq lignes sur 0, sinon les vecteurs de lignes
    d'une matrice violante. Avec sans_ligne_nulle, on exige en plus qu'aucune ligne ne soit nulle."""
    if len(tailles) == 1:
        for r in lignes_de(tailles[0]):
            if all(g(r[j]) == 0 and (r[j] > 0 or not sans_ligne_nulle) for j in range(5)):
                return (r,)
        return None
    a, b = tailles
    L1, L2 = lignes_de(a), lignes_de(b)
    idx2 = {}
    for t, r in enumerate(L2):
        for j in range(5):
            idx2[(j, r[j])] = idx2.get((j, r[j]), 0) | (1 << t)
    vals = [sorted(set(r[j] for r in L2)) for j in range(5)]
    for r1 in L1:
        bset = -1
        for j in range(5):
            bj = 0
            for v in vals[j]:
                if g(r1[j], v) == 0 and (r1[j] + v > 0 or not sans_ligne_nulle):
                    bj |= idx2[(j, v)]
            bset &= bj
            if not bset:
                break
        if bset:
            t = (bset & -bset).bit_length() - 1
            return (r1, L2[t])
    return None


# ---------------------------------------------------------------- fonctions et influences

def plie_idem(f, n):
    full = (1 << n) - 1
    return f[0] == 0 and f[full] == 1 and all(f[x] + f[x ^ full] == 1 for x in range(1 << n))


def unate(f, n):
    for i in range(n):
        up = dn = False
        for x in range(1 << n):
            if not (x >> i) & 1:
                a, b = f[x], f[x | (1 << i)]
                up |= a < b
                dn |= a > b
        if up and dn:
            return False
    return True


def pivots_par_poids(f, n):
    """cnt[i][k] = nombre de x de poids k avec f(x) != f(x xor e_i)."""
    pc = [bin(x).count("1") for x in range(1 << n)]
    cnt = [[0] * (n + 1) for _ in range(n)]
    for i in range(n):
        e = 1 << i
        for x in range(1 << n):
            if f[x] != f[x ^ e]:
                cnt[i][pc[x]] += 1
    return cnt


def infl(cnt, n, loi):
    """loi = Fraction p (μ_p) ou 'S' (Shapley). Influences exactes (Fraction)."""
    out = []
    for c in cnt:
        s = F(0)
        for k, m in enumerate(c):
            if m:
                if loi == "S":
                    s += F(m, (n + 1) * math.comb(n, k))
                else:
                    s += m * loi ** k * (1 - loi) ** (n - k)
        out.append(s)
    return out


def table_de(n, g):
    return [g(x) for x in range(1 << n)]


def maj_table(n):
    return table_de(n, lambda x: int(2 * bin(x).count("1") > n))


def X_table(k):
    """Proposition 3 (famille X_k) : parité complémentée de x1 x2 x3, corrigée quand y est constant."""
    n = 3 + k

    def g(z):
        s = (z & 1) + ((z >> 1) & 1) + ((z >> 2) & 1)
        y = z >> 3
        if y == 0:
            return int(s == 2)
        if y == (1 << k) - 1:
            return int(s != 1)
        return int(s % 2 == 0)
    return table_de(n, g)


def M_signee(a, b):
    """Majorité signée corrigée M(a,b) : Maj_n(x, ¬y) avec x = bloc de a, y = bloc de b,
    corrigée en f(0)=0 et f(1)=1 (sans effet si a > b). Fonction des deux poids (k1, k2)."""
    n = a + b

    def g(k1, k2):
        if k1 == 0 and k2 == 0:
            return 0
        if k1 == a and k2 == b:
            return 1
        return int(k1 + b - k2 >= (n + 1) // 2)
    return g


def table_blocs(g, a, b):
    n = a + b
    ma = (1 << a) - 1
    return table_de(n, lambda z: g(bin(z & ma).count("1"), bin(z >> a).count("1")))


# ---------------------------------------------------------------- chemin « clauses »

def clauses_symetrie(n):
    """Clauses « une ligne au moins vaut 1 », variables v(x) = x+1 pour x < 2^(n-1) (pliage)."""
    half = 1 << (n - 1); full = (1 << n) - 1
    niveau = [(0, 0, 0, 0, 0)]
    for i in range(n):
        nouv = []
        for r in niveau:
            for w in W:
                nouv.append((r[0] | w[0] << i, r[1] | w[1] << i, r[2] | w[2] << i,
                             r[3] | w[3] << i, r[4] | w[4] << i))
        niveau = nouv
    cl = set()
    for r in niveau:
        lits = set()
        for y in r:
            lits.add(y + 1 if y < half else -((y ^ full) + 1))
        if any(-l in lits for l in lits):
            continue
        cl.add(tuple(sorted(lits)))
    cl.add((-1,))  # f(0) = 0
    return sorted(cl), half


def lit_f(y, n):
    half = 1 << (n - 1); full = (1 << n) - 1
    return y + 1 if y < half else -((y ^ full) + 1)


class DPLL:
    """Petit DPLL avec propagation unitaire ; énumère les modèles (ou s'arrête au premier)."""

    def __init__(self, nv, clauses):
        self.nv = nv
        self.cl = [list(c) for c in clauses]
        self.occ = {}
        for k, c in enumerate(self.cl):
            for l in c:
                self.occ.setdefault(-l, []).append(k)  # clauses touchées quand l devient faux
        freq = [0] * (nv + 1)
        for c in self.cl:
            for l in c:
                freq[abs(l)] += 1
        self.ordre = sorted(range(1, nv + 1), key=lambda v: -freq[v])

    def valeur(self, l):
        v = self.a[abs(l)]
        return None if v is None else (v if l > 0 else not v)

    def propager(self, file, trace):
        while file:
            l = file.pop()
            for k in self.occ.get(l, ()):
                libre = None; nlibre = 0; sat = False
                for m in self.cl[k]:
                    val = self.valeur(m)
                    if val is True:
                        sat = True; break
                    if val is None:
                        nlibre += 1; libre = m
                if sat:
                    continue
                if nlibre == 0:
                    return False
                if nlibre == 1:
                    self.a[abs(libre)] = libre > 0
                    trace.append(abs(libre)); file.append(libre)
        return True

    def resoudre(self, tous=False, limite=None):
        self.a = [None] * (self.nv + 1)
        self.modeles = []
        trace = []
        file = []
        for c in self.cl:
            if len(c) == 1:
                l = c[0]
                if self.valeur(l) is False:
                    return self.modeles
                self.a[abs(l)] = l > 0; file.append(l)
        if not self.propager(file, trace):
            return self.modeles
        self._rec(tous, limite)
        return self.modeles

    def _rec(self, tous, limite):
        v = next((v for v in self.ordre if self.a[v] is None), None)
        if v is None:
            self.modeles.append(self.a[:])
            return not tous or (limite and len(self.modeles) >= limite)
        for val in (False, True):
            trace = [v]
            self.a[v] = val
            ok = self.propager([v if val else -v], trace)
            if ok and self._rec(tous, limite):
                return True
            for u in trace:
                self.a[u] = None
        return False


def table_de_modele(m, n):
    half = 1 << (n - 1); full = (1 << n) - 1
    f = [0] * (1 << n)
    for x in range(half):
        f[x] = 1 if m[x + 1] else 0
        f[x ^ full] = 1 - f[x]
    return f


def cadical(nv, clauses, temps=600, solveur="cadical"):
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as fh:
        fh.write("p cnf %d %d\n" % (nv, len(clauses)))
        for c in clauses:
            fh.write(" ".join(map(str, c)) + " 0\n")
        nom = fh.name
    try:
        p = subprocess.run([solveur, "-q", nom] if solveur == "cadical" else [solveur, "-q", nom],
                           capture_output=True, text=True, timeout=temps)
    except subprocess.TimeoutExpired:
        os.unlink(nom)
        return "INCONNU", None
    os.unlink(nom)
    if p.returncode == 20:
        return "UNSAT", None
    if p.returncode != 10:
        return "INCONNU", None
    val = [None] * (nv + 1)
    for ligne in p.stdout.splitlines():
        if ligne.startswith("v"):
            for t in ligne.split()[1:]:
                k = int(t)
                if k:
                    val[abs(k)] = k > 0
    return "SAT", val


def au_plus(lits, k, nv, cl):
    """Compteur séquentiel de Sinz : au plus k littéraux vrais. Renvoie le nouveau nv."""
    m = len(lits)
    if k >= m:
        return nv
    if k == 0:
        for x in lits:
            cl.append((-x,))
        return nv
    s = [[0] * (k + 1) for _ in range(m)]
    for i in range(m - 1):
        for j in range(1, k + 1):
            nv += 1; s[i][j] = nv
    cl.append((-lits[0], s[0][1]))
    for j in range(2, k + 1):
        cl.append((-s[0][j],))
    for i in range(1, m - 1):
        cl.append((-lits[i], s[i][1]))
        cl.append((-s[i - 1][1], s[i][1]))
        for j in range(2, k + 1):
            cl.append((-lits[i], -s[i - 1][j - 1], s[i][j]))
            cl.append((-s[i - 1][j], s[i][j]))
        cl.append((-lits[i], -s[i - 1][k]))
    cl.append((-lits[m - 1], -s[m - 2][k]))
    return nv


def requete_influence(n, base, borne_max=None, total_min=None):
    """Symétrie avec toutes les influences uniformes <= borne_max/2^(n-2), ou d'influence totale
    >= total_min/2^(n-2). Variables pivots par classe d'arêtes (une arête et son image par la
    négation totale)."""
    cl = list(base[0]); nv = base[1]
    full = (1 << n) - 1
    pivots = []
    for i in range(n):
        e = 1 << i; vus = set(); pl = []
        for x in range(1 << n):
            if x & e:
                continue
            x2 = x ^ full ^ e
            rep = min(x, x2)
            if rep in vus:
                continue
            vus.add(rep)
            a, b = lit_f(rep, n), lit_f(rep ^ e, n)
            nv += 1; p = nv
            cl += [(-a, b, p), (a, -b, p), (-p, a, b), (-p, -a, -b)]
            pl.append(p)
        pivots.append(pl)
    if borne_max is not None:
        for pl in pivots:
            nv = au_plus(pl, borne_max, nv, cl)
    if total_min is not None:
        tous = [p for pl in pivots for p in pl]
        nv = au_plus([-p for p in tous], len(tous) - total_min, nv, cl)
    return nv, cl


# ---------------------------------------------------------------- sections

def section_lemmes():
    titre("Énoncés démontrés : contrôles numériques des identités (lemmes A1, A2, prop. C1, C4)")
    # Lemme A1 : lignes avec a1 sur S1, a2 sur S2, a3 sur S3
    rows = [tuple(W[t][j] for t in range(3)) for j in range(5)]
    verifier(rows == [(0, 0, 0), (0, 1, 1), (1, 0, 1), (1, 1, 0), (1, 1, 0)],
             "lemme A1 : lignes = ∅, S2∪S3, S1∪S3, S1∪S2, S1∪S2")
    ok = True
    for n in range(1, 200):
        for k in range(n + 1):
            if 9 * k >= 4 * n and 2 * k <= n:
                s = (n - 2 * k, n - 2 * k, 3 * (n - 2 * k), 9 * k - 4 * n, 2 * (n - 2 * k), 5 * k - 2 * n)
                ok &= min(s) >= 0 and sum(s) == n and lignes(s) == (k,) * 5
    verifier(ok, "lemme A2 : tailles de classes entières >= 0, somme n, cinq lignes de poids k (n < 200)")
    y = (3, 2, 2, 1, 1)
    verifier([sum(y[j] * w[j] for j in range(5)) for w in W] == [4, 4, 4, 5, 4, 4],
             "certificat dual y = (3,2,2,1,1)/9 : y·a >= 4/9 pour tout a de A")
    ok = all(lignes((1, 1, 3, k, 2, 2 + k)) == (4 + k,) * 5 for k in range(100))
    verifier(ok, "prop. C1 : multiensemble (1,1,3,k,2,2+k) donne cinq lignes de poids 4+k")
    det = None
    import fractions
    Mx = [[F(W[t][j]) for t in range(6)] for j in range(5)] + [[F(1)] * 6]
    # déterminant par élimination
    m = [r[:] for r in Mx]; d = F(1)
    for c in range(6):
        p = next(r for r in range(c, 6) if m[r][c] != 0)
        if p != c:
            m[c], m[p] = m[p], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, 6):
            fac = m[r][c] / m[c][c]
            m[r] = [m[r][q] - fac * m[c][q] for q in range(6)]
    verifier(d in (1, -1), "matrice [A ; 1] unimodulaire (déterminant %s)" % d)
    # Proposition C4 corrigée : effacement d'une position
    for j in range(5):
        eff = [w[:j] + w[j + 1:] for w in A]
        dist = len(set(eff)) == 6
        dire("  position %d effacée : mots distincts = %s%s" % (j + 1, dist,
             "" if dist else "  (a3 et a4 coïncident : la ligne 5 n'est pas fonction des autres si q(a3)q(a4) > 0)"))
    verifier(all(len(set(w[:j] + w[j + 1:] for w in A)) == 6 for j in range(4)),
             "prop. C4 corrigée : lignes 1 à 4 fonctions des quatre autres pour toute loi")
    xor3 = set(tuple(a ^ b ^ c for a, b, c in zip(*t)) for t in itertools.product(W, repeat=3))
    verifier((1, 1, 1, 1, 1) not in xor3, "somme mod 2 de trois mots de A jamais égale à 11111")
    sans2 = [t for t in itertools.product(range(6), repeat=3)
             if all(sum(W[c][j] for c in t) != 2 for j in range(5))]
    attendu = {(i, i, i) for i in range(6)} | set(itertools.permutations((2, 2, 3)))
    verifier(set(sans2) == attendu, "triplets sans position de compte 2 : (a,a,a) et (a3,a3,a4) à l'ordre près")


def section_X():
    titre("Proposition C3 : famille X_k")
    # réduction finie : (b1,b2,b3) et T ⊆ A
    def val(s, cl):
        return int(s % 2 == 0) if cl == "M" else int(s == 2) if cl == "Z" else int(s != 1)
    ok = True
    for r in range(1, 7):
        for T in itertools.combinations(range(6), r):
            cls = ["Z" if all(W[t][j] == 0 for t in T) else "O" if all(W[t][j] == 1 for t in T) else "M"
                   for j in range(5)]
            for b in itertools.product(range(6), repeat=3):
                if not any(val(sum(W[c][j] for c in b), cls[j]) for j in range(5)):
                    ok = False
    verifier(ok, "réduction finie : 63 parties T × 216 triplets, toujours une ligne à 1")
    for k in range(1, 6):
        f = X_table(k); n = k + 3
        c, _ = controle_table(f, n)
        cnt = pivots_par_poids(f, n)
        I = infl(cnt, n, F(1, 2)); Sh = infl(cnt, n, "S")
        th = 3 - F(3 - k, 2 ** (k + 1)) if k >= 2 else F(5, 2)
        verifier(c and plie_idem(f, n) and not unate(f, n) and sum(I) == th,
                 "X_%d (arité %d) : symétrie (contrôle direct), non unate, I = %s = %.4f ; Shapley totale %.4f"
                 % (k, n, sum(I), float(sum(I)), float(sum(Sh))))
    for k in (6, 8, 10):
        f = X_table(k); n = k + 3
        Sh = infl(pivots_par_poids(f, n), n, "S")
        dire("  X_%d : Shapley totale %.4f (limite 5 : 3 coordonnées -> 1, k coordonnées -> 2/(k+3) chacune)"
             % (k, float(sum(Sh))))


def section_O1():
    titre("O1 · recompte")
    res = {}
    for n in (3, 4, 5):
        # énumération brute de toutes les tables pliées idempotentes, contrôle direct
        half = 1 << (n - 1); full = (1 << n) - 1
        libres = list(range(1, half))
        nb = nu = 0
        for bits in range(1 << len(libres)):
            f = [0] * (1 << n)
            for t, x in enumerate(libres):
                f[x] = (bits >> t) & 1
            for x in range(half):
                f[x ^ full] = 1 - f[x]
            if controle_table(f, n)[0]:
                nb += 1; nu += unate(f, n)
        res[n] = (nb, nu)
        dire("  arité %d (énumération brute, contrôle direct) : %d symétries, %d unates" % (n, nb, nu))
    verifier(res[3] == (7, 7) and res[4] == (56, 52) and res[5] == (1046, 851), "7, 56, 1 046 ; 7, 52, 851")
    # arité 6 : clauses + DPLL énumérateur, chaque modèle recontrôlé
    t = time.time()
    cl, half = clauses_symetrie(6)
    mods = DPLL(half, cl).resoudre(tous=True)
    tabs = [table_de_modele(m, 6) for m in mods]
    nu = sum(unate(f, 6) for f in tabs)
    okc = all(controle_table(f, 6)[0] for f in tabs)
    dire("  arité 6 : %d clauses distinctes, %d symétries (DPLL), %d unates, recontrôle direct de chaque modèle : %s [%.0f s]"
         % (len(cl) - 1, len(tabs), nu, okc, time.time() - t))
    verifier(len(tabs) == 46816 and nu == 33496 and okc, "arité 6 : 46 816 symétries, 33 496 unates")
    # comptage des 5 premières arités par le même chemin « clauses » (contrôle croisé)
    for n in (3, 4, 5):
        c, h = clauses_symetrie(n)
        verifier(len(DPLL(h, c).resoudre(tous=True)) == res[n][0], "arité %d : chemin clauses = chemin direct" % n)
    # majorité
    for n in range(3, 17, 2):
        g = lambda k, n=n: int(2 * k > n)
        dire("  majorité d'arité %d : %s" % (n, "symétrie" if controle_blocs(g, (n,)) is None else "non"))
    return tabs


def mesures_enum(n, tabs):
    lois = [("μ_1/10", F(1, 10)), ("μ_1/4", F(1, 4)), ("μ_2/5", F(2, 5)), ("μ_4/9", F(4, 9)),
            ("uniforme", F(1, 2)), ("Shapley", "S")]
    st = {nom: [None, None, None, None] for nom, _ in lois}  # min tot, max tot, min max, max max
    nb_inf = {d: [10 ** 9, -1] for d in (F(1, 10), F(1, 5), F(3, 10))}
    for f in tabs:
        cnt = pivots_par_poids(f, n)
        for nom, p in lois:
            I = infl(cnt, n, p); tot = sum(I); mx = max(I)
            s = st[nom]
            s[0] = tot if s[0] is None else min(s[0], tot)
            s[1] = tot if s[1] is None else max(s[1], tot)
            s[2] = mx if s[2] is None else min(s[2], mx)
            s[3] = mx if s[3] is None else max(s[3], mx)
            if nom == "uniforme":
                for d in nb_inf:
                    k = sum(1 for v in I if v >= d)
                    nb_inf[d][0] = min(nb_inf[d][0], k); nb_inf[d][1] = max(nb_inf[d][1], k)
    dire("  arité %d, %d symétries :" % (n, len(tabs)))
    for nom, _ in lois:
        s = st[nom]
        dire("    %-9s influence totale %.4f – %.4f ; influence max %.4f – %.4f" % (nom, *map(float, s)))
    for d, (a, b) in nb_inf.items():
        dire("    uniforme : nombre de coordonnées d'influence >= %s : de %d à %d" % (d, a, b))
    return st


def section_O2(tabs6):
    titre("O2 · mesures exactes, arités 5 et 6 (énumération complète)")
    cl, h = clauses_symetrie(5)
    tabs5 = [table_de_modele(m, 5) for m in DPLL(h, cl).resoudre(tous=True)]
    s5 = mesures_enum(5, tabs5)
    s6 = mesures_enum(6, tabs6)
    verifier(s5["uniforme"][1] == F(23, 8) and s5["uniforme"][2] == F(3, 8) and s6["uniforme"][1] == 3
             and s6["uniforme"][2] == F(3, 8) and s5["Shapley"][2] == F(1, 5),
             "uniforme : max total 23/8 et 3, min de l'influence max 3/8 (arités 5, 6) ; Shapley min max 1/5")
    # mineurs 2-à-1, arité 6 -> 3
    t = time.time()
    couplages = []
    def coupl(rest):
        if not rest:
            yield []
            return
        a = rest[0]
        for b in rest[1:]:
            r2 = [x for x in rest if x not in (a, b)]
            for c in coupl(r2):
                yield [(a, b)] + c
    couplages = list(coupl(list(range(6))))
    pire = F(1); temoin = None
    for f in tabs6:
        I = [F(m, 64) for m in (sum(c) for c in pivots_par_poids(f, 6))]
        gros = [i for i in range(6) if I[i] >= F(1, 4)]
        if not gros:
            continue
        infl_min = {}
        for cp in couplages:
            pi = [0] * 6
            for lab, (a, b) in enumerate(cp):
                pi[a] = pi[b] = lab
            g = [f[sum(((y >> pi[i]) & 1) << i for i in range(6))] for y in range(8)]
            Ig = [sum(1 for y in range(8) if g[y] != g[y ^ (1 << l)]) for l in range(3)]
            for i in gros:
                infl_min.setdefault(i, 0)
                if F(Ig[pi[i]], 8) >= F(1, 4):
                    infl_min[i] += 1
        for i in gros:
            p = F(infl_min[i], 15)
            if p < pire:
                pire, temoin = p, (f, i)
    dire("  mineurs 2-à-1 (6 -> 3, 15 couplages) : min sur (f, i) avec Inf_i >= 1/4 de Pr[Inf_pi(i)(f^pi) >= 1/4] = %s [%.0f s]"
         % (pire, time.time() - t))
    verifier(pire == F(1, 5), "proportion minimale 1/5")


def section_O2_sat7():
    titre("O2 · arité 7 par SAT (CaDiCaL), témoins recontrôlés")
    t = time.time()
    cl, half = clauses_symetrie(7)
    dire("  %d clauses de symétrie distinctes [%.0f s]" % (len(cl) - 1, time.time() - t))
    base = (cl, half)
    out = {}
    for nom, kw in (("toutes les influences <= 10/32", dict(borne_max=10)),
                    ("toutes les influences <= 9/32", dict(borne_max=9)),
                    ("influence totale >= 97/32", dict(total_min=97)),
                    ("influence totale >= 98/32", dict(total_min=98))):
        t = time.time()
        nv, c2 = requete_influence(7, base, **kw)
        verdict, val = cadical(nv, c2, temps=600)
        info = ""
        if verdict == "SAT":
            f = table_de_modele(val, 7)
            ok, _ = controle_table(f, 7)
            I = [F(sum(c), 128) for c in pivots_par_poids(f, 7)]
            info = " · recontrôle direct %s · influences %s · max %s · total %s · unate %s" % (
                ok, [str(v) for v in I], max(I), sum(I), unate(f, 7))
            if not ok:
                verifier.echecs += 1
        elif verdict == "UNSAT" and not RAPIDE:
            v2, _ = cadical(nv, c2, temps=600, solveur="kissat")
            info = " · Kissat : %s" % v2
        out[nom] = verdict
        dire("  %s : %s [%.0f s]%s" % (nom, verdict, time.time() - t, info))
    verifier(out["toutes les influences <= 10/32"] == "SAT" and out["toutes les influences <= 9/32"] == "UNSAT",
             "arité 7 : min de l'influence max = 10/32 (verdict UNSAT non certifié par preuve)")
    verifier(out["influence totale >= 97/32"] == "SAT" and out["influence totale >= 98/32"] == "UNSAT",
             "arité 7 : max de l'influence totale = 97/32 (verdict UNSAT non certifié par preuve)")


def blocs_cegar(t, depend_k2=False, temps=600):
    """Symétrie bloc-symétrique sur des blocs de tailles (t, t+1). CEGAR : clauses ajoutées à la
    demande, chacune justifiée par un couple de compositions. Renvoie (verdict, g, clauses, nv)."""
    a, b = t, t + 1
    var = {}
    for k1 in range(a + 1):
        for k2 in range(b + 1):
            if (k1, k2) < (a - k1, b - k2):
                var[(k1, k2)] = len(var) + 1

    def lit(k1, k2):
        return var[(k1, k2)] if (k1, k2) in var else -var[(a - k1, b - k2)]
    nv = len(var)
    cl = [(-var[(0, 0)],)]
    if depend_k2:
        aux = []
        for k1 in range(a + 1):
            for k2 in range(b):
                nv += 1; d = nv; x, y = lit(k1, k2), lit(k1, k2 + 1)
                cl += [(-d, x, y), (-d, -x, -y)]
                aux.append(d)
        cl.append(tuple(aux))
    L1 = sorted(set(lignes(c) for c in comps(a)))
    L2 = sorted(set(lignes(c) for c in comps(b)))
    idx2 = {}
    for q, r in enumerate(L2):
        for j in range(5):
            idx2[(j, r[j])] = idx2.get((j, r[j]), 0) | (1 << q)
    vals = [sorted(set(r[j] for r in L2)) for j in range(5)]
    vus = set()
    t0 = time.time()
    while True:
        verdict, val = cadical(nv, cl, temps=max(1, temps - (time.time() - t0)))
        if verdict != "SAT":
            return verdict, None, cl, nv
        g = {}
        for k1 in range(a + 1):
            for k2 in range(b + 1):
                l = lit(k1, k2)
                g[(k1, k2)] = int(val[abs(l)] == (l > 0))
        nouv = 0
        for r1 in L1:
            bset = -1
            for j in range(5):
                bj = 0
                for v in vals[j]:
                    if g[(r1[j], v)] == 0:
                        bj |= idx2[(j, v)]
                bset &= bj
                if not bset:
                    break
            while bset and nouv < 4000:
                q = (bset & -bset).bit_length() - 1
                bset &= bset - 1
                r2 = L2[q]
                c = tuple(sorted(set(lit(r1[j], r2[j]) for j in range(5))))
                if c not in vus and not any(-l in c for l in c):
                    vus.add(c); cl.append(c); nouv += 1
        if nouv == 0:
            return "SAT", g, cl, nv


def section_O4():
    titre("O4 · familles très symétriques")
    # fonctions du poids
    t = time.time()
    hauts = []
    for n in range(9, 30 if not RAPIDE else 22, 2):
        var = {k: k + 1 for k in range(n // 2 + 1)}  # g(k) pour k <= n//2 ; g(n-k) = 1 - g(k)
        lit = lambda k, n=n: var[k] if k <= n // 2 else -var[n - k]
        cl = {(-1,)}
        for c in comps(n):
            r = lignes(c)
            s = set(lit(k) for k in r)
            if not any(-l in s for l in s):
                cl.add(tuple(sorted(s)))
        m = DPLL(n // 2 + 1, sorted(cl)).resoudre()
        hauts.append((n, "aucune" if not m else "existe"))
    dire("  fonctions du seul poids (DPLL complet, sans solveur externe) : %s [%.0f s]" % (hauts, time.time() - t))
    verifier(all(v == "aucune" for _, v in hauts), "aucune symétrie fonction du poids aux arités impaires testées >= 9")
    maj_ok = [n for n in (3, 5, 7) if controle_blocs(lambda k, n=n: int(2 * k > n), (n,)) is None]
    verifier(maj_ok == [3, 5, 7], "majorité symétrie aux arités 3, 5, 7")
    # majorités signées corrigées
    t = time.time()
    liste = []
    for n in range(3, 24 if RAPIDE else 26, 2):
        for a in range(n + 1):
            if controle_blocs(M_signee(a, n - a), (a, n - a)) is None:
                liste.append((a, n - a))
    dire("  majorités signées corrigées M(a,b) symétries, 3 <= a+b <= %d : %s [%.0f s]" % (n, liste, time.time() - t))
    # preuve pour a >= 8 : matrice explicite ; pour a <= 7 : noyau sans ligne nulle prolongeable
    ok = True
    for a in range(8, 120):
        for b in range(0, 120):
            if (a + b) % 2 == 0:
                continue
            if a % 2:  # b pair
                c = (1, 1, 3, (a - 9) // 2, 2, 2 + (a - 9) // 2); d = (0, 0, 0, b // 2, 0, b // 2)
            else:      # b impair
                c = (1, 1, 3, (a - 8) // 2, 2, 1 + (a - 8) // 2); d = (0, 0, 0, (b + 1) // 2, 0, (b - 1) // 2)
            if sum(c) != a or sum(d) != b:
                ok = False; continue
            r1, r2 = lignes(c), lignes(d)
            g = M_signee(a, b)
            ok &= all(g(r1[j], r2[j]) == 0 for j in range(5))
    verifier(ok, "M(a,b) n'est pas une symétrie pour 8 <= a < 120, 0 <= b < 120 (matrice explicite du §B3)")
    # b >= a + 3 : x = a fois a3 ; y = c fois a1, c fois a2, (a+1) fois a3, avec b = 2c + a + 1
    ok = True
    for a in range(0, 120):
        for c in range(1, 60):
            b = 2 * c + a + 1
            g = M_signee(a, b)
            r1 = lignes((0, 0, a, 0, 0, 0)); r2 = lignes((c, c, a + 1, 0, 0, 0))
            ok &= all(g(r1[j], r2[j]) == 0 for j in range(5))
    verifier(ok, "M(a,b) n'est pas une symétrie pour b >= a+3 (matrice explicite, a < 120, c < 60)")
    reste = [(a, b) for a in range(8) for b in range(0, a + 2) if (a + b) % 2 == 1 and a + b >= 3]
    verifier(max(a + b for a, b in reste) <= n, "cas restants (a <= 7, b <= a+1, arité <= 15) couverts par l'énumération")
    verifier(len(liste) == 18 and max(a + b for a, b in liste) == 13, "18 couples, arité maximale 13 (M(6,7))")
    signees = sorted((a, b) for a, b in liste if a > b)
    verifier(len(signees) == 12, "dont 12 majorités signées L(a,b) avec a > b (énoncé B3)")
    # blocs (t, t+1)
    tmax = 10 if RAPIDE else 13
    for t in range(2, tmax + 1):
        t1 = time.time()
        verdict, g, cl, nv = blocs_cegar(t)
        info = ""
        if verdict == "SAT":
            gg = lambda k1, k2, g=g: g[(k1, k2)]
            info = "contrôle par compositions : %s" % (controle_blocs(gg, (t, t + 1)) is None)
            dep2 = any(g[(k1, k2)] != g[(k1, k2 + 1)] for k1 in range(t + 1) for k2 in range(t + 1))
            info += " · dépend du bloc de %d : %s" % (t + 1, dep2)
            gm = M_signee(t, t + 1)
            info += " · égale à M(%d,%d) : %s" % (t, t + 1, all(g[(k1, k2)] == gm(k1, k2)
                                                         for k1 in range(t + 1) for k2 in range(t + 2)))
        elif verdict == "UNSAT" and t <= 9:
            ok_dp = not DPLL(nv, cl).resoudre()
            info = "%d clauses ; DPLL interne : %s" % (len(cl), "UNSAT" if ok_dp else "SAT ?!")
            if not ok_dp:
                verifier.echecs += 1
        elif verdict == "UNSAT":
            info = "%d clauses ; Kissat : %s" % (len(cl), cadical(nv, cl, solveur="kissat")[0])
        dire("  blocs (%d, %d) : %s · %s [%.0f s]" % (t, t + 1, verdict, info, time.time() - t1))
    v, _, cl, nv = blocs_cegar(7, depend_k2=True)
    ok_dp = not DPLL(nv, cl).resoudre()
    dire("  blocs (7, 8) dépendant du bloc de 8 : %s ; DPLL interne : %s" % (v, "UNSAT" if ok_dp else "SAT"))
    verifier(v == "UNSAT" and ok_dp, "toute symétrie (7, 8) ignore le bloc de 8")


def section_minimiseurs():
    titre("Point 2 · minimiseurs connus de l'influence maximale uniforme, arités 7 à 13")
    temoin8 = ("0111111111111111111111111111111100000000001111110011111100111111000000110011001100001111111111110000000000110011000011110011111100000011000011110011001111111111000000000000111100110011001111110000001100000011000000111111111100000000000000000000000000000001")
    cas = [("Maj_7", 7, maj_table(7)),
           ("témoin SAT de B, arité 8", 8, [int(c) for c in temoin8]),
           ("L(6,3) = Maj_9(x, ¬y)", 9, table_blocs(M_signee(6, 3), 6, 3)),
           ("L(5,4)", 9, table_blocs(M_signee(5, 4), 5, 4)),
           ("L(6,5)", 11, table_blocs(M_signee(6, 5), 6, 5)),
           ("M(6,7) corrigée", 13, table_blocs(M_signee(6, 7), 6, 7)),
           ("M(5,6) corrigée", 11, table_blocs(M_signee(5, 6), 5, 6)),
           ("M(4,5) corrigée", 9, table_blocs(M_signee(4, 5), 4, 5))]
    for nom, n, f in cas:
        t = time.time()
        assert len(f) == 1 << n
        ok = controle_table(f, n)[0] and plie_idem(f, n)
        cnt = pivots_par_poids(f, n)
        I = infl(cnt, n, F(1, 2)); S = infl(cnt, n, "S")
        dire("  %-26s arité %2d · symétrie (contrôle direct) %s · unate %s · Inf max %.4f · Inf totale %.4f · Shapley max %.4f · Shapley totale %.4f [%.0f s]"
             % (nom, n, ok, unate(f, n), float(max(I)), float(sum(I)), float(max(S)), float(sum(S)), time.time() - t))
        if not ok:
            verifier.echecs += 1
    # structure du témoin d'arité 8 : coordonnées interchangeables
    f = [int(c) for c in temoin8]; n = 8
    def echange(f, i, j):
        g = [0] * len(f)
        for x in range(len(f)):
            bi, bj = (x >> i) & 1, (x >> j) & 1
            y = x & ~((1 << i) | (1 << j)) | (bj << i) | (bi << j)
            g[y] = f[x]
        return g
    classes = []
    for i in range(n):
        for c in classes:
            if echange(f, i, c[0]) == f:
                c.append(i); break
        else:
            classes.append([i])
    dire("  témoin d'arité 8 : classes de coordonnées interchangeables %s" % classes)
    for C in (F(23, 8), F(3), F(97, 32), F(4), F(5)):
        c = float(C)
        dire("  KKL (O'Donnell §9.6) : si I[f] <= %s alors MaxInf[f] >= 9·I^-2·9^-I >= %.3g" % (C, 9 / c ** 2 * 9 ** -c))


def main():
    dire("CYC-0082 · programme du démonstrateur · %s" % ("mode rapide" if RAPIDE else "mode complet"))
    section_lemmes()
    section_X()
    tabs6 = section_O1()
    section_O2(tabs6)
    if not RAPIDE:
        section_O2_sat7()
    section_O4()
    section_minimiseurs()
    titre("Fin : %d échec(s)" % verifier.echecs)
    sys.exit(1 if verifier.echecs else 0)


if __name__ == "__main__":
    main()
