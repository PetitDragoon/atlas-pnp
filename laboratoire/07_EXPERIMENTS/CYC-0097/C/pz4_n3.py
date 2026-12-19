"""P(Z4), n = 3 : rails parmi le vide, les singletons et les paires (11 éléments), exhaustif."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product
from semirings import D_of
from atteinte_nu import PZm
S = PZm(4)
E = [x for x in S.E if bin(x).count('1') <= 2]
best = 0
for z in product(E, repeat=6):
    d = len(D_of(S, 3, z))
    if d > best:
        best = d
print(len(E), "éléments ; max|D| n=3 =", best)
