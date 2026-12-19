"""CYC-0067 · Contrôles arithmétiques de la démonstration.

1. T(v) = 2^⌈√v⌉ : U_T(n) = max{v ≤ 2^n : T(v) ≤ 2^n} vaut n² dès que n² ≤ 2^n (entiers exacts).
2. Suite b_{j+1} = 2^{b_j} : elle rencontre chaque intervalle [N, 2^(9N)] mais laisse vides les
   intervalles [b_j + 1, (b_j + 1)^c] pour c fixé (entiers exacts).
3. Borne à toute longueur par dénombrement, (u/log2(2+u))^(1/3) : comparaison à la garantie
   triviale 2n − 1 pour les régimes de la table de CYC-0062 (logarithmes).

    python3 -B laboratoire/07_EXPERIMENTS/CYC-0067/ecarts.py
"""
import math

print("1. T(v) = 2^ceil(sqrt v)")
for n in (5, 8, 16, 40, 100):
    v = n * n
    ok = (math.isqrt(v - 1) + 1 <= n) and (math.isqrt(v) + 1 > n) and v <= 2 ** n   # ceil(sqrt(v)) ≤ n et ceil(sqrt(v+1)) > n
    print(f"   n={n:<4} n²={v:<6} ≤ 2^n : {v <= 2 ** n}   U_T(n) = n² : {ok}")

print("\n2. Suite b_{j+1} = 2^{b_j}, b_1 = 2")
b = [2, 4, 16, 65536]
for N in (2, 3, 5, 10, 17, 1000, 65537):
    dans = min(x for x in b + [2 ** 65536] if x >= N)
    print(f"   N={N:<6} premier terme ≥ N : {'2^65536' if dans == 2 ** 65536 else dans} ; il est ≤ 2^(9N) : {dans <= 2 ** (9 * N)}")
for c in (2, 5, 20):
    vides = [all(not (x + 1 <= y <= (x + 1) ** c) for y in b + [2 ** 65536]) for x in b]
    print(f"   c={c:<3} intervalle [b_j+1, (b_j+1)^c] vide pour j = 1..4 : {vides}")

print("\n3. Borne à toute longueur (u/log2(2+u))^(1/3) rapportée à 2n−1, en log2")
regimes = {"n·√log n": lambda g: g + 0.5 * math.log2(g), "n·log n": lambda g: g + math.log2(g),
           "n^2 (δ=1/2)": lambda g: 2 * g, "n^3 (δ=1/3)": lambda g: 3 * g, "n^4 (δ=1/4)": lambda g: 4 * g, "n^6 (δ=1/6)": lambda g: 6 * g}
for nom, lg_u in regimes.items():
    ligne = []
    for g in (20, 100, 1000):                      # n = 2^g
        lu = lg_u(g); lb = (lu - math.log2(lu)) / 3  # log2 de (u / log2 u)^(1/3)
        ligne.append(f"n=2^{g}: 2^{lb - (g + 1):+.1f}")
    print(f"   U_T ~ {nom:<13} " + "  ".join(ligne))
