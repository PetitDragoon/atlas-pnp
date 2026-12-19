# Relance : cd /local/Desktop/PNP/laboratoire/07_EXPERIMENTS/CYC-0097/B && python3 -I -B necessite.py > sortie_necessite.txt
"""L15 : les trois exemples, contrôlés sur toutes les f pour n = 1, 2, 3.
(i) sans masque, dans B, au point où toutes les entrées valent 1 : la valeur est [f ≠ 0] ;
(ii) sans carrés, dans ℤ_max, Z_{i,0} = -K, Z_{i,1} = -K + 2^(i-1), K = 2^(n+1) :
     H ⊕ ⊕_{f(a)=1} u_a vaut -nK + (plus grand indice de f) si f ≠ 0, et H sinon ;
(iii) sans idempotence, dans ℤ, Z_{i,0} = 1, Z_{i,1} = 2^(2^(i-1)) : f̂(z) - H(z) = Σ_{f(a)=1} 4^{rang(a)},
     une seule évaluation rend f tout entière."""
import itertools
NINF = float("-inf")

def idx(n): return list(itertools.product([0, 1], repeat=n))
def rang(a): return sum(c << i for i, c in enumerate(a))

for n in (1, 2, 3):
    I = idx(n)
    e1 = e2 = e3 = 0
    K = 2 ** (n + 1)
    uz = {a: n * -K + rang(a) for a in I}               # ℤ_max, u_a = Σ Z_{i,a_i}
    Hz = max(uz[a] + uz[b] for a in I for b in I if a != b)
    uZ = {a: 2 ** rang(a) for a in I}                    # ℤ, u_a = Π Z_{i,a_i}
    HZ = sum(uZ[a] * uZ[b] for a in I for b in I if a != b)
    for k in range(len(I) + 1):
        for supp in itertools.combinations(I, k):
            # (i) dans B, tout vaut 1 : sans masque, valeur = OU des f(a)
            if int(len(supp) > 0) != max([0] + [1 for a in supp]):
                e1 += 1
            # (ii)
            v = max([Hz] + [uz[a] for a in supp])
            attendu = (n * -K + max(rang(a) for a in supp)) if supp else Hz
            if v != attendu:
                e2 += 1
            # (iii)
            w = HZ + sum(uZ[a] ** 2 for a in supp) - HZ
            dec = {a for a in I if (w >> (2 * rang(a))) & 1}
            if dec != set(supp):
                e3 += 1
    print(f"n={n} : écarts (i)={e1} (ii)={e2} (iii)={e3} ; ℤ_max : H={Hz} < min u_a={min(uz.values())}")
