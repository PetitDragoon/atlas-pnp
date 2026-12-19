"""Témoin dual exact du lemme A.1 (Xie 2026) au degré 3d-1, sur Q, dans la convention de l'énoncé.

L(1) = 1 ; L(m) = prod_r T_{J_r} / (2)_t si m est admissible (à chaque étiquette occupée r, exactement une
variable de chaque mode, d'où un multi-indice J_r ; t = nombre d'étiquettes occupées) ; L(m) = 0 sinon.
On vérifie L(m * f_J) = 0 pour TOUT monôme m de degré <= 2d-1 (aucune restriction d'équilibre) et tout J :
c'est exactement « L nulle sur l'idéal tronqué au degré 3d-1 » (les produits m*f_J engendrent cet espace).
Usage : python3 -B temoin_L.py [noms des témoins]   (défaut : I3 W Wcomplete S unite3 W4)
        python3 -B temoin_L.py --negatif [noms]  (degré 3d : des violations sont attendues)
"""
import sys, time
from fractions import Fraction
from itertools import combinations_with_replacement
from commun import TEMOINS, variables, multi_indices, R

FF = [Fraction(1), Fraction(1, 2), Fraction(1, 2)]   # 1/(2)_t pour t = 0, 1, 2

def make_L(T, d):
    def L(m):
        par = {}
        for (t, a, r) in m:
            par.setdefault(r, []).append((t, a))
        val = Fraction(1)
        for r, lst in par.items():
            lst.sort()
            if [t for t, _ in lst] != list(range(d)):
                return Fraction(0)
            val *= T.get(tuple(a for _, a in lst), 0)
            if not val:
                return Fraction(0)
        return val * FF[len(par)]
    return L

def controle(nom, negatif=False):
    T, dims = TEMOINS[nom]()
    d = len(dims)
    L = make_L(T, d)
    V = variables(dims)
    Js = multi_indices(dims)
    t0 = time.time()
    tests = viol = 0
    denoms = set()
    for k in range(0, 2 * d + (1 if negatif else 0)):   # deg m <= 2d-1 (contrôle négatif : <= 2d)
        for m in combinations_with_replacement(V, k):
            Lm = L(m)
            if Lm: denoms.add(Lm.denominator)
            for J in Js:
                s = -T.get(J, 0) * Lm
                for r in range(R):
                    s += L(m + tuple((t, a, r) for t, a in enumerate(J)))
                tests += 1
                if s != 0:
                    viol += 1
    print(f"{nom:10s} d={d} format={dims}  L(1)={L(())}  couples (m,J) testés={tests}  violations={viol}"
          f"  dénominateurs de L={sorted(denoms)}  durée={time.time()-t0:.1f}s")
    return viol == 0 and L(()) == 1

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--negatif":
        # contrôle négatif : au degré 3d, L doit échouer (un certificat de degré 3d existe)
        for n in args[1:] or ["I3", "W"]:
            controle(n, negatif=True)
        sys.exit(0)
    noms = args or ["I3", "W", "Wcomplete", "S", "unite3", "W4"]
    ok = all([controle(n) for n in noms])
    print("VERDICT :", "témoin dual valable sur Q et sur F_p pour tout p impair (dénominateurs 1 et 2)" if ok else "ÉCHEC")
    sys.exit(0 if ok else 1)
