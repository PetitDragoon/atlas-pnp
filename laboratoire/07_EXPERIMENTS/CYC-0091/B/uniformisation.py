# CYC-0091, explorateur B : lemme L2. La diagonale N -> G_{N+1,N} définie au premier ordre
# par une seule taille N, dans la structure à deux sortes
#   M_N = ( A = Z/(2N+3), s : successeur cyclique ;  B = {0,...,N}, t : successeur partiel,
#           constantes 0_B et top_B = N ;  un point z )
# Sommets : A x B  ∪ {z}.  Formules (sans quantificateur) :
#   voisins_cycle(v, w)  :=  w = s(v)  ∨  v = s(w)
#   E((v,i),(w,j))       :=  voisins_cycle(v,w) ∧ [ (i = 0_B ∧ j = 0_B) ∨ j = t(i) ∨ i = t(j) ]
#   E(z,(v,i))           :=  i = top_B
# Le programme évalue ces formules dans M_N et compare l'ensemble d'arêtes obtenu à celui de
# G_{N+1,N} construit selon l'énoncé, pour N = 1..6 (égalité exacte, sommets identifiés).
# Usage : python3 -B uniformisation.py Nmax
import sys


def enonce(k, r):
    n = 2 * k + 1
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset([(v, 0), (w, 0)]))
        for i in range(r):
            E.add(frozenset([(v, i), (w, i + 1)]))
            E.add(frozenset([(w, i), (v, i + 1)]))
        E.add(frozenset(['z', (v, r)]))
    return E


def formules(N):
    A = range(2 * N + 3)
    B = range(N + 1)
    s = lambda v: (v + 1) % (2 * N + 3)
    t = lambda i: i + 1 if i < N else None   # successeur partiel (non défini en top)
    zero, top = 0, N
    vc = lambda v, w: w == s(v) or v == s(w)
    V = [(v, i) for v in A for i in B]
    E = set()
    for x in V:
        for y in V:
            (v, i), (w, j) = x, y
            if x != y and vc(v, w) and ((i == zero and j == zero) or j == t(i) or i == t(j)):
                E.add(frozenset([x, y]))
        if x[1] == top:
            E.add(frozenset(['z', x]))
    return E


if __name__ == '__main__':
    Nmax = int(sys.argv[1])
    for N in range(1, Nmax + 1):
        a, b = formules(N), enonce(N + 1, N)
        assert a == b, N
        print(f"N = {N} : formules = énoncé pour G_{{{N + 1},{N}}} ({len(a)} arêtes, attendu (2k+1)(2r+2) = {(2 * N + 3) * (2 * N + 2)})")
