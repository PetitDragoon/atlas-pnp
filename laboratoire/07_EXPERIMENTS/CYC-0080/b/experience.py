"""Experience CYC-0080 (explorateur B).
Usage : python3 -B experience.py [o2|o3|wl|cercle|tout]"""
import sys, os, time
from itertools import product
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cfi
from tw import treewidth

GRAPHES = [('arbre P3', cfi.path(3)), ('anneau 3', cfi.cycle(3)), ('anneau 4 (= grille 2x2)', cfi.cycle(4)),
           ('anneau 5', cfi.cycle(5)), ('K4 (cubique)', cfi.complete(4)), ('K33 (cubique)', cfi.k33()),
           ('grille 3x3', cfi.grid(3)), ('Petersen (cubique)', cfi.petersen()), ('tore 3x3', cfi.torus(3))]


def twins(V, E, v=None):
    v = V[0] if v is None else v
    return {u: 0 for u in V}, {u: int(u == v) for u in V}


def o2():
    print('O2 : nb de solutions (enumeration) = nb de choix coherents lus dans B ; parite')
    for name, (V, E) in GRAPHES[:7]:
        if len(E) > 12:
            continue
        bad = 0
        tot = 0
        charges = list(product((0, 1), repeat=len(V)))
        if len(charges) > 64:
            charges = charges[::7]
        for cv in charges:
            c = dict(zip(V, cv))
            s = cfi.solutions(V, E, c)
            ch = cfi.coherent_choices(cfi.code_B(V, E, c))
            expect = 2 ** (len(E) - len(V) + 1) if sum(cv) % 2 == 0 else 0
            tot += 1
            bad += (s != ch) or (s != expect)
        print('  %-24s charges testees %4d  desaccords %d' % (name, tot, bad))
    # graphe non connexe : deux triangles
    V = list(range(6)); E = [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]
    bad = 0
    for cv in product((0, 1), repeat=6):
        c = dict(zip(V, cv))
        ok = (sum(cv[:3]) % 2 == 0) and (sum(cv[3:]) % 2 == 0)
        bad += (cfi.solutions(V, E, c) > 0) != ok
        bad += (cfi.coherent_choices(cfi.code_B(V, E, c)) > 0) != ok
    print('  %-24s 64 charges, condition par composante, desaccords %d' % ('deux triangles', bad))


def o3():
    print('O3 : B(G,c) iso B(G,c\') <=> meme parite (recherche exhaustive d\'isomorphisme)')
    for name, (V, E) in GRAPHES[:4]:
        bad = 0; tot = 0
        c0 = {u: 0 for u in V}
        S0 = cfi.code_B(V, E, c0)
        for cv in product((0, 1), repeat=len(V)):
            c = dict(zip(V, cv))
            iso = cfi.isomorphic(S0, cfi.code_B(V, E, c))
            tot += 1
            bad += iso != (sum(cv) % 2 == 0)
        print('  %-24s charges %3d  desaccords %d' % (name, tot, bad))
    # deux charges unite sur la grille 3x3 : isomorphisme explicite phi_F, F = chemin
    V, E = cfi.grid(3)
    c0 = {u: 0 for u in V}
    F = {E.index(((0, 0), (0, 1))), E.index(((0, 1), (0, 2))), E.index(((0, 2), (1, 2))),
         E.index(((1, 2), (2, 2)))}
    ok, c2 = cfi.flip_iso(V, E, c0, F)
    print('  grille 3x3, charges unite en (0,0) et (2,2) : phi_F isomorphisme =', ok,
          ' charge obtenue :', sorted(u for u in V if c2[u]))


def wl_table(kmax=3, cases=None, coded=('A', 'B', 'C')):
    print('Premier niveau separant (k-WL folklore, k = 1, 2, 3) ; verdict par k : tour')
    for name, (V, E) in GRAPHES:
        if cases and name not in cases:
            continue
        c0, c1 = twins(V, E)
        tw = treewidth(V, E)
        deg = max(len(l) for l in cfi.inc_edges(V, E).values())
        for cod in coded:
            if cod == 'C' and deg > 3:
                continue
            mk = {'A': cfi.code_A, 'B': cfi.code_B, 'C': cfi.code_C}[cod]
            S0, S1 = mk(V, E, c0), mk(V, E, c1)
            res = []
            for k in range(1, kmax + 1):
                if S0.n ** k * S0.n > 3e7:
                    res.append('k=%d: non calcule' % k)
                    break
                t = time.time()
                v, r = cfi.wl(S0, S1, k)
                res.append('k=%d: %s (tour %d, %.0fs)' % (k, v, r, time.time() - t))
                if v == 'separe':
                    break
            print('  %-22s tw=%d  codage %s  n=%3d  %s' % (name, tw, cod, S0.n, ' ; '.join(res)))
            sys.stdout.flush()


def cercle():
    print('O10 : grille 3x3 et anneau 5, codage B muni d\'un cercle')
    for name, (V, E) in [('anneau 5', cfi.cycle(5)), ('grille 3x3', cfi.grid(3))]:
        c0, c1 = twins(V, E)
        for cyc in ('inc', 'pairs', 'all'):
            S0, S1 = cfi.code_B(V, E, c0, cyc=cyc), cfi.code_B(V, E, c1, cyc=cyc)
            res = []
            for k in (1, 2, 3):
                if S0.n ** (k + 1) > 3e7:
                    res.append('k=%d: non calcule' % k)
                    break
                t = time.time()
                v, r = cfi.wl(S0, S1, k)
                res.append('k=%d: %s (tour %d, %.0fs)' % (k, v, r, time.time() - t))
                if v == 'separe':
                    break
            print('  %-10s cercle=%-5s n=%3d  %s' % (name, cyc, S0.n, ' ; '.join(res)))
            sys.stdout.flush()
    # version coloree (chaque sommet et arete nommes) : confusion attendue pour k < tw
    V, E = cfi.grid(3)
    c0, c1 = twins(V, E)
    S0, S1 = cfi.code_B(V, E, c0, colored=True), cfi.code_B(V, E, c1, colored=True)
    for k in (1, 2, 3):
        print('  grille 3x3 B colore (noms des sommets et aretes) k=%d :' % k, cfi.wl(S0, S1, k))
        sys.stdout.flush()


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'tout'
    if what in ('o2', 'tout'):
        o2()
    if what in ('o3', 'tout'):
        o3()
    if what in ('wl', 'tout'):
        wl_table(cases=sys.argv[2:] or None)
    if what in ('cercle', 'tout'):
        cercle()
