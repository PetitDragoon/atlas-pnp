#!/usr/bin/env python3
"""CYC-0084 A : controle du majorant analytique au cas beta = 1 (theoreme B)."""
import math, sys
from fractions import Fraction
sys.path.insert(0, '.')
from controle_theta import param, L_fine
KAPPA = 4 + math.log2(math.e)
def delta(n, c):
    c = float(c)
    return 1 - 1/c + (math.log2(c*n) - KAPPA)/(c*n) - (2*n + (n+3)/math.log(2))/2.0**min(n,1000)
for c in (1, Fraction(5,4), Fraction(3,2), Fraction(19,10)):
    bad = 0; first = None; firstq = None
    for n in range(15, 1000):
        a, m, p, d = param(n, c, 1)
        if m < d: continue
        Lp = L_fine(n, a, m)
        dl = delta(n, c)
        if Lp / 2.0**n > 1 - dl + 1e-12: bad += 1
        if dl > 0 and first is None: first = n
        if dl > 0 and p*dl >= math.log(4) and firstq is None: firstq = n
        if firstq is not None and not (dl > 0 and p*dl >= math.log(4)): bad += 1000
    print(f"c={c}: 1-delta majore L'/N ({bad} ecarts) ; delta>0 des n={first} ; exp(-p delta)<=1/4 des n={firstq} (sans retour jusqu'a 1199)")
    for n in (46, 64, 128, 256, 1024):
        a, m, p, d = param(n, c, 1)
        print(f"   n={n}: log2 exp(-p delta) = {-p*delta(n,c)/math.log(2):.1f}")
