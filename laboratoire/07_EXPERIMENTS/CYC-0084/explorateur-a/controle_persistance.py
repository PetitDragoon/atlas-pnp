#!/usr/bin/env python3
"""CYC-0084 A : la condition m >= d, une fois atteinte, reste vraie (condition suffisante analytique)."""
import math
from fractions import Fraction
from controle_theta import param, first_n
for c, b in [(1,Fraction(1,4)),(1,Fraction(1,2)),(1,Fraction(3,4)),(1,Fraction(9,10)),(1,Fraction(99,100)),
             (10,Fraction(1,4)),(1000,Fraction(1,4)),(Fraction(3,2),Fraction(1,4)),(1,1),(Fraction(3,2),1),(2,1),(3,1)]:
    bf = float(b); cf = float(c)
    nstar = math.ceil(1/(2**(bf/4)-1))
    n1 = next(n for n in range(2, 5000) if bf*n >= math.log2(cf*n*(n**3/2+n+2)))
    n0 = first_n(c, b, 5000)
    gap = [n for n in range(n0, max(n1, nstar)+1) if param(n, c, b)[1] < param(n, c, b)[3]]
    print(f"c={c} beta={b}: n0={n0}, cond. suff. des n1={n1}, rapport croissant des n*={nstar}, trous entre n0 et max(n1,n*) : {gap}")
