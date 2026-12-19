"""R3 : influences de toutes les symétries pliées idempotentes aux arités 5 et 6 (énumération
complète), préservation sous les mineurs 2-à-1 à l'arité 6, exemples limites.

    python3 -B r3_mesures.py
"""
import itertools, os, sys, time
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from r2_recompte import enumerer_brut, enumerer_propagation

PS = [Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(4, 9), Fraction(1, 2)]
DELTAS = [Fraction(1, 10), Fraction(1, 5), Fraction(3, 10)]


def profil_mesures(f, n):
    m = {}
    for p in PS:
        inf = K.influences(f, n, p)
        m[f"p={p}"] = (sum(inf), max(inf), inf)
    sh = K.influences(f, n)
    m["Shapley"] = (sum(sh), max(sh), sh)
    return m


def taille_fixante(f, n):
    """Plus petite affectation partielle qui fixe la valeur de f."""
    for t in range(n + 1):
        for S in itertools.combinations(range(n), t):
            for vals in itertools.product((0, 1), repeat=t):
                v = set()
                for x in range(1 << n):
                    if all((x >> i & 1) == b for i, b in zip(S, vals)):
                        v.add(f[x])
                        if len(v) > 1:
                            break
                if len(v) == 1:
                    return t
    return n


def applis_2_a_1(n2):
    """Toutes les applications [2m] -> [m] dont chaque fibre a deux éléments."""
    m = n2 // 2
    res = []
    def rec(i, pi, cnt):
        if i == n2:
            res.append(tuple(pi)); return
        for j in range(m):
            if cnt[j] < 2:
                cnt[j] += 1; pi.append(j)
                rec(i + 1, pi, cnt)
                pi.pop(); cnt[j] -= 1
    rec(0, [], [0] * m)
    return res


def mineur(f, n, pi):
    m = max(pi) + 1
    g = []
    for y in range(1 << m):
        x = 0
        for i in range(n):
            if y >> pi[i] & 1:
                x |= 1 << i
        g.append(f[x])
    return g, m


def resume(fonctions, n, nom):
    print(f"== Arité {n} : {len(fonctions)} symétries ({nom}) ==", flush=True)
    clefs = [f"p={p}" for p in PS] + ["Shapley"]
    donnees = [profil_mesures(f, n) for f in fonctions]
    for c in clefs:
        tot = [d[c][0] for d in donnees]
        mx = [d[c][1] for d in donnees]
        imin = min(range(len(mx)), key=lambda k: mx[k])
        print(f"  {c:9s} influence totale : min {float(min(tot)):.4f} max {float(max(tot)):.4f} ; "
              f"influence max : min {float(min(mx)):.4f} max {float(max(mx)):.4f} "
              f"(témoin du min : unate={K.est_unate(fonctions[imin], n)[0]}, "
              f"influences {[round(float(v), 4) for v in donnees[imin][c][2]]})", flush=True)
        for dl in DELTAS:
            nb = [sum(1 for v in d[c][2] if v >= dl) for d in donnees]
            print(f"      nb de coordonnées d'influence >= {dl} : min {min(nb)} max {max(nb)}", flush=True)
    # non unates : plus petite influence max
    nu = [k for k, f in enumerate(fonctions) if not K.est_unate(f, n)[0]]
    if nu:
        for c in ("p=1/2", "Shapley"):
            k = min(nu, key=lambda k: donnees[k][c][1])
            print(f"  non unates, {c} : plus petite influence max {float(donnees[k][c][1]):.4f}, "
                  f"coordonnées mixtes {K.est_unate(fonctions[k], n)[1]}", flush=True)
    return donnees


def preservation(fonctions, n, delta=Fraction(1, 4), tau=Fraction(1, 4)):
    """Pour chaque symétrie et chaque coordonnée i d'influence uniforme >= delta :
    Pr_pi [ Inf_{pi(i)}(f^pi) >= tau ], pi 2-à-1 uniforme. Rend le minimum sur (f, i)."""
    pis = applis_2_a_1(n)
    pire = (2, None, None)
    hist = {}
    for f in fonctions:
        infl = [Fraction(len(K.pivots(f, n, i)), 2 ** (n - 1)) for i in range(n)]
        cibles = [i for i in range(n) if infl[i] >= delta]
        if not cibles:
            hist["aucune coordonnée >= delta"] = hist.get("aucune coordonnée >= delta", 0) + 1
            continue
        bons = {i: 0 for i in cibles}
        for pi in pis:
            g, m = mineur(f, n, pi)
            ig = [Fraction(len(K.pivots(g, m, j)), 2 ** (m - 1)) for j in range(m)]
            for i in cibles:
                if ig[pi[i]] >= tau:
                    bons[i] += 1
        for i in cibles:
            pr = Fraction(bons[i], len(pis))
            hist[pr] = hist.get(pr, 0) + 1
            if pr < pire[0]:
                pire = (pr, f, i)
    return pire, hist, len(pis)


