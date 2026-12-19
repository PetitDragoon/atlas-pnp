"""CYC-0090, rédaction (réponse à la critique, O2) : contre-épreuve de la proposition E1 du contradicteur.

f(a, b, c, d, e) = (a v b v c)(c v d v e). Contraction : somme sur b ; multiplication par i^e puis somme sur e
(lemmes 1.3 et 1.4). Fonction obtenue sur (a, c, d), ordre u = a + 2c + 4d ; certificat « rang > 3 »
par controles_3bits.certifie (sans symétrie, 1 080 termes). Majoration : inclusion-exclusion, 4 termes.
Sortie : sortie_cas_e1.txt.
"""
from termes import termes, vers_mod, I_MOD, P
from controles_3bits import ecritures_3


def C(*bits):
    return 0 if not any(bits) else 1


g = [0] * 8
for a in range(2):
    for b in range(2):
        for c in range(2):
            for d in range(2):
                for e in range(2):
                    u = a + 2 * c + 4 * d
                    g[u] += (1j if e else 1) * C(a, b, c) * C(c, d, e)
print("contraction g(a, c, d) =", [str(x) for x in g])
norme2 = sum(abs(x) ** 2 for x in g)
print("norme^2 =", norme2, "; borne de Hadamard norme^2 * 8^3 =", norme2 * 8 ** 3, "< P :", norme2 * 8 ** 3 < P)
gm = [(int(x.real) + int(x.imag) * I_MOD) % P for x in g]
T = termes(3)
r1, paires, triplets = ecritures_3(gm, T, [vers_mod(t) for t in T])
print(f"rang 1 : {len(r1)} ; écritures à 2 termes : {len(paires)} ; écritures à 3 termes : {len(triplets)}"
      f" => rang > 3 : {not r1 and not paires and not triplets}")
# majoration : inclusion-exclusion vérifiée sur les 32 points
ok = True
for z in range(32):
    a, b, c, d, e = [(z >> k) & 1 for k in range(5)]
    f = C(a, b, c) * C(c, d, e)
    s = 1 - (a == b == c == 0) - (c == d == e == 0) + (a == b == c == d == e == 0)
    ok &= (f == s)
print("inclusion-exclusion à 4 termes sur les 32 points :", ok)
