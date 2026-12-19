"""Lit sortie_famille_alpha.txt et compare E aux orbites de Clifford
(groupe octaédral à 24 éléments) de 0 (directions élémentaires), de 2 et de 1+i."""
from fractions import Fraction as F
from test_clifford import orbit
E = set()
for l in open("sortie_famille_alpha.txt"):
    l = l.strip()
    if not l.startswith("alpha ="):
        continue
    v = l.split("=", 1)[1].split("triplet")[0].strip()
    if v == "infini":
        E.add("inf"); continue
    if " i" in v:
        re, im = v.replace(" i", "").split(" + ")
        E.add((F(re), F(im)))
    else:
        E.add((F(v), F(0)))
O0, O2, O1i = orbit((F(0), F(0))), orbit((F(2), F(0))), orbit((F(1), F(1)))
print(f"|E| = {len(E)} ; |orbite(0)| = {len(O0)}, |orbite(2)| = {len(O2)}, |orbite(1+i)| = {len(O1i)}")
print(f"E = orbite(0) U orbite(2) U orbite(1+i) : {E == (O0 | O2 | O1i)}")
print(f"orbite(4/3) disjointe de E : {not (orbit((F(4,3), F(0))) & E)}")
