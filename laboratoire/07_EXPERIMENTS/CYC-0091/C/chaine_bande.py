# Identite de chaines : Gamma_{j-1,j} + Gamma_{j,j+1} = somme (+-1) des bords des carres centres sur la colonne j.
# (Gamma_{s,t} parcouru comme dans winding_fenetre.gamma : z, t_r, s_{r-1}, ..., niveau 0, ..., s_r, z.)
from fractions import Fraction
import itertools
from ns import graphe
def chemin_gamma(js, jt, r, idx, z):
    # sommets de Gamma_{s,t} avec s = colonne js, t = colonne jt
    d1 = [idx(jt if (r - i) % 2 == 0 else js, i) for i in range(r, -1, -1)]
    d2 = [idx(js if (r - i) % 2 == 0 else jt, i) for i in range(r, -1, -1)]
    return [z] + d1 + list(reversed(d2)) + [z]
def chaine(seq):
    c = {}
    for a, b in zip(seq, seq[1:]):
        e = (min(a, b), max(a, b)); s = 1 if a < b else -1
        c[e] = c.get(e, 0) + s
    return {e: v for e, v in c.items() if v}
for (k, r) in [(2, 1), (2, 2), (3, 3), (4, 4), (2, 5)]:
    V, E, idx, z = graphe(k, r)
    j = 1
    cible = chaine(chemin_gamma(j - 1, j, r, idx, z))
    for e, v in chaine(chemin_gamma(j, j + 1, r, idx, z)).items(): cible[e] = cible.get(e, 0) + v
    cible = {e: v for e, v in cible.items() if v}
    faces = [[idx(j-1, 0), idx(j, 1), idx(j+1, 0), idx(j, 0)]]
    faces += [[idx(j, i-1), idx(j-1, i), idx(j, i+1), idx(j+1, i)] for i in range(1, r)]
    faces += [[z, idx(j-1, r), idx(j, r-1), idx(j+1, r)]]
    bords = [chaine(f + [f[0]]) for f in faces]
    ok = False
    for signes in itertools.product((1, -1), repeat=len(faces)):
        tot = {}
        for s, b in zip(signes, bords):
            for e, v in b.items(): tot[e] = tot.get(e, 0) + s * v
        tot = {e: v for e, v in tot.items() if v}
        if tot == cible: ok = signes; break
    print(f"k={k} r={r} : identite de chaines {'VRAIE, signes ' + str(ok) if ok else 'non trouvee'}")
