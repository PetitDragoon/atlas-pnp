"""Analyse des témoins SAT (lignes « 1-points : ... » d'un relevé) : recontrôle direct, influences
uniformes, biaisées et de Shapley, unate, densité sur les tranches [4n/9, n/2), mesure mu_(4/9),
et, en arité paire, préservation sous les 2520 (n=8) applications 2-à-1.

    python3 -B analyse_temoins.py relevé1.txt [relevé2.txt ...]
"""
import sys, os
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
from r3_mesures import applis_2_a_1, mineur


def depuis_points(pts):
    n = len(pts[0])
    f = [0] * (1 << n)
    for s in pts:
        f[sum(1 << i for i, c in enumerate(s) if c == "1")] = 1
    return f, n


for chemin in sys.argv[1:]:
    for ligne in open(chemin):
        if "1-points" not in ligne:
            continue
        f, n = depuis_points(ligne.split(":", 1)[1].split())
        print(f"== {os.path.basename(chemin)} : arité {n}", flush=True)
        print("   recontrôle direct :", K.est_symetrie(f, n), "; unate :", K.est_unate(f, n))
        for p in (Fraction(1, 4), Fraction(4, 9), Fraction(1, 2)):
            inf = K.influences(f, n, p)
            print(f"   p={p} : max {float(max(inf)):.4f}, totale {float(sum(inf)):.4f}")
        sh = K.influences(f, n)
        print(f"   Shapley : max {float(max(sh)):.4f}, totale {float(sum(sh)):.4f}, valeurs {[str(v) for v in sh]}")
        q = Fraction(4, 9)
        mq = sum(q ** bin(x).count("1") * (1 - q) ** (n - bin(x).count("1")) for x in range(1 << n) if f[x])
        dens = {}
        for k in range(n + 1):
            if 9 * k >= 4 * n and 2 * k < n:
                pts = [x for x in range(1 << n) if bin(x).count("1") == k]
                dens[k] = Fraction(sum(f[x] for x in pts), len(pts))
        print(f"   mu_(4/9)(f) = {float(mq):.4f} (borne démontrée >= 0,2) ; densité par tranche [4n/9, n/2) : { {k: str(v) for k, v in dens.items()} }")
        if n % 2 == 0:
            pis = applis_2_a_1(n)
            infl = [Fraction(len(K.pivots(f, n, i)), 2 ** (n - 1)) for i in range(n)]
            for tau in (Fraction(1, 4), Fraction(1, 8)):
                res = []
                for i in range(n):
                    if infl[i] >= Fraction(1, 4):
                        bon = 0
                        for pi in pis:
                            g, m = mineur(f, n, pi)
                            if Fraction(len(K.pivots(g, m, pi[i])), 2 ** (m - 1)) >= tau:
                                bon += 1
                        res.append((i + 1, round(bon / len(pis), 3)))
                print(f"   2-à-1 ({len(pis)} applications), delta=1/4, tau={tau} : Pr par coordonnée {res}")
