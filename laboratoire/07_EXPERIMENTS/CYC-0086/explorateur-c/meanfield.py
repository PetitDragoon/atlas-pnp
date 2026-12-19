#!/usr/bin/env python3
"""Champ moyen du biais b = 1 - 2 dens d'une porte dont les deux fils sont
supposés indépendants : type « ET » (prob. 8/10) b = s*(1 - (1+s1 b1)(1+s2 b2)/2),
signes uniformes ; type « XOR » (2/10) b = ± b1 b2. Dynamique de population :
loi stationnaire de |b| (biais de densité |d - 1/2| = |b|/2)."""
import random
rng = random.Random(86)
P = 200000
pop = [rng.choice([1.0, -1.0]) * 0.0 for _ in range(P)]  # départ : entrées équilibrées
for it in range(60):
    new = []
    for _ in range(P):
        b1 = rng.choice(pop); b2 = rng.choice(pop)
        if rng.random() < 0.8:
            s1 = rng.choice((1, -1)); s2 = rng.choice((1, -1)); s = rng.choice((1, -1))
            b = s * (1 - (1 + s1 * b1) * (1 + s2 * b2) / 2)
        else:
            b = rng.choice((1, -1)) * b1 * b2
        new.append(b)
    pop = new
a = sorted(abs(b) / 2 for b in pop)
for eps in (0.005, 0.01, 0.02, 0.05, 0.1):
    print(f"P(|d-1/2| < {eps}) = {sum(1 for x in a if x < eps)/P:.4f}")
print("médiane |d-1/2| =", a[P // 2], " q10 =", a[P // 10])
