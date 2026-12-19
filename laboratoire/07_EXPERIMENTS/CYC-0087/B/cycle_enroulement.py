# CYC-0087, explorateur B : D_cyc(L) = degré NS de P(C_L) U {W(C_L)} (cycle impair d'enroulement nul),
# W = somme sur les arcs de rho(a,b) = s(a,b) - s(b,a). Primal, F_p, p grand.
import sys
from colonne import ns_degre
P = 1000003
def W_cycle(L):
    poly = {}
    for i in range(L):
        a, b = i, (i+1) % L
        for c in range(3):
            for (u, cu, v, cv, sg) in ((a, c, b, (c+1) % 3, 1), (b, c, a, (c+1) % 3, -1)):
                m = frozenset([(u, cu), (v, cv)])
                poly[m] = poly.get(m, 0) + sg
    return {m: c % P for m, c in poly.items() if c % P}
if __name__ == '__main__':
    dmax = int(sys.argv[2])
    for L in range(3, int(sys.argv[1])+1, 2):
        d = ns_degre(L, [(i, (i+1) % L) for i in range(L)], [W_cycle(L)], dmax)
        print(f"L={L} : D_cyc = {d if d else '> %d' % dmax}", flush=True)
