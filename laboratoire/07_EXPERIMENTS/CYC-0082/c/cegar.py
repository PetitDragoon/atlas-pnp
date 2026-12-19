"""Synthèse de symétries du cas nº 16 sous un groupe de permutations des coordonnées, par CEGAR :
un solveur propose f (variables par orbite de points), un second problème SAT cherche une matrice
à colonnes dans A dont les cinq lignes tombent dans f^{-1}(0) ; chaque matrice trouvée devient une clause.
Le second problème est un codage indépendant des contraintes (variables = choix de colonnes).

    python3 -B cegar.py N [cyclique|blocs:K|aucun] [cadical|kissat]
"""
import os, random, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import A, A_MOTS

TMP = tempfile.mkdtemp(prefix="cyc82c_")


def resoudre(nv, clauses, solveur="cadical", hypotheses=()):
    chemin = os.path.join(TMP, f"q{random.randrange(10**9)}.cnf")
    with open(chemin, "w") as fh:
        fh.write(f"p cnf {nv} {len(clauses) + len(hypotheses)}\n")
        for c in clauses: fh.write(" ".join(map(str, c)) + " 0\n")
        for h in hypotheses: fh.write(f"{h} 0\n")
    r = subprocess.run([solveur, "-q", chemin], capture_output=True, text=True)
    os.remove(chemin)
    if r.returncode == 20: return None
    if r.returncode != 10: raise RuntimeError(r.stdout[-500:] + r.stderr[-500:])
    vrai = set()
    for l in r.stdout.splitlines():
        if l.startswith("v "): vrai.update(int(t) for t in l[2:].split() if int(t) > 0)
    return vrai


def groupe(n, nom):
    """Générateurs (permutations p : coordonnée i -> p[i]) du groupe imposé."""
    if nom == "aucun": return []
    if nom == "cyclique": return [[(i + 1) % n for i in range(n)]]
    if nom.startswith("blocs:"):          # rotation simultanée de n/K blocs de taille K
        K = int(nom.split(":")[1]); assert n % K == 0
        return [[(i // K) * K + ((i % K) + 1) % K for i in range(n)]]
    raise ValueError(nom)


def permute(x, p, n):
    y = 0
    for i in range(n):
        if (x >> i) & 1: y |= 1 << p[i]
    return y


class Codage:
    """Une variable par paire {orbite O, orbite de ¬O} ; lit[x] = ±v, ou 'F'/'V' pour 0 et 1...1."""
    def __init__(self, n, gens):
        self.n = n; N = 1 << n; plein = N - 1
        orb = [-1] * N; orbites = []
        for x in range(N):
            if orb[x] >= 0: continue
            k = len(orbites); pile = [x]; orb[x] = k; O = [x]
            while pile:
                y = pile.pop()
                for p in gens:
                    z = permute(y, p, n)
                    if orb[z] < 0: orb[z] = k; O.append(z); pile.append(z)
            orbites.append(O)
        self.lit = [None] * N; nv = 0; self.contradiction = False
        for k, O in enumerate(orbites):
            x = O[0]
            if self.lit[x] is not None: continue
            kc = orb[plein ^ x]
            if kc == k: self.contradiction = True; return
            if x == 0:
                for y in O: self.lit[y] = 0          # faux
                for y in orbites[kc]: self.lit[y] = None or "V"
                for y in O: self.lit[y] = "F"
                continue
            nv += 1
            for y in O: self.lit[y] = nv
            for y in orbites[kc]: self.lit[y] = -nv
        self.nv = nv

    def clause(self, lignes):
        c = set()
        for r in lignes:
            l = self.lit[r]
            if l == "V": return None
            if l == "F": continue
            if -l in c: return None
            c.add(l)
        return sorted(c)

    def table(self, vrai):
        f = []
        for l in self.lit:
            if l == "V": f.append(1)
            elif l == "F": f.append(0)
            else: f.append(int((abs(l) in vrai) == (l > 0)))
        return f


def matrice_violee(f, n, solveur="cadical", interdits=()):
    """Cherche par SAT une matrice 5 × n à colonnes dans A dont les cinq lignes ont f = 0.
    Variables : c[i][k] = la colonne i est le k-ième mot de A (exactement un). Pour chaque ligne j et chaque
    point y avec f(y) = 1 : la ligne j diffère de y en au moins une coordonnée."""
    var = lambda i, k: 6 * i + k + 1
    cl = []
    for i in range(n):
        cl.append([var(i, k) for k in range(6)])
        for k in range(6):
            for l in range(k + 1, 6): cl.append([-var(i, k), -var(i, l)])
    uns = [y for y in range(1 << n) if f[y]]
    for j in range(5):
        for y in uns:
            c = []
            for i in range(n):
                # bit i de la ligne j vaut 1 ssi la colonne i est un mot k avec A[k][j] = 1
                ks = [k for k in range(6) if A[k][j] != ((y >> i) & 1)]
                c.extend(var(i, k) for k in ks)
            cl.append(c)
    for cols in interdits:   # exclure des matrices déjà trouvées
        cl.append([-var(i, cols[i]) for i in range(n)])
    s = resoudre(6 * n, cl, solveur)
    if s is None: return None
    cols = [next(k for k in range(6) if var(i, k) in s) for i in range(n)]
    return cols


def lignes_cols(cols, n):
    return [sum(A[cols[i]][j] << i for i in range(n)) for j in range(5)]


def synthese(n, nom="cyclique", solveur="cadical", graine=0, extra=None, limite=3600, journal=True):
    rnd = random.Random(graine)
    C = Codage(n, groupe(n, nom))
    if C.contradiction: return "contradiction (une orbite contient son complément)", None, 0
    clauses = set(); t0 = time.time()
    for _ in range(3000):          # amorce aléatoire
        cols = [rnd.randrange(6) for _ in range(n)]
        c = C.clause(lignes_cols(cols, n))
        if c is not None: clauses.add(tuple(c))
    extra = extra or []
    it = 0
    while True:
        it += 1
        s = resoudre(C.nv, list(clauses) + extra, solveur)
        if s is None: return "aucune", None, it
        f = C.table(s)
        # plusieurs contre-exemples par tour : quelques recherches SAT avec exclusion
        trouves = []
        for _ in range(8):
            cols = matrice_violee(f, n, solveur, trouves)
            if cols is None: break
            trouves.append(cols)
            c = C.clause(lignes_cols(cols, n))
            assert c is not None
            clauses.add(tuple(c))
        if not trouves: return "témoin", f, it
        if journal and it % 50 == 0: print(f"   … tour {it}, {len(clauses)} clauses, {time.time() - t0:.0f} s", flush=True)
        if time.time() - t0 > limite: return "limite", None, it


if __name__ == "__main__":
    n = int(sys.argv[1]); nom = sys.argv[2] if len(sys.argv) > 2 else "cyclique"
    sv = sys.argv[3] if len(sys.argv) > 3 else "cadical"
    t0 = time.time()
    v, f, it = synthese(n, nom, sv)
    print(f"arité {n}, groupe {nom} : {v} ({it} tours, {time.time() - t0:.0f} s)")
    if f: print("   table :", "".join(map(str, f)))
