# Temoin de sante pour pc.py : sur un graphe 3-colorable (G_{k,r} prive d'une arete de z,
# ou prive de z), aucune refutation ne doit apparaitre.
import sys, ns, pc
orig = ns.graphe
def sans_arete_z(k, r):
    V, E, idx, z = orig(k, r)
    E2 = [e for e in E if not (z in e and idx(0, r) in e)]
    return V, E2, idx, z
pc.graphe = sans_arete_z
for p in (3, 1000003):
    for d in (3, 4):
        print('G_{2,1} moins une arete de z, p=%d d=%d :' % (p, d), pc.pc(2, 1, p, d)[0], flush=True)
