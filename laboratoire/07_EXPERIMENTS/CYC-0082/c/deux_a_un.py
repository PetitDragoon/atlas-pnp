"""R3 · préservation de l'influence sous les mineurs 2-à-1 aléatoires (définition de Banakh–Michno :
pi : [2n] -> [n] uniforme parmi les applications 2-à-1 ; l'influence de f^pi ne dépend que du couplage).
Arité 6 : toutes les symétries (énumération) ; arité 8 : témoins SAT variés (hypothèses unitaires aléatoires),
chacun recontrôlé par énumération directe des 6^8 matrices.

    python3 -B deux_a_un.py 6
    python3 -B deux_a_un.py 8 NB_TEMOINS
"""
import os, random, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from noyau import *
import contraintes as K, cegar as G


def infl(f, n, mes):
    return influences_p(f, n, 0.5) if mes == "u" else influences_shapley(f, n)


def stats(f, n, cpl, mes, deltas=(0.1, 0.2, 0.3), taus=(0.05, 0.1)):
    """Pour chaque delta : |Sel|, Pr[pi(Sel f) ∩ Sel(f^pi) ≠ ∅] (Sel au même seuil),
    et pour chaque tau : min sur i ∈ Sel de Pr[Inf_{pi(i)} f^pi ≥ tau] (forme du lemme 3.6)."""
    inf = infl(f, n, mes)
    mins = []
    for c in cpl:
        pi = carte_de(c, n); g = mineur(f, n, pi, n // 2); mins.append((pi, infl(g, n // 2, mes)))
    out = {}
    for d in deltas:
        S = [i for i in range(n) if inf[i] >= d - 1e-12]
        sel = sum(any(ig[pi[i]] >= d - 1e-12 for i in S) for pi, ig in mins) / len(mins) if S else 0.0
        lem = {t: (min(sum(ig[pi[i]] >= t - 1e-12 for pi, ig in mins) / len(mins) for i in S) if S else None) for t in taus}
        out[d] = (len(S), sel, lem)
    return out, inf


def temoins(n, nb, graine=1):
    rnd = random.Random(graine); base = [list(c) for c in K.clauses(n)]; nv = (1 << (n - 1)) - 1
    vus = set(); res = []
    while len(res) < nb:
        hyp = [v if rnd.random() < 0.5 else -v for v in rnd.sample(range(1, nv + 1), rnd.randrange(5, 40))]
        s = G.resoudre(nv, base, "cadical", hyp)
        if s is None: continue
        f = K.table(s, n); h = tuple(f)
        if h in vus: continue
        vus.add(h); res.append(f)
    return res


def rapport(fs, n, titre):
    cpl = list(couplages(list(range(n))))
    print(f"\n{titre} : arité {n}, {len(fs)} fonctions, {len(cpl)} couplages", flush=True)
    for mes in ("u", "sh"):
        agg = {}
        for f in fs:
            o, _ = stats(f, n, cpl, mes)
            for d, (s, sel, lem) in o.items():
                a = agg.setdefault(d, {"vide": 0, "maxS": 0, "minsel": 1.0, "minlem": {t: 1.0 for t in lem}})
                if s == 0: a["vide"] += 1; continue
                a["maxS"] = max(a["maxS"], s); a["minsel"] = min(a["minsel"], sel)
                for t, v in lem.items(): a["minlem"][t] = min(a["minlem"][t], v)
        for d, a in agg.items():
            print(f"  loi {'uniforme' if mes == 'u' else 'Shapley'}, delta = {d} : Sel vide pour {a['vide']} ; max |Sel| = {a['maxS']} ; "
                  f"min Pr[pi(Sel) ∩ Sel(f^pi) ≠ ∅] = {a['minsel']:.3f} ; "
                  + " ; ".join(f"min_i Pr[Inf_pi(i) ≥ {t}] = {v:.3f}" for t, v in a["minlem"].items()), flush=True)


if __name__ == "__main__":
    n = int(sys.argv[1]); t0 = time.time()
    if n == 6:
        import enumere
        rapport(enumere.enumere(6), 6, "Toutes les symétries")
    else:
        nb = int(sys.argv[2]) if len(sys.argv) > 2 else 50
        fs = temoins(n, nb)
        ok = all(est_symetrie_rapide(f, n)[0] for f in fs[:10])
        print(f"témoins SAT : {len(fs)} ; recontrôle direct des 10 premiers : {ok}")
        import xnor3
        fs.append(xnor3.table_X(n - 3))
        rapport(fs, n, "Témoins SAT + X_{n-3}")
    print(f"({time.time() - t0:.0f} s)")
