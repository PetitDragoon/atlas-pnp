"""O2 · Mesures d'influence sur toutes les symétries des arités 5 et 6 (CYC-0082, explorateur B).

Pour chaque symétrie pliée et idempotente : influences sous mu_{1/2}, mu_{0.3}, mu_{0.1} et sous la loi de
Shapley Phi ; influence maximale, influence totale, nombre de coordonnées d'influence >= delta ;
plus petite affectation fixante ; unaté ; préservation sous les mineurs 2-à-1 (arité 6 -> 3).

    python3 -B mesures.py 5
    python3 -B mesures.py 6
"""
import itertools, sys, time
import noyau as N
import recompte as RC

LOIS = (("p=0.5", 0.5), ("p=0.3", 0.3), ("p=0.1", 0.1), ("Phi", None))
DELTAS = (0.1, 0.2, 0.3, 0.4)


def tables(n):
    if n <= 5:
        for t in RC.tables_pliees_idempotentes(n):
            if N.est_symetrie(t, n):
                yield t
        return
    cnf = N.cnf_pliee(n, N.clauses_preservation(n))
    nv = (1 << (n - 1)) - 1
    par_der = [[] for _ in range(nv + 1)]
    for c in cnf:
        par_der[max(abs(l) for l in c)].append(c)
    val = [None] * (nv + 1)

    def rec(v):
        if v > nv:
            yield N.table_depuis_modele({k: val[k] for k in range(1, nv + 1)}, n)
            return
        for b in (False, True):
            val[v] = b
            if all(any((val[abs(l)] if l > 0 else not val[abs(l)]) for l in c) for c in par_der[v]):
                yield from rec(v + 1)
        val[v] = None

    yield from rec(1)


def influences(t, n):
    c = N.pivots_par_poids(t, n)
    out = {}
    for nom, p in LOIS:
        out[nom] = [N.influence_shapley(ci, n) if p is None else N.influence_biaisee(ci, n, p) for ci in c]
    return out


def fixation_min(t, n):
    """Plus petite taille d'une affectation partielle qui fixe la valeur de f."""
    for k in range(n + 1):
        for S in itertools.combinations(range(n), k):
            m = sum(1 << i for i in S)
            libres = [i for i in range(n) if not m >> i & 1]
            for vals in range(1 << k):
                v = 0
                for idx, i in enumerate(S):
                    if vals >> idx & 1:
                        v |= 1 << i
                vus = set()
                for sub in range(1 << len(libres)):
                    x = v
                    for idx, i in enumerate(libres):
                        if sub >> idx & 1:
                            x |= 1 << i
                    vus.add(t[x])
                    if len(vus) > 1:
                        break
                if len(vus) == 1:
                    return k
    return n


def mineurs_2_a_1(n2):
    """Tous les appariements de [n2] (n2 pair), sous forme de liste pi : coordonnée -> classe."""
    def rec(reste):
        if not reste:
            yield []
            return
        a = reste[0]
        for k in range(1, len(reste)):
            b = reste[k]
            for r in rec(reste[1:k] + reste[k + 1:]):
                yield [(a, b)] + r
    for paires in rec(list(range(n2))):
        pi = [0] * n2
        for cl, (a, b) in enumerate(paires):
            pi[a] = pi[b] = cl
        yield pi


def mineur(t, n, pi, m):
    """f^pi(y) = f(x) avec x_i = y_{pi(i)}."""
    out = []
    for y in range(1 << m):
        x = 0
        for i in range(n):
            if y >> pi[i] & 1:
                x |= 1 << i
        out.append(t[x])
    return out


def resume(n):
    t0 = time.time()
    stats = {nom: {"minmax": (9, None), "maxtot": (-1, None), "maxtot_sur_n": 0} for nom, _ in LOIS}
    nb_infl = {nom: {d: 0 for d in DELTAS} for nom, _ in LOIS}
    nb = 0
    preserv = []          # (proba minimale, f, i) pour n pair
    pis = list(mineurs_2_a_1(n)) if n % 2 == 0 else []
    for t in tables(n):
        nb += 1
        inf = influences(t, n)
        for nom, _ in LOIS:
            v = inf[nom]
            mx, tot = max(v), sum(v)
            if mx < stats[nom]["minmax"][0]:
                stats[nom]["minmax"] = (mx, t)
            if tot > stats[nom]["maxtot"][0]:
                stats[nom]["maxtot"] = (tot, t)
            for d in DELTAS:
                nb_infl[nom][d] = max(nb_infl[nom][d], sum(1 for x in v if x >= d))
        if pis:
            u = inf["p=0.5"]
            for i in range(n):
                if u[i] >= 0.2:
                    ok = 0
                    for pi in pis:
                        g = mineur(t, n, pi, n // 2)
                        ci = N.pivots_par_poids(g, n // 2)[pi[i]]
                        if N.influence_biaisee(ci, n // 2, 0.5) >= 0.2:
                            ok += 1
                    preserv.append((ok / len(pis), t, i))
    print(f"arité {n} : {nb} symétries ({time.time() - t0:.0f} s)")
    for nom, _ in LOIS:
        mm, tm = stats[nom]["minmax"]
        mt, tt = stats[nom]["maxtot"]
        print(f"  {nom:6s} : influence maximale minimale {mm:.4f} ; influence totale maximale {mt:.4f} ; "
              f"nombre maximal de coordonnées d'influence >= δ : " +
              ", ".join(f"δ={d}: {nb_infl[nom][d]}" for d in DELTAS))
        print(f"           témoin minmax {''.join(map(str, tm))} · fixation {fixation_min(tm, n)} · unate {N.est_unate(tm, n)}"
              f" · recontrôle {N.est_symetrie(tm, n)} · influences {[round(x, 4) for x in influences(tm, n)[nom]]}")
        print(f"           témoin maxtot {''.join(map(str, tt))} · unate {N.est_unate(tt, n)} · recontrôle {N.est_symetrie(tt, n)}"
              f" · influences {[round(x, 4) for x in influences(tt, n)[nom]]}")
    if preserv:
        preserv.sort(key=lambda z: z[0])
        p, t, i = preserv[0]
        print(f"  mineurs 2-à-1 (arité {n} -> {n // 2}, {len(pis)} appariements) : pour toute coordonnée i d'influence "
              f"uniforme >= 0.2 ({len(preserv)} couples (f, i)), proportion minimale d'appariements où Inf_pi(i)[f^pi] >= 0.2 : "
              f"{p:.3f} (témoin {''.join(map(str, t))}, i = {i})")
        print(f"  répartition : {sorted(set(round(z[0], 3) for z in preserv))[:12]} ...")
    return stats


if __name__ == "__main__":
    resume(int(sys.argv[1]))