def main():
    t0 = time.time()
    _, f5 = enumerer_brut(5)
    resume(f5, 5, "énumération brute")
    _, c6, s6 = enumerer_propagation(6)
    f6 = [K.valeurs_depuis_modele(s, 6) for s in s6]
    assert len(f6) == c6
    resume(f6, 6, "énumération à propagation")
    print(f"  durée {time.time() - t0:.0f} s", flush=True)

    print("== Préservation sous les mineurs 2-à-1 aléatoires, arité 6 -> 3, loi uniforme ==", flush=True)
    for delta, tau in ((Fraction(1, 4), Fraction(1, 4)), (Fraction(1, 4), Fraction(1, 2))):
        pire, hist, npi = preservation(f6, 6, delta, tau)
        print(f"  delta={delta}, tau={tau} : {npi} applications 2-à-1 ; min_(f,i) Pr = {pire[0]} ; "
              f"répartition {sorted(((str(k), v) for k, v in hist.items()), key=str)}", flush=True)
        if pire[1] is not None:
            print(f"     témoin : coordonnée {pire[2] + 1}, unate={K.est_unate(pire[1], 6)[0]}, "
                  f"1-points {' '.join(K.table(pire[1], 6))}", flush=True)

    print("== Exemples limites ==", flush=True)
    for n in (3, 5, 7):
        M = K.majorite(n)
        print(f"  Maj{n} : symétrie {K.est_symetrie(M, n)} ; Inf uniforme {[str(Fraction(len(K.pivots(M, n, i)), 2 ** (n - 1))) for i in range(n)][0]} ; "
              f"Shapley {[str(v) for v in K.influences(M, n)][0]} ; Inf^(4/9) {float(K.influence_p(M, n, 0, Fraction(4, 9))):.4f} ; "
              f"Pr_(4/9)[f=1] {float(sum(Fraction(4, 9) ** bin(x).count('1') * Fraction(5, 9) ** (n - bin(x).count('1')) for x in range(1 << n) if M[x])):.4f}", flush=True)
    # non unates d'arité 5
    nu = [f for f in f5 if not K.est_unate(f, 5)[0]]
    mixtes = {}
    for f in nu:
        m = tuple(K.est_unate(f, 5)[1])
        mixtes[m] = mixtes.get(m, 0) + 1
    print(f"  arité 5 : {len(nu)} non unates ; ensembles de coordonnées mixtes (coordonnées 0..4) : {sorted(mixtes.items())}", flush=True)
    f = nu[0]
    print(f"     exemple : 1-points {' '.join(K.table(f, 5))} ; mixtes {K.est_unate(f, 5)[1]} ; "
          f"Inf uniformes {[str(Fraction(len(K.pivots(f, 5, i)), 16)) for i in range(5)]}", flush=True)
    # affectation fixante minimale = 3 = ceil(5/2) : influences max de ces symétries
    fix = [(taille_fixante(f, 5), f) for f in f5]
    t3 = [f for t, f in fix if t == 3]
    mx = [max(Fraction(len(K.pivots(f, 5, i)), 16) for i in range(5)) for f in t3]
    print(f"  arité 5 : tailles fixantes {sorted(set(t for t, _ in fix))} ; {len(t3)} symétries de taille fixante 3 ; "
          f"leur influence max uniforme va de {min(mx)} à {max(mx)}", flush=True)
    fix6 = {}
    for f in f6:
        t = taille_fixante(f, 6)
        fix6.setdefault(t, []).append(max(Fraction(len(K.pivots(f, 6, i)), 32) for i in range(6)))
    print(f"  arité 6 : par taille fixante, plus petite influence max uniforme : "
          f"{ {t: str(min(v)) for t, v in sorted(fix6.items())} } ; effectifs { {t: len(v) for t, v in sorted(fix6.items())} }", flush=True)
    # coordonnée fictive
    g = [K.majorite(5)[x & 31] for x in range(64)]
    print(f"  Maj5 plus une coordonnée fictive (arité 6) : symétrie {K.est_symetrie(g, 6)} ; "
          f"Inf uniformes {[str(Fraction(len(K.pivots(g, 6, i)), 32)) for i in range(6)]}", flush=True)
    fict = sum(1 for f in f6 if any(not K.pivots(f, 6, i) for i in range(6)))
    print(f"  arité 6 : {fict} symétries ont au moins une coordonnée fictive", flush=True)


if __name__ == "__main__":
    main()
