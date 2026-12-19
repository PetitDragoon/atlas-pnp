# CYC-0087, explorateur B : recherche d'une règle close pour la bipartition des états.
# Règles testées : Phi(s) = f(j, s_j), j = premier niveau (depuis le bas, ou depuis le haut)
# où s_j != c_z = 0 ; f quelconque à valeurs +-1.
import itertools, sys
from etats import analyse
def premier_bas(s): return next(i for i, a in enumerate(s) if a != 0)
for r in range(1, int(sys.argv[1])+1):
    S, adj, col, bip, nc = analyse(r)
    paires = [(s, t) for s in S for t in adj[s] if s < t]
    sol = []
    for nom, J in (("bas", premier_bas),):
        for bits in itertools.product([1, -1], repeat=2*(r+1)):
            f = lambda j, a: bits[2*j + (a-1)]
            if all(f(J(s), s[J(s)]) == -f(J(t), t[J(t)]) for s, t in paires):
                sol.append((nom, bits))
    print(f"r={r} : règles « premier non nul depuis le bas » qui marchent : {len(sol)}", sol[:2])
