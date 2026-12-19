"""Contradicteur CYC-0089 : reprise exacte (Fraction) du lemme 5 aux points ou les flottants
signalaient alpha < 1 avec k0 + j > Q (ou k0 - j < 0). Classe toutes les alertes."""
import math
from fractions import Fraction as F
from math import comb, exp, log

alertes = {"bord alpha=1 exact": 0, "vraie violation": 0}
verif = 0
ps = [F(1,1000), F(1,100), F(1,20), F(1,7), F(1,5), F(1,4), F(1,3), F(2,5), F(9,20), F(99,200), F(1,2), F(11,20), F(2,3), F(9,10), F(99,100), F(999,1000)]
for Q in range(1, 201):
    for p in ps:
        k0 = math.floor((Q+1)*p)
        for j in range(1, Q+2):
            ap = F(j) / ((Q+1)*(1-p))
            am = F(j) / ((Q+1)*p)
            for a, k in [(ap, k0+j), (am, k0-j)]:
                if a < 1:
                    verif += 1
                    if not (0 <= k <= Q):
                        alertes["vraie violation"] += 1
                        print("VIOLATION", Q, p, j)
                # flottant pres de 1
                elif a == 1:
                    alertes["bord alpha=1 exact"] += 1
            # inegalite (ii) exacte en log rationnel approche finement
            if ap < 1:
                b = lambda k: F(comb(Q, k)) * p**k * (1-p)**(Q-k)
                lhs = b(k0+j) / b(k0)
                expo = F(j*(j+1), 2) * (1/((1-ap)*(Q+1)*(1-p)) + 1/((Q+1)*p))
                if Q <= 60 and float(lhs) < exp(-float(expo))*(1-1e-12):
                    print("VIOLATION (ii)", Q, p, j)
print("controles alpha<1 :", verif, alertes)
