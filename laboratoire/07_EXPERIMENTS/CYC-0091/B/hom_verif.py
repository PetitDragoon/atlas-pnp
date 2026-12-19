# CYC-0091, explorateur B : lemme L1. Vérifie arête par arête les homomorphismes explicites
#   pli   : G_{k,r} -> G_{k',r}   (k' <= k), (v,i) -> (f(v), i), z -> z,
#           f(v) = v si v <= 2k', sinon 2k' si v - 2k' est pair et 2k' - 1 s'il est impair ;
#   marche: G_{k,r} -> G_{k,r-2}  (r >= 3), niveaux i -> i (i <= r-2), r-1 -> r-3, r -> r-2 ;
#   et leur composée vers la diagonale G_{j+1,j}, j = r si r <= k-1, sinon le plus grand
#   j <= k-1 de même parité que r (lemme L5 : j >= min(k,r) - 2).
# Contrôle aussi que la substitution x_{u,a} -> x_{h(u),a} envoie chaque axiome de G sur un
# axiome de H (forme exacte de la preuve de L1).
# Usage : python3 -B hom_verif.py kmax rmax
import sys


def graphe(k, r):
    n = 2 * k + 1
    V = [(v, i) for i in range(r + 1) for v in range(n)] + ['z']
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add(frozenset([(v, 0), (w, 0)]))
        for i in range(r):
            E.add(frozenset([(v, i), (w, i + 1)]))
            E.add(frozenset([(w, i), (v, i + 1)]))
        E.add(frozenset(['z', (v, r)]))
    return V, E


def pli(k, kp):
    def f(v):
        if v <= 2 * kp:
            return v
        return 2 * kp if (v - 2 * kp) % 2 == 0 else 2 * kp - 1
    return lambda u: 'z' if u == 'z' else (f(u[0]), u[1])


def marche(r):
    def g(i):
        if i <= r - 2:
            return i
        return r - 3 if i == r - 1 else r - 2
    return lambda u: 'z' if u == 'z' else (u[0], g(u[1]))


def est_hom(k, r, kp, rp, h):
    V, E = graphe(k, r)
    W, F = graphe(kp, rp)
    Wset = set(W)
    if any(h(u) not in Wset for u in V):
        return False
    # axiomes : (A) x_{u,a}x_{v,a} pour uv arête -> x_{h u,a}x_{h v,a} doit être un axiome (A) de H
    return all(frozenset(h(u) for u in e) in F and len({h(u) for u in e}) == 2 for e in E)


def vers_diagonale(k, r):
    if r <= k - 1:
        j = r
    else:
        j = k - 1 if (k - 1 - r) % 2 == 0 else k - 2
    return j


def main():
    kmax, rmax = map(int, sys.argv[1:3])
    nb = 0
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            for kp in range(1, k + 1):
                assert est_hom(k, r, kp, r, pli(k, kp)), ('pli', k, r, kp)
                nb += 1
            if r >= 3:
                assert est_hom(k, r, k, r - 2, marche(r)), ('marche', k, r)
                nb += 1
            j = vers_diagonale(k, r)
            if j >= 1:
                # composée : marches r -> r-2 -> ... -> j, puis pli k -> j+1
                maps = []
                rr = r
                while rr > j:
                    maps.append((marche(rr), rr - 2))
                    rr -= 2
                assert rr == j
                def h(u, maps=maps, k=k, j=j):
                    for m, _ in maps:
                        u = m(u)
                    return pli(k, j + 1)(u)
                assert est_hom(k, r, j + 1, j, h), ('diag', k, r, j)
                assert j >= min(k, r) - 2
                nb += 1
    print(f"{nb} homomorphismes vérifiés arête par arête (k <= {kmax}, r <= {rmax}), dont les composées "
          f"G_{{k,r}} -> G_{{j+1,j}} avec j >= min(k,r) - 2 quand min(k,r) >= 3 : tout vrai")


if __name__ == '__main__':
    main()
