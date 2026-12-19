# CYC-0091 : mecanisme de la caracteristique 2.
# (1) pour chaque carre Q=(a,b,c,b') oriente, f_Q = sum_{e in dQ} sigma_e - 2, sigma_{x->y} = sum_a x_{x,a} x_{y,a+1},
#     appartient a l'ideal du 4-cycle : degre local calcule.
# (2) pour G_{k,r}, avec une orientation arbitraire de chaque carre, nombre d'aretes « coherentes »
#     (parcourues en sens opposes par leurs deux carres) : sa parite.
import itertools, random
from local import deg_appartenance, add
from ns import graphe
def sigma(x, y):
    f = {}
    for a in (1, 2, 3):
        b = a % 3 + 1
        f[((x, a), (y, b))] = 1
    return f
cyc = [0, 1, 2, 3]
fQ = {}
for i in range(4): fQ = add(fQ, sigma(cyc[i], cyc[(i + 1) % 4]))
fQ = add(fQ, {(): -2})
for p in (2, 3, 5, 1000003):
    print('p', p, 'deg local de f_Q :', deg_appartenance([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (0, 3)], fQ, p))
for k in range(1, 5):
    for r in range(1, 5):
        V, E, idx, z = graphe(k, r)
        adj = {v: set() for v in range(V)}
        for u, v in E: adj[u].add(v); adj[v].add(u)
        carres = set()
        for a in range(V):
            for b, d in itertools.combinations(sorted(adj[a]), 2):
                for c in adj[b] & adj[d]:
                    if c != a and c not in adj[a]:
                        q = (a, b, c, d); rots = [q[i:] + q[:i] for i in range(4)]; rots += [tuple(reversed(x)) for x in rots]
                        carres.add(min(rots))
        res = set()
        for essai in range(5):
            dirs = {}
            for q in carres:
                if random.random() < .5: q = tuple(reversed(q))
                for i in range(4):
                    dirs.setdefault(frozenset((q[i], q[(i + 1) % 4])), []).append((q[i], q[(i + 1) % 4]))
            cons = sum(1 for l in dirs.values() if l[0] != l[1])
            res.add(cons % 2)
        print(f"k={k} r={r} parite des aretes coherentes (5 orientations aleatoires) : {res}")
