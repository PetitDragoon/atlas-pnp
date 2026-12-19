"""Exemple limite · symétrie sans affectation fixante de taille <= t (CYC-0082, explorateur B).
Codage propre à ce cycle : pour chaque sous-cube de codimension t, la fonction n'y est pas constante.
Témoin recontrôlé par noyau.est_symetrie et par mesures.fixation_min ; influences recalculées.
    python3 -B fixation.py 9 4
"""
import itertools, sys
import noyau as N, extremes as E, mesures as M


def instance(n, t):
    e = E.Enc(n)
    for S in itertools.combinations(range(n), t):
        m = sum(1 << i for i in S)
        for vals in range(1 << t):
            v = sum(((vals >> k) & 1) << i for k, i in enumerate(S))
            pts = [x for x in range(1 << n) if x & m == v]
            lits = [E.L(x, n) for x in pts]
            e.ajoute(lits)                          # pas constante 0
            e.ajoute([E.neg(l) for l in lits])      # pas constante 1
    return e


if __name__ == "__main__":
    n, t = int(sys.argv[1]), int(sys.argv[2])
    st, tab, tr, nc = E.resout_cegar(n, instance(n, t))
    print(f"arité {n}, sans affectation fixante de taille <= {t} : {st} ({tr} tours)")
    if tab:
        print(E.rapport(tab, n, "   témoin :"))
        print(f"   plus petite affectation fixante recalculée : {M.fixation_min(tab, n)} ; symétrique (ne dépend que du poids) : "
              f"{all(len(set(tab[x] for x in range(1 << n) if bin(x).count('1') == k)) == 1 for k in range(n + 1))}")
