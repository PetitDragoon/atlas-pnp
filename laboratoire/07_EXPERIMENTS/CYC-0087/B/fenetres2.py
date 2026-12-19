# CYC-0087, explorateur B : fenêtres « z + bloc de b colonnes consécutives + une colonne libre ».
import sys
from ns_orbites import graphe, resoudre_graphe
p = 1000003
def couvrable(cs, n, b, libres):
    cs = set(cs)
    for m in range(n):
        reste = cs - {(m+j) % n for j in range(b)}
        if len(reste) <= libres: return True
    return False
for (k, r, b, l) in [tuple(map(int, a.split(","))) for a in sys.argv[1:]]:
    n = 2*k+1; z = n*(r+1)
    N, E, adj, rot, ref = graphe(k, r)
    pred = lambda S: couvrable({x % n for x in S if x != z}, n, b, l)
    res = resoudre_graphe(N, E, adj, [rot, ref], p, 5, "", verbose=False, fenetre=pred)
    d = next((d for d, *_, ok in res if ok), None)
    print(f"G_{{{k},{r}}} z + {b} colonnes consécutives + {l} colonne(s) libre(s) : degré {d if d else '> 5'}", flush=True)
