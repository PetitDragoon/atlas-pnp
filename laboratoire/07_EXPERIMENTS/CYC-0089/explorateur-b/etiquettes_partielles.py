"""CYC-0089, explorateur B : question 3, etiquettes partielles X = K x K.

Pour des ensembles K de mots, calcule :
  equil   K est-il equilibre (chaque lettre <= 2|K|/r a chaque position) ?
  |X'|    etiquettes de K x K a diagonale imposee (dist(a,d) >= R)
  MAIS    plus grand ensemble acyclique induit (borne inferieure L2', exacte si petite)
  pot     meilleure borne de potentiel additive phi = sum_t xi_t(x_t), xi dans {0,1}
          (exhaustive si Q*r <= 12) : #{(a,d) in K^2 : phi(d) - phi(a) >= R}
  part    plus petite partition en cliques bidirigees trouvee (borne superieure,
          rang verifie exactement)
  appar   borne d'appariement |X'|/2 (lignes e_(a,d) + e_(d,a))
et compare c_X/|K|^2 au rapport du cas plein c(r,Q,R)/D quand il est connu.
"""
from fractions import Fraction
from itertools import product
from commun import dist, mais_exact, rang_fractions
from couverture_cliques import partition_min


def equilibre(K, r, Q):
    for t in range(Q):
        for g in range(r):
            if 2 * len(K) < r * sum(1 for x in K if x[t] == g):
                return False
    return True


def analyse(nom, K, r, Q, R, pot_exhaustif=True):
    X = [(a, d) for a in K for d in K]
    Xp = [u for u in X if dist(u[0], u[1]) >= R]
    n = len(Xp)
    succ = []
    for i, u in enumerate(Xp):
        m = 0
        for j, w in enumerate(Xp):
            if j != i and dist(u[1], w[0]) <= R - 1:
                m |= 1 << j
        succ.append(m)
    if n <= 90:
        mais, S, ex = mais_exact(succ, 2_000_000)
    else:
        mais, ex = None, False
    # potentiel additif
    pot = 0
    if pot_exhaustif and Q * r <= 12:
        for xi in product((0, 1), repeat=Q * r):
            phi = {x: sum(xi[t * r + x[t]] for t in range(Q)) for x in K}
            v = sum(1 for a in K for d in K if phi[d] - phi[a] >= R)
            pot = max(pot, v)
    # partition en cliques
    bi = [0] * n
    for i in range(n):
        for j in range(n):
            if (succ[i] >> j & 1) and (succ[j] >> i & 1):
                bi[i] |= 1 << j
    if n:
        k, parts, exh = partition_min(n, bi, mais if mais is not None else 0, 500_000)
        # verification du rang de la construction
        idx = {}
        for p, P in enumerate(parts):
            for v in P:
                idx[v] = p
        rows = [[Fraction(1) if idx[i] == idx[j] else Fraction(0) for j in range(n)] for i in range(n)]
        rk = rang_fractions(rows) if n <= 120 else None
    else:
        k, exh, rk = 0, True, 0
    print(f"{nom:34s} r={r} Q={Q} R={R} |K|={len(K):3d} equil={equilibre(K, r, Q)!s:5s} |X'|={n:4d} "
          f"MAIS={mais}{'' if ex else '?'} pot={pot} part={k}{'' if exh else '?'}(rang {rk}) appar={n // 2} "
          f" c_X/|K|^2 in [{(mais or 0)/len(K)**2:.3f}, {k/len(K)**2:.3f}]")


def main():
    # cas plein pour reference
    for (r, Q) in [(3, 2), (3, 3), (4, 2)]:
        K = list(product(range(r), repeat=Q))
        for R in range(1, Q + 1):
            if len(K) ** 2 <= 729 and R >= 2:
                analyse(f"K plein [{r}]^{Q}", K, r, Q, R, pot_exhaustif=(Q * r <= 9))
    # code lineaire ternaire x1+x2+x3 = 0 (distance 2)
    K = [x for x in product(range(3), repeat=3) if sum(x) % 3 == 0]
    for R in (1, 2, 3):
        analyse("code x1+x2+x3=0 mod 3", K, 3, 3, R)
    # mots a composition constante (permutations de 012)
    K = [x for x in product(range(3), repeat=3) if sorted(x) == [0, 1, 2]]
    for R in (1, 2, 3):
        analyse("permutations de 012", K, 3, 3, R)
    # grappes a alphabets disjoints (r = 4) : C1 dans {0,1}^3 boule, C2 dans {2,3}^3 boule
    B0 = [x for x in product((0, 1), repeat=3) if sum(x) <= 1]
    K = B0 + [tuple(2 + v for v in x) for x in B0]
    for R in (2, 3):
        analyse("deux grappes, alphabets disjoints", K, 4, 3, R)
    # r = 2 : boule de rayon (R-1)/2 (equilibre vacuement)
    for Q, R in ((3, 3), (4, 3)):
        K = [x for x in product((0, 1), repeat=Q) if sum(x) <= (R - 1) // 2]
        analyse("r=2 boule rayon (R-1)/2", K, 2, Q, R)
    # code du simplexe binaire de longueur 3 plonge dans [4]^3 (lettres 0,1)
    K = [(0, 0, 0), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    for R in (2, 3):
        analyse("code pair {000,110,101,011} dans [4]^3", K, 4, 3, R)
    # tranche binaire de poids 2 dans {0,1}^4, plongee dans [4]^4
    K = [x for x in product((0, 1), repeat=4) if sum(x) == 2]
    for R in (2, 3, 4):
        analyse("tranche poids 2 de {0,1}^4 dans [4]^4", K, 4, 4, R, pot_exhaustif=False)


if __name__ == "__main__":
    main()
