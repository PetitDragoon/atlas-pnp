"""Test de l'hypothèse de doublement R(psi (x) C_3) = 2 R(psi) sur 4 bits
(explorateur C, CYC-0090).

psi : fonction sur un bit, (psi(0), psi(1)) = (1, t), non élémentaire
(|t| différent de 1 et t non nul), donc R(psi) = 2. On calcule exactement,
par la méthode des collisions de classe_decomp.py, s'il existe une écriture à
2 ou 3 termes de psi (x) C_3 sur F_2^4 (bit 0 = psi, bits 1..3 = C_3).
Symétries utilisées : GL(3,2) sur le bloc de C_3 (elles fixent F).
Usage : python3 -B test_doublement.py re im
"""
import sys
import classe_decomp as cd
from stab import stabilizer_states, gl2_perms_block

if __name__ == "__main__":
    t = complex(int(sys.argv[1]), int(sys.argv[2]))
    F = []
    for p in range(16):
        a = p & 1
        y = p >> 1
        F.append((1 if a == 0 else t) * (1 if y else 0))
    G3 = gl2_perms_block(3)
    perms = [tuple((p & 1) | (g[p >> 1] << 1) for p in range(16)) for g in G3]
    states = stabilizer_states(4)
    r2, tr, orbit_of, reps = cd.rank3_decomps(F, states, perms)
    print("psi = (1, %s) : écritures à 2 termes (paires) %d ; à 3 termes %d" % (t, len(r2), len(tr)))
    for x in list(tr)[:3]:
        print("  ", [states[i] for i in x])
