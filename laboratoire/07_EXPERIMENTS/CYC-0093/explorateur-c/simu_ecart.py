"""Simulation (non exacte) du lemme d'ecart : V_i = delta_i - d_i, delta_i ~ Exp(lam) iid.
P[max - second max > c] >= exp(-lam c)."""
import random, math
random.seed(3)
for d in ([0,0,0,0], [0,1,2,5], [0,0.1,3,3,3,3,10], [5,5,5]):
    for lam, c in ((1,0.5),(2,1),(0.5,3)):
        T=200000; ok=0
        for _ in range(T):
            V=sorted((random.expovariate(lam)-x for x in d), reverse=True)
            ok += V[0]-V[1] > c
        print(d, lam, c, round(ok/T,4), ">=", round(math.exp(-lam*c),4))
