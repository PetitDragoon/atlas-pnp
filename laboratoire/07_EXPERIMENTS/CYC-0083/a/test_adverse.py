"""Tests adverses : (1) sans les cinq matrices, la CNF doit être satisfiable (la contradiction vient
bien d'elles) ; (2) sans la matrice de parité, idem ? (3) à n = 7, les lemmes 1 à 3 seuls sont
satisfiables par la majorité ; (4) la majorité satisfait toutes les clauses sauf celles qui tuent."""
import sys, subprocess, tempfile, os
sys.argv = ['x']
exec(open('preuve_uniforme.py').read().split('if __name__')[0])
def sat(nv, clauses):
    with tempfile.NamedTemporaryFile('w', suffix='.cnf', delete=False) as f:
        f.write(f"p cnf {nv} {len(clauses)}\n")
        for c in clauses: f.write(" ".join(map(str, c)) + " 0\n")
    r = subprocess.run(["cadical", "-q", f.name], capture_output=True, text=True); os.unlink(f.name)
    return {10: 'SAT', 20: 'UNSAT'}.get(r.returncode, r.returncode)
for n in (11, 13, 25, 29):
    Z = Zn(n)
    tout = toutes_matrices(n)
    cinq = set(matrices_cinq(Z).values())
    sans = [w for w in tout if w not in cinq]
    nv, cl, _ = cnf_de(n, sans)
    # la majorité viole-t-elle une des clauses gardées ? (elle ne devrait violer que des clauses « tueuses »)
    viol = []
    for w in tout:
        rows = rows_of(Z, w)
        if not any(bin(r).count('1') > Z.m for r in rows): viol.append(w)
    print(f"n={n} : sans les cinq matrices -> {sat(nv, cl)} ; matrices violées par MAJ : {len(viol)}, "
          f"dont parmi les cinq : {sum(1 for w in viol if w in cinq)} ; parmi les autres : {[w for w in viol if w not in cinq]}")
