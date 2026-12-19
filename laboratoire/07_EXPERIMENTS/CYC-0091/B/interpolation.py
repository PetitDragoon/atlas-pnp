# CYC-0091, explorateur B : la « voie par interpolation » (candidat pour le troisième mécanisme).
#
# Lemme (démontré dans le rapport, § L7/L6) : soient Q un polynôme de degré 2 tel que Q ∈ I_3(G),
# et V l'ensemble (fini) des valeurs de Q sur les colorations propres d'un sous-système local L
# de G. Si 0 ∉ V modulo p et si phi(Q) := prod_{v in V} (Q - v) ∈ I_e(L), alors sur F_p
#     d_NS(G) <= max(e, 2|V| + 1).
# Ici : Q = W(C_0) (enroulement du cycle de base, dans I_3^Z par la proposition 1.8 du cycle 87),
# L = P(C_n) (le cycle de base seul), n = 2k + 1. Pour n <= 7, V = {±3} et la borne est
# max(e, 5) : le programme calcule e = degré d'appartenance de W² - 9 à l'idéal de P(C_n).
# Il calcule aussi le cas de la colonne (Q = K, L = {z} ∪ colonne), où V = {±3} pour r <= 2.
# Usage : python3 -B interpolation.py p [n1 n2 ...]   (p = 0 : rationnels exacts)
import sys, itertools, time
sys.path.insert(0, '../../CYC-0087/B')
from colonne import ns_degre, poly_K  # noqa: E402  (programme du laboratoire, relu, non modifié)


def rho(a, b):
    poly = {}
    for c in range(3):
        for (u, cu, v, cv, sg) in ((a, c, b, (c + 1) % 3, 1), (b, c, a, (c + 1) % 3, -1)):
            m = frozenset([(u, cu), (v, cv)])
            poly[m] = poly.get(m, 0) + sg
    return poly


def add(P, Q, s=1):
    R = dict(P)
    for m, c in Q.items():
        R[m] = R.get(m, 0) + s * c
    return {m: c for m, c in R.items() if c}


def mul(P, Q):
    R = {}
    for m1, c1 in P.items():
        for m2, c2 in Q.items():
            m = m1 | m2
            if len({v for v, a in m}) < len(m):
                continue  # deux couleurs sur un sommet : multiple de (U), de degré <= deg
            R[m] = R.get(m, 0) + c1 * c2
    return {m: c for m, c in R.items() if c}


def valeurs(poly, nv, aretes):
    vals = set()
    for s in itertools.product(range(3), repeat=nv):
        if any(s[u] == s[v] for u, v in aretes):
            continue
        col = {(v, s[v]) for v in range(nv)}
        vals.add(sum(c for m, c in poly.items() if m <= col))
    return sorted(vals)


if __name__ == '__main__':
    p = int(sys.argv[1])
    liste = [int(x) for x in sys.argv[2:]] or [3, 5, 7, 9]
    for n in liste:
        t0 = time.time()
        aretes = [(j, (j + 1) % n) for j in range(n)]
        W = {}
        for j in range(n):
            W = add(W, rho(j, (j + 1) % n))
        V = valeurs(W, n, aretes)
        phi = {frozenset(): 1}
        for v in sorted({abs(x) for x in V}):
            phi = mul(phi, add(mul(W, W), {frozenset(): -v * v}))
        e = ns_degre(n, aretes, [], 2 * len(V) + 3, p=p, cible={m: (c % p if p else c) for m, c in phi.items()})
        print(f"p={p} cycle C_{n} : valeurs de W = {V} ; prod (W - v) dans I_e(P(C_n)) pour e = {e} ; "
              f"borne d_NS(G_{{{(n - 1) // 2},r}}) <= max(e, {2 * len(V) + 1}) pour tout r  [{time.time() - t0:.1f} s]", flush=True)
