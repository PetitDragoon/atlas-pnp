"""CYC-0090, contradicteur, contrôle 1.

(a) L'énumération par paramétrage (outils_c) coïncide-t-elle avec l'énumération littérale du rédacteur ?
(b) Certificats à trois bits refaits avec un autre premier et un autre code : Psi = C2 (x) (3,4),
    (1,2)^(x)3, et témoins C2 (x) (1,2), C2 (x) (3,-1).
(c) Cohérence de la définition : termes réels = ceux à valeurs dans {0, +-1} ; points ; normalisation.
"""
import sys
import time

sys.path.insert(0, "../redaction")
import termes as red  # lecture seule, pour comparaison des ensembles

from outils_c import termes_param, mod, ecritures_courtes, exact, resout


def main():
    for n in range(1, 5):
        t0 = time.time()
        A = set(termes_param(n))
        B = set(red.termes(n))
        print(f"n={n} : paramétrage {len(A)} termes ; rédacteur {len(B)} ; ensembles égaux : {A == B} ;"
              f" points (support 1) : {sum(1 for t in A if sum(e is not None for e in t) == 1)} ; {time.time()-t0:.1f} s")
    T = termes_param(3)
    TM = [mod(t) for t in T]

    def C2(u):
        return 0 if (u & 3) == 0 else 1
    cibles = {
        "Psi = C2 (x) (3,4)": [C2(u) * (3 if u >> 2 == 0 else 4) for u in range(8)],
        "(1,2)^(x)3": [(2 if u & 1 else 1) * (2 if u & 2 else 1) * (2 if u & 4 else 1) for u in range(8)],
        "témoin C2 (x) (1,2)": [C2(u) * (1 if u >> 2 == 0 else 2) for u in range(8)],
        "témoin C2 (x) (3,-1)": [C2(u) * (3 if u >> 2 == 0 else -1) for u in range(8)],
    }
    for nom, f in cibles.items():
        t0 = time.time()
        r1, deux, trois = ecritures_courtes([x % 998244353 for x in f], TM)
        fe = [(x, 0) for x in f]
        from fractions import Fraction
        fe = [(Fraction(x), Fraction(0)) for x in f]
        ok = sum(1 for tr in trois if isinstance(resout(fe, [exact(T[j]) for j in sorted(tr)]), list))
        print(f"{nom} : {f} ; rang 1 : {len(r1)} ; écritures à 2 termes : {len(deux)} ; triplets : {len(trois)}"
              f" (revérifiés en exact : {ok}) ; {time.time()-t0:.1f} s")


if __name__ == "__main__":
    main()
