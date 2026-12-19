"""CYC-0096, B : le témoin dual universel « moitié-moitié », et le critère de degré 2d.

(1) Témoin universel (car F != 2). Pour tout tenseur T, la forme linéaire
      L(1) = 1,  L(P^0_a) = L(P^1_a) = T_a / 2,  L(P^0_b P^1_a) = T_a T_b / 2,  L = 0 ailleurs,
    annule m f_a pour tout monôme m de degré <= 2d - 1. Donc aucun certificat de degré <= 3d - 1.
    Ce script le VÉRIFIE par force brute (ns2.verifier_dual, sans graduation) sur un témoin et un corps.

(2) Critère (tout corps). D_F(T) <= 2d  <=>  il n'existe pas de tenseur l sur F tel que
      q(l) = q(T - l) pour toute quadrique de Segre q(x) = x_a x_b - x_a' x_b'
    (a', b' obtenus de a, b en échangeant les indices sur une partie des modes).
    Le système est linéaire en l. Le script le résout et compare au solveur complet (P_2).

Usage : python3 -B dual_universel.py TEMOIN CORPS          (vérifie (1) si car != 2, et (2))
        python3 -B dual_universel.py --aleatoire CORPS dims N graine
"""
import itertools
import random
import sys
import ns2


def temoin_universel(pb, K):
    zero = tuple([0] * pb.nv)
    deux_inv = K.inv(K.norm(2)) if K.p != 0 else ns2.Fraction(1, 2)
    L = {zero: K.norm(1)}
    for a in pb.alphas:
        Ta = pb.T.get(a, 0)
        if Ta:
            for i in range(2):
                L[pb.Pexp[(a, i)]] = K.norm(Ta * deux_inv)
            for b in pb.alphas:
                Tb = pb.T.get(b, 0)
                if Tb:
                    mu = tuple(x + y for x, y in zip(pb.Pexp[(b, 0)], pb.Pexp[(a, 1)]))
                    L[mu] = K.norm(Ta * Tb * deux_inv)
    return L


import functools


@functools.lru_cache(maxsize=None)
def temoin_universel_r(pb, K):
    """Variante à r termes (car F ne divise pas r(r-1)) :
    L(1) = 1, L(P^i_a) = T_a / r, L(P^i_b P^j_a) = T_a T_b / (r (r - 1)) pour i != j, 0 ailleurs."""
    r = pb.r
    zero = tuple([0] * pb.nv)
    c1 = K.inv(K.norm(r)) if K.p != 0 else ns2.Fraction(1, r)
    c2 = K.inv(K.norm(r * (r - 1))) if K.p != 0 else ns2.Fraction(1, r * (r - 1))
    L = {zero: K.norm(1)}
    supp = [a for a in pb.alphas if pb.T.get(a, 0)]
    for a in supp:
        for i in range(r):
            L[pb.Pexp[(a, i)]] = K.norm(pb.T[a] * c1)
    for a in supp:
        for b in supp:
            for i in range(r):
                for j in range(r):
                    if i != j:
                        mu = tuple(x + y for x, y in zip(pb.Pexp[(b, i)], pb.Pexp[(a, j)]))
                        L[mu] = K.norm(pb.T[a] * pb.T[b] * c2)
    return L


@functools.lru_cache(maxsize=None)
def quadriques_cache(dims):
    return quadriques(list(dims))


def quadriques(dims):
    """Paires ((a, b), (a', b')) : a', b' = échange de a, b sur une partie non triviale des modes."""
    al = list(itertools.product(*[range(n) for n in dims]))
    d = len(dims)
    vus = set()
    out = []
    for a in al:
        for b in al:
            for S in range(1, 2 ** d - 1):
                a2 = tuple(b[t] if (S >> t) & 1 else a[t] for t in range(d))
                b2 = tuple(a[t] if (S >> t) & 1 else b[t] for t in range(d))
                cle = frozenset([frozenset([a, b]) if a != b else (a,), frozenset([a2, b2]) if a2 != b2 else (a2,)])
                if (a, b) == (a2, b2) or (a, b) == (b2, a2):
                    continue
                if cle in vus:
                    continue
                vus.add(cle)
                out.append((a, b, a2, b2))
    return al, out


def critere_2d(dims, T, K):
    """Renvoie True si un certificat de degré 2d existe (aucun l ne convient)."""
    al, Qs = quadriques_cache(tuple(dims))
    idx = {a: k for k, a in enumerate(al)}
    eqs = []
    for (a, b, a2, b2) in Qs:
        # q(l) - q(T - l) = [T_a l_b + T_b l_a - T_a T_b] - [même chose pour (a2, b2)] = 0
        r = {}
        def ajoute(v, c):
            r[idx[v]] = r.get(idx[v], 0) + c
        Ta, Tb, Ta2, Tb2 = (T.get(x, 0) for x in (a, b, a2, b2))
        ajoute(b, Ta); ajoute(a, Tb); ajoute(b2, -Ta2); ajoute(a2, -Tb2)
        rhs = Ta * Tb - Ta2 * Tb2
        eqs.append((r, rhs))
    sol = ns2.resoudre(eqs, K)
    return sol is None


def main():
    if sys.argv[1] == "--aleatoire":
        K = ns2.corps(sys.argv[2])
        dims = [int(x) for x in sys.argv[3].split("x")]
        N, graine = int(sys.argv[4]), int(sys.argv[5])
        rnd = random.Random(graine)
        accord = 0
        n2d = 0
        for _ in range(N):
            T = {}
            for a in itertools.product(*[range(n) for n in dims]):
                v = rnd.randrange(K.p)
                if v:
                    T[a] = v
            c = critere_2d(dims, T, K)
            pb = ns2.Probleme(dims, T)
            cert, _, _ = ns2.primal(pb, 2, K)
            accord += (c == (cert is not None))
            n2d += c
        print("aléatoire %s %s : %d tirages, accord critère/solveur %d, certificats de degré 2d : %d" % (K.nom, dims, N, accord, n2d))
        return
    nom, ks = sys.argv[1], sys.argv[2]
    K = ns2.corps(ks)
    dims, T = ns2.temoin(nom)
    r = 2
    for a in sys.argv:
        if a.startswith("--r="):
            r = int(a[4:])
    if r != 2:
        pb = ns2.Probleme(dims, T, r=r)
        L = temoin_universel_r(pb, K)
        ok, n = ns2.verifier_dual(pb, L, K, 3 * pb.d - 1)
        print("%s %s r=%d : témoin universel T/r, support %d, vérifié sur %d produits (deg m <= %d) : %s"
              % (nom, K.nom, r, len(L), n, 2 * pb.d - 1, ok))
        return
    pb = ns2.Probleme(dims, T)
    D = 3 * pb.d - 1
    if K.p != 2:
        L = temoin_universel(pb, K)
        ok, n = ns2.verifier_dual(pb, L, K, D)
        print("%s %s : témoin universel T/2, support %d, vérifié sur %d produits (deg m <= %d) : %s"
              % (nom, K.nom, len(L), n, D - pb.d, ok))
    c = critere_2d(dims, T, K)
    print("%s %s : critère linéaire -> certificat de degré 2d = %d : %s" % (nom, K.nom, 2 * pb.d, c))


if __name__ == "__main__":
    main()
