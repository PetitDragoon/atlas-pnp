"""Experiences CYC-0080 (explorateur C). Lancer : python3 -B run.py [faits|B|AC|R5|nonconnexe] """
import sys, time
from wl import *

def first_level(V, E, v0, enc='B', maxk=3, **kw):
    c1 = {v0: 1}
    if enc == 'B': S0, S1 = code_B(V, E, {}, **kw), code_B(V, E, c1, **kw)
    elif enc == 'A': S0, S1 = code_A(V, E, {}), code_A(V, E, c1)
    else: S0, S1 = code_C(V, E, {}), code_C(V, E, c1)
    out = []
    for k, f in ((1, wl1), (2, wl2), (3, wl3)):
        if k > maxk: break
        t = time.time(); res = f([S0, S1]); out.append((k, res, round(time.time() - t, 1)))
        if res[0] == 'separe': break
    return S0[0], out

def faits():
    print('Fait elementaire par enumeration (graphe connexe) : soluble <=> somme des charges paire')
    import itertools
    for name, (V, E) in [('anneau5', ring(5)), ('grille3', grid(3)), ('K4', k4()), ('arbre7', tree7())]:
        ok = True
        for bits in itertools.product((0, 1), repeat=len(V)):
            c = {v: b for v, b in zip(V, bits)}
            if solvable(V, E, c) != (sum(bits) % 2 == 0): ok = False
        print(' ', name, 'toutes charges verifiees :', ok)
    V, E = ring(4)
    print('  anneau4, solution lue sur la structure B : c=0 ->', solvable_B(code_B(V, E, {})),
          '; c=1_v ->', solvable_B(code_B(V, E, {0: 1})), '; c=1_u+1_w ->', solvable_B(code_B(V, E, {0: 1, 2: 1})))
    # isomorphisme explicite : echanger les deux valeurs des aretes d'un chemin de u a w
    V, E = grid(3)
    cu = {(0, 0): 1, (2, 2): 1}
    S0 = code_B(V, E, {}); S2 = code_B(V, E, cu)
    pth = [((0, 0), (0, 1)), ((0, 1), (0, 2)), ((0, 2), (1, 2)), ((1, 2), (2, 2))]
    flip = {E.index(p) for p in pth}
    print('  grille3 : deux charges unite, isomorphisme par echange sur un chemin :', check_flip_iso(V, E, {}, cu, flip))

def check_flip_iso(V, E, c, c2, flip):
    """Construit l'application qui echange 2e et 2e+1 pour e dans flip et envoie chaque affectation
    locale a sur a + 1_flip ; verifie que c'est un isomorphisme de code_B(c) sur code_B(c2)."""
    import itertools
    inc = incident(V, E)
    def locs(cc):
        L = []
        for v in V:
            for a in itertools.product((0, 1), repeat=len(inc[v])):
                if sum(a) % 2 == cc.get(v, 0): L.append((v, a))
        return L
    L0, L2 = locs(c), locs(c2)
    m = 2 * len(E)
    pos2 = {x: k for k, x in enumerate(L2)}
    f = {}
    for e in range(len(E)):
        for b in (0, 1):
            f[2 * e + b] = 2 * e + (b ^ (e in flip))
    for k, (v, a) in enumerate(L0):
        a2 = tuple(b ^ (e in flip) for e, b in zip(inc[v], a))
        if (v, a2) not in pos2: return False
        f[m + k] = m + pos2[(v, a2)]
    n, col, M = code_B(V, E, c); n2, col2, M2 = code_B(V, E, c2)
    if n != n2 or sorted(f.values()) != list(range(n)): return False
    return all(col[x] == col2[f[x]] for x in range(n)) and \
        all(M[x][y] == M2[f[x]][f[y]] for x in range(n) for y in range(n))

GRAPHS_B = [
    ('chemin4 (arbre)', path(4), 0), ('etoile3 (arbre)', star(3), 0), ('arbre7', tree7(), 3),
    ('anneau3', ring(3), 0), ('anneau4 = grille 2x2', ring(4), 0), ('anneau6', ring(6), 0), ('anneau9', ring(9), 0),
    ('grille3', grid(3), (1, 1)), ('K4 (cubique)', k4(), 0), ('K33 (cubique)', k33(), 0), ('cube Q3 (cubique)', cube(), 0),
    ('grille4', grid(4), (1, 1)), ('tore3', torus(3), (0, 0)), ('petersen (cubique)', petersen(), 0),
]

