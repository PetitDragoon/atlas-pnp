"""Convertit un témoin *.dual.json (variables nommées) au format texte de dual.c.
Usage : python3 -I vers_texte.py temoin.dual.json sortie.txt [Dm]
Dm par défaut : D - 2 (le témoin au degré D interdit tout certificat de degré D).
Sur Q, les valeurs sont multipliées par le ppcm des dénominateurs (contrôle exact sur Z).
"""
import sys
import json
from fractions import Fraction
from math import lcm

data = json.load(open(sys.argv[1]))
n, p, D = data["n"], data["p"], data["D"]
Dm = int(sys.argv[3]) if len(sys.argv) > 3 else D - 2
N = data.get("N", n + 1)


def idx(v):
    t, a, b = v
    if t == "x":
        assert 0 <= a < N and 0 <= b < n
        return a * n + b
    assert t == "y" and 0 <= a < n and 0 <= b < N
    return N * n + a * N + b


vals = []
for mon, c in data["L"]:
    c = Fraction(c[0], c[1]) if isinstance(c, list) else Fraction(c)
    vals.append(([idx(v) for v in mon], c))
den = 1
if p == 0:
    for _, c in vals:
        den = lcm(den, c.denominator)
with open(sys.argv[2], "w") as fh:
    fh.write(f"{n} {p} {Dm} {len(vals)} {N}\n")
    for m, c in vals:
        if p == 0:
            v = c * den
            assert v.denominator == 1
            v = int(v)
        else:
            assert c.denominator == 1
            v = int(c) % p
        fh.write(f"{v} {len(m)} " + " ".join(map(str, m)) + "\n")
print(f"{sys.argv[2]} : support {len(vals)}, dénominateur commun {den}, Dm = {Dm}")
