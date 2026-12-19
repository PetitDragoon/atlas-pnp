# CYC-0087, explorateur B : contrôles des lemmes de la preuve générale (O1) et de O2.1.
#  (a) classement des arêtes (même sens / sens opposés) par la famille de faces du bibliothécaire,
#      comparé à la formule démontrée : #opp = n si r = 1, n(2r-1) si r >= 2 (n = 2k+1, impair) ;
#  (b) lemme du chemin Q(u,v,w) = s(u,v)+s(v,w)-1-s(w,u)+s(u,w) : dans l'idéal en degré 3, pas en degré 2,
#      sur Q, F_2, F_3 ; identité S(F) - 2 = Q(u0,u1,u2) + Q(u2,u3,u0) ;
#  (c) fonctionnelle universelle de degré 2 (aucune réfutation de degré 2, tout graphe, tout corps) ;
#  (d) O2.1 : W(C_0) (enroulement du cycle de base) dans l'idéal de P(G) en degré 3 sur Q.
import itertools
from colonne import ns_degre
from ns_orbites import graphe

def faces(k, r):
    n = 2*k+1; F = []
    for m in range(n): F.append([(m, 0), ((m+1) % n, 1), ((m+2) % n, 0), ((m+1) % n, 0)])
    for i in range(r-1):
        for m in range(n): F.append([(m, i+1), ((m+1) % n, i), ((m+2) % n, i+1), ((m+1) % n, i+2)])
    for m in range(n): F.append([(m, r-1), ((m+1) % n, r), 'z', ((m-1) % n, r)])
    return F

def classe(k, r):
    n = 2*k+1; dirs = {}
    for f in faces(k, r):
        for a, b in zip(f, f[1:]+f[:1]): dirs.setdefault(frozenset((a, b)), []).append((a, b))
    assert all(len(d) == 2 for d in dirs.values())
    opp = {e for e, d in dirs.items() if d[0] != d[1]}
    def genre(e):
        a, b = tuple(e)
        if 'z' in e: return 'z'
        if a[1] == b[1]: return 'base'
        return 'croise%d' % min(a[1], b[1])
    pred_opp = {e for e in dirs if (genre(e) == 'z') or (r >= 2 and genre(e).startswith('croise') and genre(e) != 'croise0')}
    return len(dirs), len(opp), opp == pred_opp

print("(a) classement des arêtes")
for k in range(1, 9):
    for r in range(1, 9):
        ne, no, ok = classe(k, r); n = 2*k+1
        attendu = n if r == 1 else n*(2*r-1)
        assert ok and no == attendu and no % 2 == 1 and ne == n*(2*r+2), (k, r)
print("    k, r <= 8 : chaque arête est couverte deux fois ; les arêtes opposées sont exactement les arêtes de z"
      " et les arêtes croisées des niveaux >= 1 (r >= 2) ; #opp = n(2r-1) ou n, toujours impair : OK")

def s(u, v): return {frozenset([(u, c), (v, (c+1) % 3)]): 1 for c in range(3)}
def comb(*ps):
    out = {}
    for c0, p in ps:
        for m, c in p.items(): out[m] = out.get(m, 0) + c0*c
    return {m: c for m, c in out.items() if c}
ONE = {frozenset(): 1}
Q = comb((1, s(0, 1)), (1, s(1, 2)), (-1, ONE), (-1, s(2, 0)), (1, s(0, 2)))
print("(b) lemme du chemin u-v-w (sommets 0-1-2)")
for p, nom in ((0, 'Q'), (2, 'F_2'), (3, 'F_3'), (1000003, 'F_1000003')):
    d = ns_degre(3, [(0, 1), (1, 2)], [], 3, p=p, cible=Q)
    print(f"    {nom} : Q dans l'idéal au degré {d} (degré minimal)")
F4 = comb(*[(1, s(a, b)) for a, b in ((0, 1), (1, 2), (2, 3), (3, 0))], (-2, ONE))
Qa = comb((1, s(0, 1)), (1, s(1, 2)), (-1, ONE), (-1, s(2, 0)), (1, s(0, 2)))
Qb = comb((1, s(2, 3)), (1, s(3, 0)), (-1, ONE), (-1, s(0, 2)), (1, s(2, 0)))
print("    identité S(F) - 2 = Q(u0,u1,u2) + Q(u2,u3,u0) exacte :", comb((1, F4), (-1, Qa), (-1, Qb)) == {})
e1 = comb((1, s(0, 1)), (1, s(1, 0)), (-1, ONE))
print("    s(u,v)+s(v,u)-1 dans l'idéal de l'arête au degré", ns_degre(2, [(0, 1)], [], 3, p=0, cible=e1))

print("(c) fonctionnelle universelle de degré 2 (valeurs entières, donc valable sur tout corps)")
# singletons : lambda(v=0) = 1, lambda(v=1) = lambda(v=2) = 0 ; paires non adjacentes : produit ;
# paires adjacentes : M[a][b], diagonale nulle, marges (1,0,0) : M[0][2] = M[1][0] = 1, M[1][2] = -1.
M = [[0, 0, 1], [1, 0, -1], [0, 0, 0]]
p1 = [1, 0, 0]
assert all(M[a][a] == 0 for a in range(3))
assert [sum(M[a]) for a in range(3)] == p1 and [sum(M[a][b] for a in range(3)) for b in range(3)] == p1
Mt = [[M[b][a] for b in range(3)] for a in range(3)]
assert [sum(Mt[a]) for a in range(3)] == p1  # symétrie des rôles
print("    marges de M = (1,0,0) en ligne et en colonne, diagonale nulle : OK ; sum(p) = 1 : OK")
print("    => lambda(1)=1, lambda(S_v)=0, lambda(x S_v)=0 (deg <= 2), lambda(A)=0, lambda(U)=0 : pas de réfutation de degré 2.")

print("(d) O2.1 : enroulement du cycle de base W(C_0) dans l'idéal en degré 3")
for (k, r, p) in ((1, 1, 0), (2, 1, 0), (3, 1, 1000003), (2, 2, 1000003), (3, 2, 1000003), (2, 3, 1000003), (2, 2, 2)):
    N, E, adj, rot, ref = graphe(k, r); n = 2*k+1
    W = {}
    for v in range(n):
        a, b = v, (v+1) % n
        for c in range(3):
            for (x, cx, y, cy, sg) in ((a, c, b, (c+1) % 3, 1), (b, c, a, (c+1) % 3, -1)):
                mm = frozenset([(x, cx), (y, cy)]); W[mm] = W.get(mm, 0) + sg
    W = {m: c for m, c in W.items() if c}
    d = ns_degre(N, [tuple(e) for e in E], [], 3, p=p, cible=W)
    print(f"    G_{{{k},{r}}} ({'Q' if p == 0 else 'F_%d' % p}) : W(C_0) dans l'idéal au degré {d}")
