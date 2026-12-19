"""Controle de l'argument de separation (O5) : nombre d'homomorphismes du motif F_G
(un element L par sommet, un element V par arete, INC = incidence ; pas de PAIR)
vers B(G, 0) et vers B(G, 1_v). Attendu : hom(F_G, B(G,0)) > hom(F_G, B(G,1_v))."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cfi


def motif(V, E):
    S = cfi.Struct()
    l = {v: S.add(('l', v), 'L') for v in V}
    for i, (a, b) in enumerate(E):
        x = S.add(('e', i), 'V')
        S.r('INC', l[a], x, sym=True)
        S.r('INC', l[b], x, sym=True)
    return S


def homs(F, B):
    nbF = [set() for _ in range(F.n)]
    for (i, j) in F.rel['INC']:
        nbF[i].add(j)
    nbB = [set() for _ in range(B.n)]
    for (i, j) in B.rel['INC']:
        nbB[i].add(j)
    # ordre BFS sur F
    order, seen = [], set()
    for s in range(F.n):
        if s in seen:
            continue
        seen.add(s); q = [s]
        while q:
            u = q.pop(0); order.append(u)
            for w in sorted(nbF[u]):
                if w not in seen:
                    seen.add(w); q.append(w)
    pos = {u: i for i, u in enumerate(order)}
    back = [[w for w in nbF[u] if pos[w] < pos[u]] for u in order]
    img = {}

    def rec(i):
        if i == len(order):
            return 1
        u = order[i]
        if back[i]:
            cand = set.intersection(*(nbB[img[w]] for w in back[i]))
        else:
            cand = range(B.n)
        tot = 0
        for y in cand:
            if B.unary[y] == F.unary[u]:
                img[u] = y
                tot += rec(i + 1)
        return tot

    return rec(0)


if __name__ == '__main__':
    for name, (V, E) in [('arbre P3', cfi.path(3)), ('anneau 3', cfi.cycle(3)), ('anneau 4', cfi.cycle(4)),
                         ('anneau 5', cfi.cycle(5)), ('K4', cfi.complete(4))]:
        # grille 3x3 retiree : comptage naif non termine en 240 s
        F = motif(V, E)
        c0 = {u: 0 for u in V}
        c1 = {u: int(u == V[0]) for u in V}
        h0, h1 = homs(F, cfi.code_B(V, E, c0)), homs(F, cfi.code_B(V, E, c1))
        print('%-10s hom(F_G, B(G,0)) = %d   hom(F_G, B(G,1_v)) = %d   difference = %d'
              % (name, h0, h1, h0 - h1))
        sys.stdout.flush()