def partB(names=None, aux=True):
    print('Codage B (aux=%s) : premier niveau separant les jumeaux P(G,0) / P(G,1_v)' % aux)
    for name, (V, E), v0 in GRAPHS_B:
        if names and not any(s in name for s in names): continue
        n = 2 * len(E) + sum(2 ** (len([e for e in E if v in e]) - 1) for v in V)
        maxk = 3 if n <= 60 else 2
        tw = treewidth(V, E)
        nel, out = first_level(V, E, v0, 'B', maxk=maxk, aux=aux)
        print('  %-22s tw=%d  |elements|=%3d  ' % (name, tw, nel) + '  '.join('%d-WL:%s(tour %d, %ss)' % (k, r[0], r[1], t) for k, r, t in out))

def partAC():
    print('Codages A et C')
    for name, (V, E), v0 in [('anneau6', ring(6), 0), ('grille3', grid(3), (1, 1)), ('tore3', torus(3), (0, 0)), ('K4', k4(), 0), ('petersen', petersen(), 0)]:
        print('  A %-10s' % name, first_level(V, E, v0, 'A', maxk=1)[1])
        if max(len([e for e in E if v in e]) for v in V) <= 3:
            print('  C %-10s' % name, first_level(V, E, v0, 'C', maxk=1)[1])
    # A : la couleur suffit-elle a lire la solubilite ? deux charges vs zero
    V, E = grid(3)
    print('  A grille3, c=0 contre c=1_u+1_w (deux solubles) :', wl1([code_A(V, E, {}), code_A(V, E, {(0, 0): 1, (2, 2): 1})]))

def partR5():
    print('R5 : cercle ajoute au codage B')
    for name, (V, E), v0 in [('anneau6', ring(6), 0), ('anneau4', ring(4), 0), ('grille3', grid(3), (1, 1)), ('K4', k4(), 0)]:
        for cyc in ('inconnues', 'valeurs'):
            nel, out = first_level(V, E, v0, 'B', maxk=3, cycle=cyc)
            print('  %-8s cercle=%-9s ' % (name, cyc) + '  '.join('%d-WL:%s(tour %d)' % (k, r[0], r[1]) for k, r, t in out))

def nonconnexe():
    print('Graphe non connexe : anneau4 + anneau4 (somme paire, deux charges dans deux composantes)')
    V1, E1 = ring(4)
    V = [('a', v) for v in V1] + [('b', v) for v in V1]
    E = [(('a', x), ('a', y)) for x, y in E1] + [(('b', x), ('b', y)) for x, y in E1]
    c = {('a', 0): 1, ('b', 0): 1}
    print('  soluble par enumeration :', solvable(V, E, c), '; somme des charges paire : True')
    S0, S2 = code_B(V, E, {}), code_B(V, E, c)
    print('  1-WL', wl1([S0, S2]), ' 2-WL', wl2([S0, S2]))
    # anneau4 + triangle, charge dans le triangle seulement
    V2, E2 = ring(3)
    V = [('a', v) for v in V1] + [('t', v) for v in V2]
    E = [(('a', x), ('a', y)) for x, y in E1] + [(('t', x), ('t', y)) for x, y in E2]
    print('  anneau4 + anneau3, charge dans anneau3 : 1-WL', wl1([code_B(V, E, {}), code_B(V, E, {('t', 0): 1})]),
          ' 2-WL', wl2([code_B(V, E, {}), code_B(V, E, {('t', 0): 1})]))

if __name__ == '__main__':
    parts = sys.argv[1:] or ['faits', 'B', 'AC', 'R5', 'nonconnexe']
    if 'faits' in parts: faits()
    if 'B' in parts: partB()
    if 'Bnoaux' in parts: partB(aux=False, names=['anneau', 'grille3', 'K4', 'arbre', 'chemin', 'etoile'])
    if 'AC' in parts: partAC()
    if 'R5' in parts: partR5()
    if 'nonconnexe' in parts: nonconnexe()
