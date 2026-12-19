"""Plus petite influence maximale (loi uniforme) d'une symétrie du cas nº 16, par SAT.

Question posée au solveur, pour une arité n et un entier K : existe-t-il une symétrie pliée
idempotente dont chaque coordonnée a au plus K classes d'arêtes sensibles, soit une influence
uniforme au plus K / 2^(n-2) ? (Une classe = une arête et son image par la négation totale, qui ont
la même sensibilité pour une fonction pliée.) Recherche dichotomique sur K.

Chaque témoin est recontrôlé par noyau.est_symetrie (parcours des 6^n matrices) et ses influences
sont recalculées sur la table de vérité.

    python3 -B sat_influence.py 7 [cadical|kissat]
"""
import os, subprocess, sys, tempfile, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K

DOSSIER = tempfile.mkdtemp(prefix="cyc82a-")


class Formule:
    def __init__(self, nv):
        self.nv = nv
        self.cl = []

    def nouvelle(self):
        self.nv += 1
        return self.nv

    def au_plus(self, xs, k):
        """Compteur séquentiel de Sinz : somme des xs <= k."""
        n = len(xs)
        if k >= n:
            return
        if k == 0:
            for x in xs:
                self.cl.append([-x])
            return
        s = [[self.nouvelle() for _ in range(k)] for _ in range(n)]
        self.cl.append([-xs[0], s[0][0]])
        for j in range(1, k):
            self.cl.append([-s[0][j]])
        for i in range(1, n):
            self.cl.append([-xs[i], s[i][0]])
            self.cl.append([-s[i - 1][0], s[i][0]])
            for j in range(1, k):
                self.cl.append([-xs[i], -s[i - 1][j - 1], s[i][j]])
                self.cl.append([-s[i - 1][j], s[i][j]])
            self.cl.append([-xs[i], -s[i - 1][k - 1]])

    def resoudre(self, solveur="cadical", limite=600):
        chemin = os.path.join(DOSSIER, "f.cnf")
        with open(chemin, "w") as fh:
            fh.write(f"p cnf {self.nv} {len(self.cl)}\n")
            for c in self.cl:
                fh.write(" ".join(map(str, c)) + " 0\n")
        try:
            r = subprocess.run([solveur, "-q", chemin], capture_output=True, text=True, timeout=limite)
        except subprocess.TimeoutExpired:
            return None
        if r.returncode == 20:
            return False
        if r.returncode != 10:
            return None
        vrais = set()
        for ligne in r.stdout.splitlines():
            if ligne.startswith("v "):
                vrais.update(int(t) for t in ligne[2:].split() if int(t) > 0)
        return vrais


def lit(x, n):
    return K.litteral(x, n)


def sensibilites(F, n, i):
    """Variables d_e (une par classe d'arêtes de direction i) avec f(x) xor f(x+e_i) -> d_e."""
    plein = (1 << n) - 1
    b = 1 << i
    vues = set()
    ds = []
    for x in range(1 << n):
        if x & b:
            continue
        y = x | b
        rep = min(x, plein ^ y)
        if rep in vues:
            continue
        vues.add(rep)
        lx, ly = lit(x, n), lit(y, n)
        # valeurs constantes possibles seulement pour x = 0 ou y = plein
        if isinstance(lx, bool) and isinstance(ly, bool):
            if lx != ly:
                d = F.nouvelle(); F.cl.append([d]); ds.append(d)
            continue
        d = F.nouvelle()
        if isinstance(lx, bool):
            # f(x) constante cx : sensible ssi f(y) != cx
            F.cl.append([d, ly] if lx else [d, -ly])
        elif isinstance(ly, bool):
            F.cl.append([d, lx] if ly else [d, -lx])
        else:
            F.cl.append([d, -lx, ly])
            F.cl.append([d, lx, -ly])
        ds.append(d)
    return ds


def formule(n, Kmax, base=None):
    nv = (1 << (n - 1)) - 1
    F = Formule(nv)
    F.cl.extend(base if base is not None else K.clauses_symetrie(n))
    for i in range(n):
        F.au_plus(sensibilites(F, n, i), Kmax)
    return F


def mesurer(f, n):
    infl = [len(K.pivots(f, n, i)) / 2 ** (n - 1) for i in range(n)]
    return infl


def plus_petite_influence_max(n, solveur="cadical"):
    base = K.clauses_symetrie(n)
    lo, hi = 0, 1 << (n - 2)   # K = hi toujours satisfaisable (majorité ou autre)
    meilleur = None
    journal = []
    # borne haute par un premier témoin sans contrainte
    while lo < hi:
        mid = (lo + hi) // 2
        t0 = time.time()
        r = formule(n, mid, base).resoudre(solveur)
        journal.append((mid, "SAT" if r else ("UNSAT" if r is False else "?"), round(time.time() - t0, 1)))
        if r:
            f = K.valeurs_depuis_modele({v for v in r if v < (1 << (n - 1))}, n)
            meilleur = f
            hi = max(int(round(max(mesurer(f, n)) * 2 ** (n - 2))), 0)
            if hi > mid:
                hi = mid
        elif r is False:
            lo = mid + 1
        else:
            break
    return lo, meilleur, journal


if __name__ == "__main__":
    n = int(sys.argv[1])
    solveur = sys.argv[2] if len(sys.argv) > 2 else "cadical"
    t0 = time.time()
    k, f, journal = plus_petite_influence_max(n, solveur)
    print(f"arité {n} ({solveur}) : plus petite influence maximale uniforme = {k}/2^{n-2} = {k / 2 ** (n - 2):.4f}")
    print("   journal (K, verdict, s) :", journal)
    if f is not None:
        ok = K.est_symetrie(f, n)
        infl = mesurer(f, n)
        print(f"   témoin recontrôlé : {ok} ; influences uniformes : {[round(v, 4) for v in infl]}")
        print(f"   unate : {K.est_unate(f, n)} ; Shapley : {[str(v) for v in K.influences(f, n)]}")
        print(f"   points de valeur 1 (coordonnée 1 à gauche) : {' '.join(K.table(f, n))}")
    print(f"   durée totale {time.time() - t0:.0f} s", flush=True)
