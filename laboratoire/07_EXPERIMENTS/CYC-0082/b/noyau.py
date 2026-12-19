"""CYC-0082, explorateur B : noyau commun, écrit pour ce cycle (bibliothèque standard seule).

Couple : A = {00111, 01011, 01100, 01101, 10001, 10010} ⊆ {0,1}^5, B = OU_5.
Une fonction f : {0,1}^n -> {0,1} est représentée par sa table : liste t de longueur 2^n, t[x] = f(x),
où le bit i de l'entier x est la coordonnée i (0 <= i < n).

Deux contrôles indépendants de la propriété de symétrie (polymorphisme) :
  * est_symetrie(t, n) : parcours en profondeur colonne par colonne, élagué par les préfixes des
    lignes qui peuvent encore finir dans f^{-1}(0) ; ne construit aucune clause ;
  * clauses_preservation(n) : clauses « une des 5 lignes vaut 1 », dédoublonnées, pour les solveurs.
"""
import itertools, math, os, subprocess, tempfile
from fractions import Fraction

A = [tuple(int(c) for c in w) for w in ("00111", "01011", "01100", "01101", "10001", "10010")]


# ---------- propriétés élémentaires ----------

def est_pliee(t, n):
    plein = (1 << n) - 1
    return all(t[x] != t[plein ^ x] for x in range(1 << n))


def est_idempotente(t, n):
    return t[0] == 0 and t[(1 << n) - 1] == 1


def est_symetrie(t, n):
    """Vrai si aucune matrice 5 x n à colonnes dans A n'a ses 5 lignes dans f^{-1}(0)."""
    zeros = [x for x in range(1 << n) if t[x] == 0]
    pref = [set() for _ in range(n + 1)]
    for z in zeros:
        for m in range(n + 1):
            pref[m].add(z & ((1 << m) - 1))
    lignes = [0] * 5

    def dfs(m):
        if m == n:
            return True                      # matrice entière dans les zéros : violation
        for a in A:
            ok = True
            nouv = []
            for j in range(5):
                v = lignes[j] | (a[j] << m)
                if v not in pref[m + 1]:
                    ok = False
                    break
                nouv.append(v)
            if ok:
                sauv = lignes[:]
                lignes[:] = nouv
                if dfs(m + 1):
                    return True
                lignes[:] = sauv
        return False

    return not dfs(0)


def violation(t, n):
    """Renvoie une matrice violante (liste de n colonnes) ou None. Même parcours que est_symetrie."""
    zeros = set(x for x in range(1 << n) if t[x] == 0)
    pref = [set(z & ((1 << m) - 1) for z in zeros) for m in range(n + 1)]
    pile = []

    def dfs(m, lignes):
        if m == n:
            return True
        for a in A:
            nouv = [lignes[j] | (a[j] << m) for j in range(5)]
            if all(v in pref[m + 1] for v in nouv):
                pile.append(a)
                if dfs(m + 1, nouv):
                    return True
                pile.pop()
        return False

    return list(pile) if dfs(0, [0] * 5) else None


def est_unate(t, n):
    for i in range(n):
        b = 1 << i
        croit = all(t[x] <= t[x | b] for x in range(1 << n) if not x & b)
        decroit = all(t[x] >= t[x | b] for x in range(1 << n) if not x & b)
        if not (croit or decroit):
            return False
    return True


def coordonnees_non_monotones(t, n):
    res = []
    for i in range(n):
        b = 1 << i
        croit = all(t[x] <= t[x | b] for x in range(1 << n) if not x & b)
        decroit = all(t[x] >= t[x | b] for x in range(1 << n) if not x & b)
        if not (croit or decroit):
            res.append(i)
    return res


def majorite(n):
    return [int(2 * bin(x).count("1") > n) for x in range(1 << n)]


# ---------- influences ----------

def pivots_par_poids(t, n):
    """c[i][k] = nombre de x de poids k tels que f(x) != f(x ^ e_i)."""
    poids = [bin(x).count("1") for x in range(1 << n)]
    c = [[0] * (n + 1) for _ in range(n)]
    for i in range(n):
        b = 1 << i
        ci = c[i]
        for x in range(1 << n):
            if t[x] != t[x ^ b]:
                ci[poids[x]] += 1
    return c


