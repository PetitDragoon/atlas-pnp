"""CYC-0089, explorateur B : petits cas, calcul exact.

Pour chaque (r, Q, R) :
  |B'|        etiquettes a diagonale imposee (L1)
  L2          plus grand U sans arc dans aucun sens (hypothese de L2)
  L2'         plus grand U induit acyclique (MAIS, hypothese de L2')
  pot         borne de potentiel  D * Pr[Z'-Z >= R]  (theoreme B1)
  sym         meilleure matrice V0 f(W0) : D - max poids d'un ensemble d'accord J
  multi       meilleure matrice V0 g(Pi_1..Pi_Q), g multilineaire de degre <= R-1
  verif       rang exact sur Q de I - M (Fraction) pour la matrice 'multi' construite,
              et controle d'admissibilite par enumeration
Certificat d'optimalite : si L2' = multi, alors c(r,Q,R) = cette valeur (sur tout
corps de caracteristique differente de 2 pour la construction ; la borne
inferieure vaut sur tout corps).
"""
import sys
import time
from fractions import Fraction
from itertools import combinations
from commun import (etiquettes, graphe, mais_exact, independant_exact, est_acyclique,
                    pr_potentiel, meilleur_J_symetrique, rang_fractions, dist)


def poids_S(r, Q):
    return [(r * (r - 1) // 2) ** bin(S).count("1") * (r * (r + 1) // 2) ** (Q - bin(S).count("1"))
            for S in range(1 << Q)]


def meilleur_multilineaire(r, Q, R):
    """Recherche exhaustive (separation-evaluation) de la famille J de parties S
    sur laquelle un polynome multilineaire de degre <= R-1 vaut (-1)^|S|."""
    monos = [T for T in range(1 << Q) if bin(T).count("1") <= R - 1]
    w = poids_S(r, Q)
    ordre = sorted(range(1 << Q), key=lambda S: -w[S])
    best = [0, []]

    def reduit(base, ligne):
        # base : liste de (pivot, ligne) en forme echelonnee
        ligne = ligne[:]
        for piv, bl in base:
            if ligne[piv] != 0:
                f = ligne[piv] / bl[piv]
                ligne = [x - f * y for x, y in zip(ligne, bl)]
        return ligne

    def rec(i, base, poids, J):
        if poids > best[0]:
            best[0], best[1] = poids, J[:]
        if i == len(ordre):
            return
        if poids + sum(w[S] for S in ordre[i:]) <= best[0]:
            return
        S = ordre[i]
        ligne = [Fraction(1 if (T & S) == T else 0) for T in monos] + [Fraction((-1) ** bin(S).count("1"))]
        lr = reduit(base, ligne)
        nz = [k for k in range(len(monos)) if lr[k] != 0]
        if nz:
            rec(i + 1, base + [(nz[0], lr)], poids + w[S], J + [S])
        elif lr[-1] == 0:
            rec(i + 1, base, poids + w[S], J + [S])
        rec(i + 1, base, poids, J)

    rec(0, [], 0, [])
    # resoudre pour les coefficients
    J = best[1]
    n = len(monos)
    rows = [[Fraction(1 if (T & S) == T else 0) for T in monos] + [Fraction((-1) ** bin(S).count("1"))] for S in J]
    # elimination de Gauss-Jordan
    piv_cols = []
    rk = 0
    for col in range(n):
        p = next((i for i in range(rk, len(rows)) if rows[i][col] != 0), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        pv = rows[rk][col]
        rows[rk] = [x / pv for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][col] != 0:
                f = rows[i][col]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        piv_cols.append(col)
        rk += 1
    coef = {T: Fraction(0) for T in monos}
    for i, col in enumerate(piv_cols):
        coef[monos[col]] = rows[i][-1]
    return best[0], J, coef


def construire_M(r, Q, coef, lab):
    """M = V0 * sum_T coef_T prod_{s in T} (I - Pi_s)/2, en dictionnaire creux."""
    idx = {u: i for i, u in enumerate(lab)}

    def pi(u, Tp):
        a, d = list(u[0]), list(u[1])
        for s in range(Q):
            if Tp >> s & 1:
                a[s], d[s] = d[s], a[s]
        return (tuple(a), tuple(d))

    M = []
    for u in lab:
        x = (u[1], u[0])  # V0 u
        row = {}
        for T, c in coef.items():
            if c == 0:
                continue
            k = bin(T).count("1")
            sub = T
            while True:
                y = pi(x, sub)
                val = c * Fraction((-1) ** bin(sub).count("1"), 2 ** k)
                row[idx[y]] = row.get(idx[y], 0) + val
                if sub == 0:
                    break
                sub = (sub - 1) & T
        M.append({j: v for j, v in row.items() if v != 0})
    return M


def main():
    cas = [(2, 1, 1), (2, 2, 1), (2, 2, 2), (2, 3, 1), (2, 3, 2), (2, 3, 3),
           (3, 1, 1), (3, 2, 1), (3, 2, 2), (4, 1, 1), (2, 4, 3), (2, 4, 4), (2, 4, 2), (3, 3, 3)]
    if len(sys.argv) > 1:
        cas = [tuple(map(int, a.split(","))) for a in sys.argv[1:]]
    print("r Q R |  D  |B'| L2  L2'(MAIS) exact? | pot  | sym  | multi | rang(I-M) verifie | admissible | statut")
    for r, Q, R in cas:
        t0 = time.time()
        lab = etiquettes(r, Q)
        D = len(lab)
        Bp, succ = graphe(lab, R)
        nB = len(Bp)
        if nB <= 90:
            l2, ex2 = independant_exact(succ, 3_000_000)
            l2p, Sset, ex = mais_exact(succ, 3_000_000)
            assert est_acyclique(Sset, succ)
        else:
            l2, ex2, l2p, ex = None, False, None, False
        pot = D * pr_potentiel(r, Q, R)
        sym, Jsym = meilleur_J_symetrique(r, Q, R)
        verif, adm = None, None
        if Q <= 4:
            poids, Jm, coef = meilleur_multilineaire(r, Q, R)
            multi = D - poids
            if D <= 256:
                M = construire_M(r, Q, coef, lab)
                adm = all(dist(lab[i][1], lab[j][0]) <= R - 1 for i, row in enumerate(M) for j in row)
                rows = []
                for i in range(D):
                    ligne = [Fraction(0)] * D
                    for j, v in M[i].items():
                        ligne[j] -= v
                    ligne[i] += 1
                    rows.append(ligne)
                verif = rang_fractions(rows)
        else:
            multi = None
        statut = ""
        if l2p is not None and ex and multi is not None and l2p == multi:
            statut = "c = %d CERTIFIE" % multi
        elif l2p is not None and ex and multi is not None:
            statut = "%d <= c <= %d" % (l2p, multi)
        print(f"{r} {Q} {R} | {D:4d} {nB:4d} {l2} {l2p} {ex} | {float(pot):7.2f} | {sym} | {multi} | {verif} | {adm} | {statut}  ({time.time()-t0:.1f}s)")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
