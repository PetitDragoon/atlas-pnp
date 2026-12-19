"""Contradicteur CYC-0089 : encadrement de ln(D/c)/x pour r = 2, Q = 256, R = 64 (exact, Fraction)."""
from fractions import Fraction as F
from math import comb, log
r, Q, R = 2, 256, 64
x = R*R/Q
p = F(r-1, 2*r)
W = [comb(Q, j) * p**j * (1-p)**(Q-j) for j in range(Q+1)]
fen = min(1 - sum(W[j] for j in range(a, a+R) if 0 <= j <= Q) for a in range(0, Q-R+2))
rho = F(sum(comb(2*Q, k) for k in range(Q+R, 2*Q+1)), 4**Q)
bp = F(sum(comb(Q, k) for k in range(R, Q+1)), 2**Q) / 2
haut = min(fen, bp)
print("x =", x, " ln(D/c)/x dans [", -log(float(haut))/x, ",", -log(float(rho))/x, "]")
