"""Seconde implantation, volontairement naïve, pour contrôler couts.py.

Tables quelconques (pas de normalisation), aucun groupe de symétrie.
Une porte applique l'une des 16 fonctions binaires à deux fils (éventuellement
le même fil, éventuellement une constante). États = ensembles de tables
calculées par les portes ; on ne garde une porte que si elle crée une table
nouvelle. Donne |E_j| pour j <= jmax (coûts exacts jusqu'à jmax).
Usage : python3 naif.py n jmax
"""
import sys
import time


def main(n, jmax):
    N = 1 << n
    F = (1 << N) - 1
    X = []
    for i in range(n):
        t = 0
        for x in range(N):
            if (x >> i) & 1:
                t |= 1 << x
        X.append(t)
    base = [0, F] + X

    def porte(op, u, v):
        # op = table de verite 4 bits : bit (2*a+b) = op(a,b)
        r = 0
        nu, nv = u ^ F, v ^ F
        if op & 1:
            r |= nu & nv
        if op & 2:
            r |= nu & v
        if op & 4:
            r |= u & nv
        if op & 8:
            r |= u & v
        return r

    vu = set(base)
    taille = {0: len(vu)}
    niveau = {frozenset()}
    for l in range(jmax):
        t0 = time.time()
        suivant = set()
        stocker = l < jmax - 1
        for etat in niveau:
            fils = base + list(etat)
            present = set(fils)
            L = len(fils)
            for i in range(L):
                for j in range(i, L):
                    u, v = fils[i], fils[j]
                    for op in range(16):
                        g = porte(op, u, v)
                        if g in present:
                            continue
                        vu.add(g)
                        if stocker:
                            suivant.add(etat | {g})
        taille[l + 1] = len(vu)
        print(f"  naif n={n} j={l+1}: |E_j|={len(vu)} etats={len(suivant)} {time.time()-t0:.1f}s",
              flush=True)
        niveau = suivant
        if len(vu) == 1 << N:
            break
    return taille


if __name__ == '__main__':
    print(main(int(sys.argv[1]), int(sys.argv[2])))
