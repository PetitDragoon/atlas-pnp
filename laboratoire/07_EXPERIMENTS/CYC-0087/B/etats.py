# CYC-0087, explorateur B : graphe des états de colonne de M_r(C_n).
# Un état est la coloration (c_z ; c(m,0), ..., c(m,r)) d'une colonne avec c(m,r) != c_z.
# Deux états (même c_z) sont compatibles s'ils colorent proprement les arêtes entre
# deux colonnes voisines : (m,0)(m+1,0), (m,i)(m+1,i+1), (m+1,i)(m,i+1).
# Une 3-coloration de G_{k,r} est une marche fermée de longueur n = 2k+1 (impaire) dans ce
# graphe. S'il est biparti, il n'en existe pas ; on cherche une bipartition Y de bas degré.
import sys, itertools
from collections import deque

def etats(r, cz):
    return [s for s in itertools.product(range(3), repeat=r+1) if s[r] != cz]

def compatibles(s, t, r):
    if s[0] == t[0]: return False
    for i in range(r):
        if s[i] == t[i+1] or t[i] == s[i+1]: return False
    return True

def analyse(r, cz=0):
    S = etats(r, cz)
    adj = {s: [t for t in S if compatibles(s, t, r)] for s in S}
    col = {}; biparti = True; ncomp = 0
    for s0 in S:
        if s0 in col: continue
        ncomp += 1; col[s0] = 0; q = deque([s0])
        while q:
            s = q.popleft()
            for t in adj[s]:
                if t not in col: col[t] = 1 - col[s]; q.append(t)
                elif col[t] == col[s]: biparti = False
    return S, adj, col, biparti, ncomp

if __name__ == '__main__':
    for r in range(1, 7):
        S, adj, col, bip, nc = analyse(r)
        isoles = sum(1 for s in S if not adj[s])
        print(f"r={r} : {len(S)} états, {sum(len(v) for v in adj.values())//2} compatibilités, "
              f"{nc} composantes ({isoles} isolées), biparti={bip}")
