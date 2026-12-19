# Relance : python3 -I -B e4_circuit_H.py > sortie_e4.txt
# E4 : circuit explicite de H à portes binaires (+) et (x), vérifié
#  (a) symboliquement dans le semi-anneau libre commutatif idempotent B[X] (polynômes = ensembles
#      de monômes), n = 1..7 : l'égalité y entraîne l'identité dans tout semi-anneau commutatif idempotent ;
#  (b) numériquement dans les six témoins, n = 1..4 : tous les points si |S|^{2n} <= 300 000,
#      sinon 20 000 points tirés (graine 4).
# Circuit (récurrence « dernier rang où a et b diffèrent ») :
#   s_k = Z_{k,0} + Z_{k,1},  T_k = s_k s_k,  F_k = Z_{k,0} Z_{k,1}
#   A_1 = T_1, D_1 = F_1 ;  D_{k+1} = D_k T_{k+1} + A_k F_{k+1} ;  A_{k+1} = A_k T_{k+1} ;  H = D_n.
# (D_k T_{k+1} contient D_k E_{k+1} et D_k F_{k+1} <= A_k F_{k+1}, d'où l'égalité avec la récurrence
#  D_{k+1} = D_k E_{k+1} + A_k F_{k+1}, E = Z_0^2 + Z_1^2 ; c'est ce que vérifie (a).)
# On compte aussi les portes de la récurrence A_{k+1} = A_k (Z0^2+Z1^2), B_{k+1} = B_k (Z0+Z1)^2 + A_k Z0 Z1
# (A_0 = 1, B_0 = 0), en supprimant les opérations avec une constante.
import os, sys, time, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from commun import temoins, u_vals, H_def


def circuit_H(n):
    """Rend (liste de portes, sortie). Entrées : ('in', 2i+c). Porte : (op, g1, g2)."""
    G = []

    def g(op, x, y):
        G.append((op, x, y))
        return ("g", len(G) - 1)
    if n == 0:
        return G, ("const0",)
    Z = lambda i, c: ("in", 2 * i + c)
    F1 = g("*", Z(0, 0), Z(0, 1))
    if n == 1:
        return G, F1
    s = g("+", Z(0, 0), Z(0, 1)); A = g("*", s, s); D = F1
    for k in range(1, n):
        s = g("+", Z(k, 0), Z(k, 1)); T = g("*", s, s); F = g("*", Z(k, 0), Z(k, 1))
        D = g("+", g("*", D, T), g("*", A, F))
        if k < n - 1:
            A = g("*", A, T)
    return G, D


def circuit_rec_A(n):
    """Récurrence (A, B) avec repliement des constantes."""
    G = []

    def g(op, x, y):
        if op == "*":
            if x == ("const1",): return y
            if y == ("const1",): return x
            if ("const0",) in (x, y): return ("const0",)
        if op == "+":
            if x == ("const0",): return y
            if y == ("const0",): return x
        G.append((op, x, y))
        return ("g", len(G) - 1)
    Z = lambda i, c: ("in", 2 * i + c)
    Ak, Bk = ("const1",), ("const0",)
    for k in range(n):
        E = g("+", g("*", Z(k, 0), Z(k, 0)), g("*", Z(k, 1), Z(k, 1)))
        s = g("+", Z(k, 0), Z(k, 1)); T = g("*", s, s)
        F = g("*", Z(k, 0), Z(k, 1))
        nB = g("+", g("*", Bk, T), g("*", Ak, F))
        if k < n - 1:
            Ak = g("*", Ak, E)
        Bk = nB
    return G, Bk


def evaluer(G, out, entree, add, mul, zero, one):
    val = []
    def v(x):
        if x[0] == "in": return entree[x[1]]
        if x[0] == "g": return val[x[1]]
        return zero if x[0] == "const0" else one
    for op, a, b in G:
        val.append(add(v(a), v(b)) if op == "+" else mul(v(a), v(b)))
    return v(out)


if __name__ == "__main__":
    t0 = time.time()
    print("comptes de portes (n : circuit ci-dessus, 7n-5, récurrence (A,B) repliée)")
    for n in range(0, 11):
        G, _ = circuit_H(n)
        G2, _ = circuit_rec_A(n)
        print("  n=%2d : %3d portes ; 7n-5 = %3d ; récurrence (A,B) : %3d portes" % (n, len(G), 7 * n - 5, len(G2)))

    # (a) symbolique
    for n in range(1, 8):
        nv = 2 * n
        def var(j):
            e = [0] * nv; e[j] = 1
            return frozenset([tuple(e)])
        add = lambda x, y: x | y
        mul = lambda x, y: frozenset(tuple(p + q for p, q in zip(a, b)) for a in x for b in y)
        entree = [var(j) for j in range(nv)]
        us = []
        for a in product((0, 1), repeat=n):
            e = [0] * nv
            for i in range(n):
                e[2 * i + a[i]] = 1
            us.append(tuple(e))
        Hdef = frozenset(tuple(p + q for p, q in zip(us[a], us[b])) for a in range(len(us)) for b in range(len(us)) if a != b)
        for nom, C in (("circuit", circuit_H(n)), ("récurrence (A,B)", circuit_rec_A(n))):
            Hc = evaluer(C[0], C[1], entree, add, mul, frozenset(), frozenset([tuple([0] * nv)]))
            print("  (a) n=%d %-17s : égal à la définition dans B[X] : %s (%d monômes)" % (n, nom, Hc == Hdef, len(Hdef)))

    # (b) numérique
    rng = random.Random(4)
    for S in temoins():
        for n in range(1, 5):
            tot = S.k ** (2 * n)
            pts = product(range(S.k), repeat=2 * n) if tot <= 300000 else \
                (tuple(rng.randrange(S.k) for _ in range(2 * n)) for _ in range(20000))
            G, out = circuit_H(n)
            G2, out2 = circuit_rec_A(n)
            nb = ec = 0
            for z in pts:
                nb += 1
                h = H_def(S, u_vals(S, z, n))
                add = lambda x, y: S.A[x][y]; mul = lambda x, y: S.M[x][y]
                if evaluer(G, out, z, add, mul, S.z, S.u) != h or evaluer(G2, out2, z, add, mul, S.z, S.u) != h:
                    ec += 1
            print("  (b) %-7s n=%d : %d points (%s), écarts : %d" % (S.nom, n, nb, "tous" if tot <= 300000 else "tirés", ec))
    print("durée %.1f s" % (time.time() - t0))
