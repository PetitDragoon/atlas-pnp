# CYC-0087, explorateur B : degré minimal d'une fonction Phi des états de colonne
# (couleur de z fixée à 0), NON NULLE sur chaque état, telle que Phi(s) = -Phi(t)
# pour tout couple compatible (s, t). Phi = signe de bipartition, composante par
# composante, multiplié par une constante non nulle par composante.
# Phi est un polynôme multilinéaire en les indicatrices des couleurs de la colonne.
import sys, itertools
from fractions import Fraction
from etats import analyse
from degre_Y import monomes, evalue

def rang_et_base_noyau(vecs, ncol):
    # vecs : liste de vecteurs (listes de Fraction) ; renvoie la forme échelonnée réduite
    rows = [list(v) for v in vecs]; piv = []; R = 0
    for c in range(ncol):
        p = next((i for i in range(R, len(rows)) if rows[i][c] != 0), None)
        if p is None: continue
        rows[R], rows[p] = rows[p], rows[R]
        f = rows[R][c]; rows[R] = [x/f for x in rows[R]]
        for i in range(len(rows)):
            if i != R and rows[i][c] != 0:
                g = rows[i][c]; rows[i] = [a - g*b for a, b in zip(rows[i], rows[R])]
        piv.append(c); R += 1
    return rows[:R], piv

def principal():
  for r in range(1, int(sys.argv[1])+1):
    S, adj, col, bip, nc = analyse(r)
    # composantes et signes
    comp = {}; cid = 0
    for s0 in S:
        if s0 in comp: continue
        stack = [s0]; comp[s0] = cid
        while stack:
            s = stack.pop()
            for t in adj[s]:
                if t not in comp: comp[t] = cid; stack.append(t)
        cid += 1
    sign = {s: (1 if col[s] == 0 else -1) for s in S}
    # l'espace des solutions est engendré par les chi_C = sign * [s dans C] ;
    # Phi = somme c_C chi_C est de degré <= d ssi elle est dans l'image des monômes de degré <= d.
    for d in range(0, r+2):
        M = monomes(r, d)
        # matrice états x monômes ; on cherche les combinaisons des chi_C dans l'image.
        # On résout : sum_C c_C chi_C - sum_j a_j m_j = 0, inconnues (c_C, a_j).
        ncol = cid + len(M)
        vecs = []
        for s in S:
            v = [Fraction(0)]*ncol
            v[comp[s]] = Fraction(sign[s])
            for j, m in enumerate(M):
                if evalue(m, s): v[cid + j] = Fraction(-1)
            vecs.append(v)
        rows, piv = rang_et_base_noyau(vecs, ncol)
        libres = [c for c in range(ncol) if c not in piv]
        # noyau : pour chaque variable libre, un vecteur ; regarder quelles c_C peuvent être non nulles
        base = []
        for f in libres:
            x = [Fraction(0)]*ncol; x[f] = Fraction(1)
            for row, c in zip(rows, piv):
                x[c] = -sum(row[j]*x[j] for j in libres)
            base.append(x[:cid])
        couvertes = [any(b[C] != 0 for b in base) for C in range(cid)]
        if all(couvertes):
            # exemple : combinaison générique
            import random
            random.seed(1)
            coef = [random.randint(1, 97) for _ in base]
            cC = [sum(a*b[C] for a, b in zip(coef, base)) for C in range(cid)]
            print(f"r={r} : {cid} composante(s) ; degré minimal de Phi = {d} (z fixé, donc {d+1} avec x_z) ; "
                  f"constantes par composante d'une solution générique non nulles : {all(c != 0 for c in cC)}")
            break
    else:
        print(f"r={r} : aucun degré <= r+1 ne convient")

if __name__ == '__main__':
    principal()
