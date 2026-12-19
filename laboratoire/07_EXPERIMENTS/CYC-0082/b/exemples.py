"""Exemples limites de l'énoncé (CYC-0082, explorateur B).
    python3 -B exemples.py
"""
from collections import Counter
import noyau as N, recompte as RC, mesures as M

def ligne(nom, t, n):
    c = N.pivots_par_poids(t, n)
    u = [N.influence_biaisee(ci, n, 0.5) for ci in c]
    ph = [N.influence_shapley(ci, n, exacte=True) for ci in c]
    print(f"{nom} : symétrie={N.est_symetrie(t, n)} · Inf uniformes {u} · Shapley {[str(x) for x in ph]} · fixation {M.fixation_min(t, n)}")

if __name__ == "__main__":
    for n in (3, 5, 7):
        ligne(f"majorité {n}", N.majorite(n), n)
    # symétries non unates d'arité 5 : coordonnées où la monotonie échoue
    nu = []
    for t in RC.tables_pliees_idempotentes(5):
        if N.est_symetrie(t, 5) and not N.est_unate(t, 5):
            nu.append(t)
    cnt = Counter(len(N.coordonnees_non_monotones(t, 5)) for t in nu)
    print(f"arité 5 : {len(nu)} symétries non unates ; nombre de coordonnées non monotones -> effectif : {dict(sorted(cnt.items()))}")
    ex = nu[0]
    print(f"   premier exemple (ordre d'énumération) : table {''.join(map(str, ex))}, coordonnées non monotones "
          f"{[i + 1 for i in N.coordonnees_non_monotones(ex, 5)]}")
    ap = [1 ^ (bin(x & 7).count('1') & 1) for x in range(32)]; ap[0], ap[31] = 0, 1
    ligne("anti-parité de x1,x2,x3 corrigée en 0 et 1 (arité 5)", ap, 5)
    print(f"   coordonnées non monotones : {[i + 1 for i in N.coordonnees_non_monotones(ap, 5)]}")
    # coordonnée fictive
    m5d = [int(2 * bin(x & 31).count('1') > 5) for x in range(64)]
    ligne("majorité 5 + 1 coordonnée fictive (arité 6)", m5d, 6)
