"""CYC-0089, explorateur B : borne inferieure par blocs triangulaires avec un
pentagone.

Lemme (L2'' de l'explorateur B) : si des blocs disjoints V_1, ..., V_k de B' sont
ordonnes sans arc d'un bloc vers un bloc posterieur, alors
rang(I - M) >= somme des minrangs des sous-graphes induits G[V_i]
(une matrice triangulaire par blocs a un rang au moins egal a la somme des rangs
de ses blocs diagonaux).  Un pentagone non oriente induit (5 sommets, les 5 aretes
du cycle dans les deux sens, aucun autre arc) a un minrang 3 sur tout corps, contre
2 pour son plus grand sous-ensemble acyclique.
Le programme cherche : MAIS du graphe ou un pentagone est contracte en un sommet
force, + 2.
Usage : python3 borne_c5.py r Q R
"""
import sys
from itertools import combinations
from commun import etiquettes, graphe, mais_exact


def main():
    r, Q, R = map(int, sys.argv[1:4])
    lab = etiquettes(r, Q)
    Bp, succ = graphe(lab, R)
    n = len(Bp)
    arc = lambda i, j: bool(succ[i] >> j & 1)
    bi = [[arc(i, j) and arc(j, i) for j in range(n)] for i in range(n)]
    base, _, _ = mais_exact(succ)
    print(f"r={r} Q={Q} R={R} |B'|={n} MAIS={base}")
    best = base
    vus = set()
    nb = 0
    # pentagones induits : cycles 0-1-2-3-4-0 bidirectionnels, aucun autre arc
    for v0 in range(n):
        for v1 in range(v0 + 1, n):
            if not bi[v0][v1]:
                continue
            for v2 in range(v0 + 1, n):
                if v2 == v1 or not bi[v1][v2] or arc(v0, v2) or arc(v2, v0):
                    continue
                for v3 in range(v0 + 1, n):
                    if v3 in (v1, v2) or not bi[v2][v3] or arc(v1, v3) or arc(v3, v1) or arc(v0, v3) or arc(v3, v0):
                        continue
                    for v4 in range(v0 + 1, n):
                        if v4 in (v1, v2, v3) or not bi[v3][v4] or not bi[v4][v0]:
                            continue
                        if arc(v1, v4) or arc(v4, v1) or arc(v2, v4) or arc(v4, v2):
                            continue
                        Z = frozenset((v0, v1, v2, v3, v4))
                        if Z in vus:
                            continue
                        vus.add(Z)
                        nb += 1
                        # contraction
                        reste = [i for i in range(n) if i not in Z]
                        pos = {v: k for k, v in enumerate(reste)}
                        z = len(reste)
                        s2 = []
                        for i in reste:
                            m = 0
                            for j in reste:
                                if arc(i, j):
                                    m |= 1 << pos[j]
                            if any(arc(i, w) for w in Z):
                                m |= 1 << z
                            s2.append(m)
                        mz = 0
                        for j in reste:
                            if any(arc(w, j) for w in Z):
                                mz |= 1 << pos[j]
                        s2.append(mz)
                        # forcer z : retirer les sommets en 2-cycle avec z n'est pas suffisant ;
                        # on calcule MAIS avec poids enorme sur z via duplication : simple
                        # astuce -> on retire z et on impose l'acyclicite avec z dans la recherche
                        taille, S, ex = mais_force(s2, z)
                        if taille - 1 + 3 > best:
                            best = taille - 1 + 3
                            print("  pentagone", [(''.join(map(str, lab[Bp[v]][0])), ''.join(map(str, lab[Bp[v]][1]))) for v in (v0, v1, v2, v3, v4)],
                                  "-> borne", best, "(exact" if ex else "(partiel", ")")
                            sys.stdout.flush()
    print(f"pentagones induits examines : {nb} ; meilleure borne inferieure : {best}")


def mais_force(succ, z):
    """MAIS contenant obligatoirement z."""
    n = len(succ)
    # on donne a z la priorite en le placant dans S des le depart
    from commun import _acyclique_avec
    S0 = 1 << z
    cands = 0
    for i in range(n):
        if i != z and _acyclique_avec(S0, i, succ):
            cands |= 1 << i
    # sous-graphe sur cands + z, recherche via mais_exact sur un graphe ou z est
    # remplace par une contrainte : simple separation-evaluation dediee
    best = [1, S0]

    def rec(S, taille, cands):
        if taille > best[0]:
            best[0], best[1] = taille, S
        if taille + bin(cands).count("1") <= best[0]:
            return
        if not cands:
            return
        b = cands & -cands
        v = b.bit_length() - 1
        S2 = S | b
        c2 = cands & ~b
        nc = 0
        c = c2
        while c:
            bb = c & -c
            i = bb.bit_length() - 1
            c ^= bb
            if _acyclique_avec(S2, i, succ):
                nc |= bb
        rec(S2, taille + 1, nc)
        rec(S, taille, cands & ~b)

    rec(S0, 1, cands)
    return best[0], best[1], True


if __name__ == "__main__":
    main()
