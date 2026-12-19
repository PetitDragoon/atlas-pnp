# CYC-0091 explorateur C : graphe de transfert des colonnes H_r.
# Etat d'une colonne v : couleurs (c_0..c_r) de (v,0..r), z fixe a la couleur 3.
# s ~ t si c_0 != d_0, c_i != d_{i+1}, d_i != c_{i+1} (0<=i<r), et c_r, d_r != 3.
# Les 3-colorations de G_{k,r} (z=3) <-> marches fermees de longueur 2k+1 dans H_r.
import itertools, sys
from collections import deque

def etats(r):
    return [s for s in itertools.product((1,2,3), repeat=r+1) if s[r] != 3]

def compat(s, t, r):
    if s[0] == t[0]:
        return False
    for i in range(r):
        if s[i] == t[i+1] or t[i] == s[i+1]:
            return False
    return True

def bipartition(r):
    E = etats(r)
    adj = {s: [t for t in E if compat(s, t, r)] for s in E}
    cote = {}
    for s0 in E:
        if s0 in cote: continue
        cote[s0] = 0
        q = deque([s0])
        while q:
            s = q.popleft()
            for t in adj[s]:
                if t not in cote:
                    cote[t] = 1 - cote[s]; q.append(t)
                elif cote[t] == cote[s]:
                    return None, adj
    return cote, adj

def h_walk(s):
    """hauteur de la marche z=3, c_r, c_{r-1}, ..., c_0 en sautant les repetitions :
    somme des pas +-1 (mod 3) des transitions distinctes."""
    seq = [3] + list(reversed(s))
    tot = 0
    for a, b in zip(seq, seq[1:]):
        if a == b: continue
        tot += 1 if (b - a) % 3 == 1 else -1
    return tot

if __name__ == '__main__':
    for r in range(1, int(sys.argv[1]) + 1):
        cote, adj = bipartition(r)
        E = etats(r)
        if cote is None:
            print(r, 'NON biparti'); continue
        isol = sum(1 for s in E if not adj[s])
        # composantes
        comp = {}
        c = 0
        for s in E:
            if s in comp: continue
            comp[s] = c; q = [s]
            while q:
                x = q.pop()
                for y in adj[x]:
                    if y not in comp: comp[y] = c; q.append(y)
            c += 1
        # test : cote = f(h_walk mod 2 ? ) sur la grande composante
        ok = {}
        for s in E:
            if not adj[s]: continue
            key = (comp[s], h_walk(s) % 6)
            ok.setdefault(key, set()).add(cote[s])
        ambig = sum(1 for v in ok.values() if len(v) > 1)
        print(f"r={r} etats={len(E)} isoles={isol} composantes={c} biparti=oui ;"
              f" cote fonction de (comp, h mod 6) ambigus={ambig}")
