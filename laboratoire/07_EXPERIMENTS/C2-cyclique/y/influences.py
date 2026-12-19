"""Programme Y : influences exactes d'un témoin, sous la loi uniforme et sous μ_p.

Convention : Inf_i^(p)(f) = P_{x ~ μ_p}[ f(x) ≠ f(x ⊕ e_i) ], où μ_p tire chaque
coordonnée à 1 avec probabilité p (probabilité que la coordonnée i soit
pivot). L'influence de Fourier p-biaisée (f à valeurs ±1) vaut
4p(1−p) · Inf_i^(p) ; les deux coïncident pour p = 1/2.
Influence totale = somme sur i ; influence maximale = max sur i.

Format du témoin : celui de verifier_temoin.py (x1 = bit de poids fort).
Usage : python3 -B influences.py temoin.txt
"""
import sys
from fractions import Fraction


def main():
    t = "".join(open(sys.argv[1]).read().split())
    n = len(t).bit_length() - 1
    assert len(t) == 1 << n
    f = [int(ch) for ch in t]
    for p in (Fraction(1, 2), Fraction(4, 9)):
        q = 1 - p
        poids = [p ** w * q ** (n - w) for w in range(n + 1)]
        infl = []
        for i in range(n):
            e = 1 << (n - 1 - i)  # coordonnée x_{i+1}
            s = Fraction(0)
            for x in range(1 << n):
                if f[x] != f[x ^ e]:
                    s += poids[bin(x).count("1")]
            infl.append(s)
        tot = sum(infl)
        print(f"p={p} : influences={[str(v) for v in infl]}")
        print(f"p={p} : totale={tot} (≈ {float(tot):.6f}) ; maximale={max(infl)} (≈ {float(max(infl)):.6f})"
              f" ; Fourier 4p(1-p)·totale={4 * p * q * tot}")


main()
