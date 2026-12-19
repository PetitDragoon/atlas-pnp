"""Critère de Li, Lowenstein et Omar (2016, théorème 1.6) sur GF(2), codage de Bayer :
N(G) = 1 ssi G est couvert par des chemins de longueur 2 (définition 1.5).
On teste ce critère sur G_{k,r} = M_r(C_{2k+1}) par élimination sur GF(2).
Contrôles négatifs : graphes 3-coloriables (C_5, G_{k,r} privé d'une arête)."""
import sys, itertools

def mycielski(k, r):
    n = 2*k+1; Z = (r+1)*n; E = set()
    vid = lambda v, i: i*n+v
    for v in range(n):
        w = (v+1) % n
        E.add(frozenset((vid(v,0), vid(w,0))))
        for i in range(r):
            E.add(frozenset((vid(v,i), vid(w,i+1)))); E.add(frozenset((vid(w,i), vid(v,i+1))))
        E.add(frozenset((Z, vid(v,r))))
    return Z+1, E

def couvert(N, E):
    adj = {u: set() for u in range(N)}
    for e in E:
        a, b = tuple(e); adj[a].add(b); adj[b].add(a)
    chemins = [(i, j, kk) for j in range(N) for i, kk in itertools.combinations(sorted(adj[j]), 2)]
    lignes = {}
    def ajoute(cle, idx):
        lignes[cle] = lignes.get(cle, 0) ^ (1 << idx)
    c = 0
    for idx, (i, j, kk) in enumerate(chemins):
        ajoute(('e', frozenset((i, j))), idx); ajoute(('e', frozenset((j, kk))), idx)
        if frozenset((i, kk)) not in E:
            ajoute(('n', frozenset((i, kk))), idx)
        if j < min(i, kk) or j > max(i, kk):
            c |= 1 << idx
    # c hors de l'espace des lignes  <=>  il existe x avec A x = 0 et c.x = 1
    base = {}
    for v in lignes.values():
        while v:
            p = v.bit_length()-1
            if p in base: v ^= base[p]
            else: base[p] = v; break
    v = c
    while v:
        p = v.bit_length()-1
        if p in base: v ^= base[p]
        else: return True
    return False

if __name__ == "__main__":
    K, R = int(sys.argv[1]), int(sys.argv[2])
    for k in range(1, K+1):
        for r in range(1, R+1):
            N, E = mycielski(k, r)
            e0 = next(iter(E))
            print(f"G_{{{k},{r}}} : couvert = {couvert(N, E)} ; privé d'une arête : {couvert(N, E - {e0})}")
    C5 = {frozenset((v, (v+1) % 5)) for v in range(5)}
    print("C_5 (3-coloriable) :", couvert(5, C5))
    W5 = C5 | {frozenset((v, 5)) for v in range(5)}
    print("roue W_5 (exemple 1.7, attendu True) :", couvert(6, W5))
