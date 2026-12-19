"""O2 · Préservation de l'influence sous les mineurs 2-à-1 (CYC-0082, explorateur B).

Mineur 2-à-1 au sens de Banakh et Michno (§3.2) : pi : [2n] -> [n] avec |pi^{-1}(k)| = 2 pour tout k, tiré
uniformément ; f^pi(y) = f(x) avec x_i = y_{pi(i)}. L'influence de pi(i) dans f^pi ne dépend que de
l'appariement (pas de la numérotation des classes) : on énumère les (2n-1)!! appariements, qui ont tous
la même probabilité.

Pour une symétrie d'arité paire 8 (témoins SAT tirés avec des graines différentes, plus des familles
nommées), on mesure pour chaque coordonnée i d'influence >= delta la proportion d'appariements où
Inf_{pi(i)}[f^pi] >= tau, sous mu_{1/2} et sous Phi.

    python3 -B deux_a_un.py
"""
import random
import noyau as N, mesures as M, extremes as E


def preservation(t, n, delta, tau, loi):
    m = n // 2
    pis = list(M.mineurs_2_a_1(n))
    c = N.pivots_par_poids(t, n)
    inf = [N.influence_biaisee(ci, n, 0.5) if loi == "p=0.5" else N.influence_shapley(ci, n) for ci in c]
    res = {}
    mineurs = []
    for pi in pis:
        g = M.mineur(t, n, pi, m)
        cg = N.pivots_par_poids(g, m)
        ig = [N.influence_biaisee(ci, m, 0.5) if loi == "p=0.5" else N.influence_shapley(ci, m) for ci in cg]
        mineurs.append((pi, ig))
    for i in range(n):
        if inf[i] >= delta:
            ok = sum(1 for pi, ig in mineurs if ig[pi[i]] >= tau)
            res[i] = (round(inf[i], 4), ok / len(pis))
    return res


def temoin_aleatoire(n, graine):
    """Une symétrie d'arité n tirée par CaDiCaL avec une graine, phases initiales aléatoires
    (contrainte ajoutée : f(x) = b_x pour un petit ensemble aléatoire de points, relâchée si UNSAT)."""
    rnd = random.Random(graine)
    for k in (12, 8, 4, 0):
        e = E.Enc(n)
        for x in rnd.sample(range(1, (1 << (n - 1))), k):
            e.ajoute([x if rnd.random() < 0.5 else -x])
        st, t, tr, nc = E.resout_cegar(n, e)
        if st == "SAT":
            return t
    return None


if __name__ == "__main__":
    n = 8
    familles = {
        "majorité 7 + 1 fictive": [int(2 * bin(x & 127).count("1") > 7) for x in range(1 << n)],
        "dictateur": [x & 1 for x in range(1 << n)],
    }
    # anti-parité corrigée sur 3 coordonnées
    ap = [1 ^ (bin(x & 7).count("1") & 1) for x in range(1 << n)]
    ap[0], ap[(1 << n) - 1] = 0, 1
    familles["anti-parité de 3 coordonnées, corrigée en 0 et 1"] = ap
    for g in range(6):
        t = temoin_aleatoire(n, g)
        if t:
            familles[f"témoin SAT graine {g}"] = t
    for nom, t in familles.items():
        ok = N.est_symetrie(t, n)
        print(f"{nom} : symétrie={ok} unate={N.est_unate(t, n)}")
        for loi, d, ta in (("p=0.5", 0.2, 0.1), ("Phi", 0.1, 0.05)):
            r = preservation(t, n, d, ta, loi)
            if r:
                pmin = min(v[1] for v in r.values())
                print(f"   {loi} : coordonnées d'influence >= {d} : {r} ; proportion minimale d'appariements où "
                      f"l'influence reste >= {ta} : {pmin:.3f}")
            else:
                print(f"   {loi} : aucune coordonnée d'influence >= {d}")
