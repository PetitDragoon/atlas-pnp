"""CYC-0098 · B · vérification exacte d'un certificat, sans le solveur.

Lit un fichier *.cert.json (variables nommées ['x', i, k] ou ['y', k, j]), reconstruit les
équations f_{i,j} = sum_k x_{i,k} y_{k,j} - delta_{i,j} à partir de n seul, développe
sum g_{i,j} f_{i,j} monôme par monôme, en entiers modulo p (p premier) ou en fractions (p = 0),
et exige : somme = 1 exactement, et max deg(g_{i,j} f_{i,j}) <= D.
Usage : python3 -I verifier.py fichier.cert.json [p_cible]
  p_cible facultatif : réduit un certificat rationnel ou entier modulo p_cible.
"""
import sys
import json
import gzip
from fractions import Fraction


def lire_coef(c):
    if isinstance(c, list):
        return Fraction(c[0], c[1])
    return Fraction(c)


def main():
    ouvrir = gzip.open if sys.argv[1].endswith(".gz") else open
    data = json.load(ouvrir(sys.argv[1], "rt"))
    n, p, D = data["n"], data["p"], data["D"]
    if len(sys.argv) > 2:
        p = int(sys.argv[2])
    N = data.get("N", n + 1)

    def red(c):
        if p == 0:
            return c
        if c.denominator % p == 0:
            raise SystemExit("dénominateur divisible par p")
        return (c.numerator * pow(c.denominator, p - 2, p)) % p

    total = {}
    degmax = 0
    nb = 0
    for bloc in data["g"]:
        i, j = bloc["i"], bloc["j"]
        assert 0 <= i < N and 0 <= j < N
        # f_{i,j} comme liste de (monôme clé, coef)
        f = [((("x", i, k), ("y", k, j)), 1) for k in range(n)]
        if i == j:
            f.append(((), -1))
        for mon, c in bloc["termes"]:
            c = red(lire_coef(c))
            if c == 0:
                continue
            nb += 1
            m = tuple(tuple(v) for v in mon)
            for (v, a, b) in m:
                assert (v == "x" and 0 <= a < N and 0 <= b < n) or (v == "y" and 0 <= a < n and 0 <= b < N)
            for (fm, fc) in f:
                u = tuple(sorted(m + fm))
                degmax = max(degmax, len(u))
                val = total.get(u, 0) + c * fc
                if p:
                    val %= p
                if val == 0:
                    total.pop(u, None)
                else:
                    total[u] = val
    ok = (total == {(): 1})
    print(f"{sys.argv[1]} : n={n} corps={'Q' if p == 0 else 'F'+str(p)} termes={nb} "
          f"deg max g*f={degmax} (borne {D}) somme==1 : {ok}")
    if not ok or degmax > D:
        reste = list(total.items())[:5]
        print("ÉCHEC", reste)
        sys.exit(1)
    print("VÉRIFIÉ")


if __name__ == "__main__":
    main()
