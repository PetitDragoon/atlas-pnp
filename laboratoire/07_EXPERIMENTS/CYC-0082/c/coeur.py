"""Absence de symétrie cyclique d'arité m : CEGAR (cegar.py) jusqu'à l'insatisfiabilité, puis recontrôle
sans solveur externe : les matrices retenues sont rejouées depuis leurs colonnes (lignes recalculées),
et l'insatisfiabilité de leurs clauses (orbites de rotation + pliage) est vérifiée par un petit DPLL Python.

    python3 -B coeur.py M
"""
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import A
import cegar as G


def dpll_insat(clauses):
    """Vrai si l'ensemble de clauses (listes d'entiers non nuls) est insatisfiable. Propagation unitaire + branchement."""
    clauses = [list(c) for c in clauses]
    def prop(cl, aff):
        cl = list(cl)
        while True:
            unit = None; nouv = []
            for c in cl:
                if any(aff.get(abs(l)) == (l > 0) for l in c): continue
                r = [l for l in c if abs(l) not in aff]
                if not r: return None
                if len(r) == 1 and unit is None: unit = r[0]
                nouv.append(r)
            cl = nouv
            if unit is None: return cl
            aff[abs(unit)] = unit > 0
    def rec(cl, aff):
        cl = prop(cl, aff)
        if cl is None: return True          # contradiction
        if not cl: return False             # modèle trouvé
        from collections import Counter
        v = Counter(abs(l) for c in cl for l in c).most_common(1)[0][0]
        for b in (True, False):
            a2 = dict(aff); a2[v] = b
            if not rec(cl, a2): return False
        return True
    return rec(clauses, {})


def collecte(m, graine=0, solveur="cadical"):
    rnd = random.Random(graine)
    C = G.Codage(m, G.groupe(m, "cyclique"))
    mats = []
    for _ in range(3000): mats.append([rnd.randrange(6) for _ in range(m)])
    while True:
        cl = [c for c in (C.clause(G.lignes_cols(cols, m)) for cols in mats) if c is not None]
        s = G.resoudre(C.nv, cl, solveur)
        if s is None: return mats, C
        f = C.table(s); tr = []
        for _ in range(8):
            cols = G.matrice_violee(f, m, solveur, tr)
            if cols is None: break
            tr.append(cols); mats.append(cols)
        if not tr: return None, C


if __name__ == "__main__":
    m = int(sys.argv[1]); t0 = time.time()
    mats, C = collecte(m)
    if mats is None:
        print(f"m = {m} : une symétrie cyclique existe"); sys.exit()
    # recontrôle : lignes recalculées à la main depuis les mots de A
    cl = []
    for cols in mats:
        rows = [sum(int("00111 01011 01100 01101 10001 10010".split()[k][j]) << i for i, k in enumerate(cols)) for j in range(5)]
        c = C.clause(rows)
        if c is not None: cl.append(c)
    t1 = time.time(); ok = dpll_insat(cl)
    print(f"m = {m} : aucune symétrie cyclique (CEGAR, {time.time() - t0:.0f} s) ; {len(cl)} clauses, {C.nv} variables ; "
          f"insatisfiabilité recontrôlée par DPLL Python : {ok} ({time.time() - t1:.0f} s)")
