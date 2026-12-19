"""Reconnaissance du cas nº 16 d'arité 5 (Austrin, Håstad, Martinsson) : polymorphismes pliés et
idempotents de (A, OU_5), A = {00111, 01011, 01100, 01101, 10001, 10010}, et taille de leurs
affectations fixantes. Recherche complète par le petit solveur de r_nae4.py.

    python3 -B laboratoire/07_EXPERIMENTS/promesses/cas16.py 7 4      # arité 7, fixation > 4 ?
"""
import itertools, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r_nae4 as P

A = [tuple(int(c) for c in w) for w in ("00111", "01011", "01100", "01101", "10001", "10010")]


def litteral(p, n):
    """Variable et valeur exigée pour « f(p) = 1 », après pliage sur le premier bit. None si constante vraie, False si constante fausse."""
    plein = (1 << n) - 1
    if p == 0: return False
    if p == plein: return None
    return (p, 1) if not p & 1 else (plein ^ p, 0)


def clauses_polymorphisme(n):
    cl = set()
    for lignes in itertools.product(A, repeat=n):
        cols = {sum(lignes[i][j] << i for i in range(n)) for j in range(5)}
        lits = [litteral(p, n) for p in cols]
        if None in lits: continue
        c = frozenset(l for l in lits if l is not False)
        if not any((v, 1 - b) in c for v, b in c): cl.add(c)
    return [list(c) for c in cl]


def clauses_sans_fixation(n, t):
    N = 1 << n; res = []
    for S in itertools.combinations(range(n), t):
        m = sum(1 << i for i in S)
        for vals in itertools.product((0, 1), repeat=t):
            v = sum(b << i for i, b in zip(S, vals)); pts = [p for p in range(N) if p & m == v]
            for cible in (1, 0):                       # pas tous égaux à cible
                lits = []
                constante = False
                for p in pts:
                    l = litteral(p, n)
                    if l is None: vrai = 1
                    elif l is False: vrai = 0
                    else: vrai = None
                    if vrai is None: lits.append((l[0], l[1] if cible == 0 else 1 - l[1]))
                    elif vrai != cible: constante = True
                if not constante: res.append(lits)
    return res


def valeur(sol, p, n):
    l = litteral(p, n)
    if l is None: return 1
    if l is False: return 0
    return int(sol[l[0]] == l[1])


if __name__ == "__main__":
    n, t = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
    base = clauses_polymorphisme(n); t1 = time.time()
    s = P.resoudre(1 << n, base + clauses_sans_fixation(n, t), combien=1)
    print(f"arité {n} : {len(base)} clauses de préservation ({t1 - t0:.0f} s) ; polymorphisme sans affectation fixante de taille ≤ {t} : {'TÉMOIN' if s else 'aucun'} ({time.time() - t1:.0f} s)", flush=True)
    if s:
        par_poids = {}
        for p in range(1 << n): par_poids.setdefault(bin(p).count("1"), set()).add(valeur(s[0], p, n))
        print("   symétrique :", all(len(v) == 1 for v in par_poids.values()), "· valeurs par poids :", {k: sorted(v) for k, v in sorted(par_poids.items())})
