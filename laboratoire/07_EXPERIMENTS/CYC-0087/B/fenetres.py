# CYC-0087, explorateur B : où vit la réfutation de degré 5 sur Q (mod grand p) ?
# On ne pose que les équations dont les sommets tiennent dans une « fenêtre ».
import sys
from ns_orbites import graphe, resoudre_graphe
p = 1000003
def essai(k, r, nom, pred, dmax=5):
    N, E, adj, rot, ref = graphe(k, r)
    res = resoudre_graphe(N, E, adj, [rot, ref], p, dmax, f"G_{k},{r}", verbose=False, fenetre=pred)
    d = next((d for d, *_, ok in res if ok), None)
    print(f"G_{{{k},{r}}} fenêtre « {nom} » : réfutation au degré {d if d else '> %d' % dmax}", flush=True)
for k, r in [(2, 1), (2, 2), (3, 2)]:
    n = 2*k+1; z = n*(r+1)
    col = lambda x: None if x == z else x % n
    def deux_colonnes(S):
        cs = sorted({col(x) for x in S if x != z})
        if len(cs) <= 1: return True
        if len(cs) == 2: return (cs[1]-cs[0]) % n in (1, n-1)
        return False
    def trois_colonnes(S):
        cs = {col(x) for x in S if x != z}
        return any(cs <= {m % n, (m+1) % n, (m+2) % n} for m in range(n))
    essai(k, r, "contient z", lambda S: z in S)
    essai(k, r, "z exclu", lambda S: z not in S)
    essai(k, r, "z + deux colonnes voisines", lambda S: deux_colonnes(S))
    essai(k, r, "z + trois colonnes consécutives", lambda S: trois_colonnes(S))
