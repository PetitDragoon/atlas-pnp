"""R2 · recompte indépendant des symétries pliées et idempotentes du cas nº 16 (arités 3, 4, 5),
des symétries unates, et de l'arité où la majorité cesse d'être une symétrie.

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0082/c/recompte.py
"""
import itertools, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import *


def ensembles_de_lignes(n):
    """Ensembles de lignes distincts des 6^n matrices, réduits aux minimaux pour l'inclusion."""
    S = set()
    for cols in itertools.product(A, repeat=n):
        S.add(frozenset(lignes_de(cols, n)))
    S = sorted(S, key=len)
    mini = []
    for s in S:
        if not any(t <= s for t in mini): mini.append(s)
    return mini


def toutes_les_symetries(n):
    """Énumère les fonctions pliées avec f(0) = 0 (donc idempotentes) et garde les symétries."""
    plein = (1 << n) - 1
    libres = [x for x in range(1, 1 << n) if not x & 1]  # représentants : bit 0 nul
    C = ensembles_de_lignes(n)
    sol = []
    for bits in itertools.product((0, 1), repeat=len(libres)):
        f = [0] * (1 << n)
        for x, b in zip(libres, bits):
            f[x] = b; f[plein ^ x] = 1 - b
        f[plein] = 1
        if all(any(f[r] for r in c) for c in C): sol.append(f)
    return sol, len(C)


def majorite_est_symetrie(n):
    """Majorité stricte d'arité n impaire : échec ssi il existe des effectifs (n_a, ..., n_g) de somme n
    tels que toutes les lignes aient au plus (n-1)/2 uns. Recherche exhaustive des effectifs."""
    for eff in itertools.product(range(n + 1), repeat=5):
        s = sum(eff)
        if s > n: continue
        e = eff + (n - s,)
        lignes = [sum(e[k] * A[k][j] for k in range(6)) for j in range(5)]
        if max(lignes) <= (n - 1) // 2:
            return False, dict(zip(A_MOTS, e)), lignes
    return True, None, None


if __name__ == "__main__":
    for n in (3, 4, 5):
        t0 = time.time()
        sol, nc = toutes_les_symetries(n)
        nu = sum(unate(f, n) for f in sol)
        # contrôle croisé par l'énumération directe des matrices (arités 3 et 4 : toutes ; 5 : toutes aussi)
        ok = all(est_symetrie_rapide(f, n)[0] and pliee(f, n) and idempotente(f, n) for f in sol)
        print(f"arité {n} : {nc} ensembles de lignes minimaux ; symétries pliées et idempotentes : {len(sol)} ; "
              f"unates : {nu} ; recontrôle direct : {ok} ({time.time() - t0:.1f} s)", flush=True)
        if n == 5:
            nonu = [f for f in sol if not unate(f, n)]
            f = nonu[0]
            print("   exemple non unate (table de vérité, x = 0..31) :", "".join(map(str, f)),
                  "· sens par coordonnée :", [sens(f, n, i) for i in range(n)])
            from collections import Counter
            print("   nombre de coordonnées non monotones parmi les non unates :",
                  dict(Counter(sum(sens(f, n, i) is None for i in range(n)) for f in nonu)))
    for n in range(3, 16, 2):
        ok, e, l = majorite_est_symetrie(n)
        print(f"majorité d'arité {n} : {'symétrie' if ok else 'pas une symétrie'}" + ("" if ok else f" · effectifs {e}, poids des lignes {l}"))
