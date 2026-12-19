"""CYC-0089, explorateur B : borne superieure par partition en cliques bidirigees.

Si les etiquettes de B' se partagent en k parties C_1..C_k telles que, dans chaque
partie, tout couple ordonne (u, w), u != w, soit un arc (dist(d_u, a_w) <= R-1),
alors la matrice I - M = somme des blocs "tout a 1" a le rang k : M[u,w] = -1 pour
u != w dans la meme partie (admissible), M[u,u] = 0, et les etiquettes hors B' ont
M[u,u] = 1.  Donc c(r,Q,R) <= k.  Le programme cherche la plus petite partition
(separation-evaluation) et VERIFIE le rang exact de la matrice obtenue.
Usage : python3 couverture_cliques.py r Q R [X=all|K-liste]
"""
import sys
from fractions import Fraction
from commun import etiquettes, graphe, rang_fractions, dist, mais_exact


def partition_min(n, bi, borne_inf, limite=2_000_000):
    """Coloration du complementaire de bi : plus petit nombre de cliques."""
    best = [n + 1, None]
    noeuds = [0]
    ordre = sorted(range(n), key=lambda i: bin(bi[i]).count("1"))

    def rec(k, parts, membres):
        noeuds[0] += 1
        if noeuds[0] > limite:
            return
        if len(parts) >= best[0]:
            return
        if k == n:
            best[0], best[1] = len(parts), [p[:] for p in membres]
            return
        v = ordre[k]
        for idx in range(len(parts)):
            if parts[idx] & ~bi[v] == 0:
                parts[idx] |= 1 << v
                membres[idx].append(v)
                rec(k + 1, parts, membres)
                membres[idx].pop()
                parts[idx] &= ~(1 << v)
                if best[0] <= borne_inf:
                    return
        if len(parts) + 1 < best[0]:
            parts.append(1 << v)
            membres.append([v])
            rec(k + 1, parts, membres)
            parts.pop()
            membres.pop()

    rec(0, [], [])
    return best[0], best[1], noeuds[0] <= limite


def main():
    r, Q, R = map(int, sys.argv[1:4])
    lab = etiquettes(r, Q)
    Bp, succ = graphe(lab, R)
    n = len(Bp)
    bi = [0] * n
    for i in range(n):
        for j in range(n):
            if (succ[i] >> j & 1) and (succ[j] >> i & 1):
                bi[i] |= 1 << j
    mais, _, ex = mais_exact(succ)
    k, parts, exact = partition_min(n, bi, mais)
    print(f"r={r} Q={Q} R={R} |B'|={n}  MAIS={mais} (exact={ex})  partition en cliques : {k} (exhaustive={exact})")
    # verification du rang exact sur toute la matrice D x D
    D = len(lab)
    pos = {Bp[i]: i for i in range(n)}
    part_de = {}
    for p, P in enumerate(parts):
        for v in P:
            part_de[Bp[v]] = p
    rows = []
    adm = True
    for i in range(D):
        ligne = [Fraction(0)] * D
        if i not in pos:
            rows.append(ligne)  # M[i,i] = 1 : ligne nulle
            continue
        for j in range(D):
            if j in pos and part_de[j] == part_de[i]:
                ligne[j] = Fraction(1)
                if j != i and dist(lab[i][1], lab[j][0]) > R - 1:
                    adm = False
        rows.append(ligne)
    print("  rang exact de I - M :", rang_fractions(rows), " admissible :", adm)
    if k == mais:
        print(f"  CERTIFICAT : c({r},{Q},{R}) = {k}")
    for P in parts:
        print("   partie :", [("".join(map(str, lab[Bp[v]][0])), "".join(map(str, lab[Bp[v]][1]))) for v in P])


if __name__ == "__main__":
    main()