def influence_biaisee(ci, n, p):
    """Inf_i^{(p)} = sum_k c[k] p^k (1-p)^{n-k} (probabilité que changer x_i change f, x ~ mu_p)."""
    return sum(ck * p ** k * (1 - p) ** (n - k) for k, ck in enumerate(ci))


def influence_shapley(ci, n, exacte=False):
    """Inf_i^Phi = int_0^1 Inf_i^{(p)} dp = sum_k c[k] / ((n+1) C(n,k))  (Owen ; BM, prop. 2.3)."""
    if exacte:
        return sum(Fraction(ck, (n + 1) * math.comb(n, k)) for k, ck in enumerate(ci))
    return sum(ck / ((n + 1) * math.comb(n, k)) for k, ck in enumerate(ci))


def profil(t, n, ps=(0.5, 0.3, 0.1)):
    c = pivots_par_poids(t, n)
    r = {}
    for p in ps:
        inf = [influence_biaisee(ci, n, p) for ci in c]
        r[f"p={p}"] = inf
    r["Phi"] = [influence_shapley(ci, n) for ci in c]
    return r


# ---------- clauses et solveurs ----------

def lignes_de(cols, n):
    return [sum(cols[i][j] << i for i in range(n)) for j in range(5)]


def clauses_preservation(n):
    """Ensembles de 5 points (au plus) dont l'un doit valoir 1 ; énumération directe des 6^n matrices
    par produit cartésien (code distinct du parcours d'est_symetrie)."""
    cl = set()
    for cols in itertools.product(range(6), repeat=n):
        cl.add(frozenset(lignes_de([A[c] for c in cols], n)))
    return cl


def var_pliee(x, n):
    """Codage plié sur la coordonnée n-1 : f(x) = v si x < 2^{n-1}, sinon f(x) = ¬v(¬x).
    Renvoie (indice DIMACS, signe) ou une constante 0/1 (idempotence : f(0) = 0)."""
    plein = (1 << n) - 1
    if x == 0:
        return 0
    if x == plein:
        return 1
    if x < (1 << (n - 1)):
        return (x, True)
    return (plein ^ x, False)


def cnf_pliee(n, clauses):
    out = []
    for c in clauses:
        lits = set()
        vraie = False
        for x in c:
            v = var_pliee(x, n)
            if v == 1:
                vraie = True
                break
            if v == 0:
                continue
            lits.add(v[0] if v[1] else -v[0])
        if vraie:
            continue
        if any(-l in lits for l in lits):
            continue
        out.append(sorted(lits))
    return out


def table_depuis_modele(modele, n):
    plein = (1 << n) - 1
    t = [0] * (1 << n)
    for x in range(1 << n):
        v = var_pliee(x, n)
        if v in (0, 1):
            t[x] = v
        else:
            val = modele.get(v[0], False)
            t[x] = int(val) if v[1] else int(not val)
    return t


def resoudre(nbvar, cnf, solveur="cadical", graine=None, temps=600):
    """Renvoie (statut, modèle) ; statut 'SAT', 'UNSAT' ou 'INCONNU'."""
    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as f:
        f.write(f"p cnf {nbvar} {len(cnf)}\n")
        for c in cnf:
            f.write(" ".join(map(str, c)) + " 0\n")
        chemin = f.name
    args = [solveur, "-q"]
    if graine is not None and solveur == "cadical":
        args += [f"--seed={graine}"]
    if graine is not None and solveur == "kissat":
        args += [f"--seed={graine}"]
    args.append(chemin)
    try:
        r = subprocess.run(args, capture_output=True, text=True, timeout=temps)
    except subprocess.TimeoutExpired:
        os.unlink(chemin)
        return "INCONNU", None
    os.unlink(chemin)
    if r.returncode == 20:
        return "UNSAT", None
    if r.returncode != 10:
        return "INCONNU", None
    modele = {}
    for ligne in r.stdout.splitlines():
        if ligne.startswith("v "):
            for s in ligne[2:].split():
                k = int(s)
                if k:
                    modele[abs(k)] = k > 0
    return "SAT", modele
