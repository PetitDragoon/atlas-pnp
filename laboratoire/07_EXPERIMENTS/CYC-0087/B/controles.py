# CYC-0087, explorateur B : contrôles adverses du solveur dual ns_orbites.py.
# (1) graphes 3-coloriables : le solveur ne doit jamais trouver de réfutation ;
# (2) roues impaires et K4 : graphes non 3-coloriables de référence ;
# (3) G_{k,r} privé d'une arête : 3-coloriable si G_{k,r} est 4-critique.
# Usage : python3 -B controles.py p dmax
import sys, itertools
from ns_orbites import resoudre_graphe, graphe

def adjs(N, E):
    adj = [set() for _ in range(N)]
    for e in E:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    return adj

def trois_coloriable(N, adj):
    col = [-1]*N
    ordre = sorted(range(N), key=lambda v: -len(adj[v]))
    def bt(i):
        if i == N: return True
        v = ordre[i]
        for a in range(3):
            if all(col[w] != a for w in adj[v]):
                col[v] = a
                if bt(i+1): return True
        col[v] = -1
        return False
    return bt(0)

def roue(m):  # moyeu m, jante C_m
    E = {frozenset((i, (i+1) % m)) for i in range(m)} | {frozenset((m, i)) for i in range(m)}
    rot = [(i+1) % m for i in range(m)] + [m]
    ref = [(-i) % m for i in range(m)] + [m]
    return m+1, E, [rot, ref]

if __name__ == '__main__':
    p, dmax = int(sys.argv[1]), int(sys.argv[2])
    ident = lambda N: [list(range(N))]
    # (1) contrôles négatifs
    for m in (5, 7, 9):
        N, E = m, {frozenset((i, (i+1) % m)) for i in range(m)}
        assert trois_coloriable(N, adjs(N, E))
        res = resoudre_graphe(N, E, adjs(N, E), [[(i+1) % m for i in range(m)]], p, dmax, f"C_{m}", verbose=False)
        print(f"C_{m} (3-coloriable) : réfutation trouvée jusqu'au degré {dmax} ?", any(x[-1] for x in res))
    for k, r in ((1, 1), (2, 1)):
        N, E, adj, rot, ref = graphe(k, r)
        for e in sorted(E, key=lambda e: sorted(e))[:2] + [frozenset((N-1, N-2))]:
            E2 = E - {e}
            c3 = trois_coloriable(N, adjs(N, E2))
            res = resoudre_graphe(N, E2, adjs(N, E2), ident(N), p, min(dmax, 6 if k == 1 else 5), f"G_{k},{r}-e", verbose=False)
            print(f"G_{{{k},{r}}} moins {sorted(e)} : 3-coloriable={c3}, réfutation trouvée ?", any(x[-1] for x in res))
    # (2) références
    N, E = 4, {frozenset(e) for e in itertools.combinations(range(4), 2)}
    res = resoudre_graphe(N, E, adjs(N, E), [[1, 2, 3, 0], [1, 0, 2, 3]], p, dmax, "K4", verbose=False)
    print("K4 :", [(d, ref) for d, _, _, _, ref in res])
    for m in (5, 7, 9, 11, 13):
        N, E, gens = roue(m)
        res = resoudre_graphe(N, E, adjs(N, E), gens if p != 2 else gens[:1], p, dmax, f"W_{m}", verbose=False)
        print(f"roue W_{m} : degré NS =", next((d for d, *_, ref in res if ref), f'> {dmax}'))
