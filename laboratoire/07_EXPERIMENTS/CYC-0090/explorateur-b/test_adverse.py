"""Tests adverses des outils.

1. Contraction (lemme de contraction, generalise L4) : pour chacun des 36 720
   termes de F_2^4 et chacune des 4 variables, contracter la variable avec les
   six vecteurs (1,0), (0,1), (1,1), (1,-1), (1,i), (1,-i) doit donner zero
   ou un terme de F_2^3 (a un scalaire pres).  Idem de F_2^3 vers F_2^2.
2. Recherche de rang <= 3 sur des cibles plantees : f = c1 s1 + c2 s2 + c3 s3
   avec s_j tires au hasard et c_j entiers de Gauss ; la recherche lancee avec
   le seul representant s3 doit retrouver une ecriture a trois termes.
3. Invariance (L1) : l'image d'une ecriture connue par un element tire du
   groupe GL(2,2) x GL(2,2) reste une ecriture valide de la cible.
"""
import random
from stab import (GQ, IEX, stabilizer_states, canon, to_gq, check_identity,
                  gl_matrices, block_perm, act, tensor, clause, a_minus_delta)
from rang3_rapide import rank3_parallel

random.seed(20261207)
VEC1 = [(GQ(1), GQ(0)), (GQ(0), GQ(1)), (GQ(1), GQ(1)), (GQ(1), GQ(-1)),
        (GQ(1), GQ(0, 1)), (GQ(1), GQ(0, -1))]


def to_code(vals):
    """liste de GQ de modules egaux ou nuls -> canon, ou 'pas un terme'."""
    nz = [v for v in vals if not v.iszero()]
    if not nz:
        return None
    ref = nz[0]
    out = []
    for v in vals:
        if v.iszero():
            out.append(-1)
            continue
        r = v * ref.inv()
        for k in range(4):
            if not (r - IEX[k]).iszero():
                continue
            out.append(k)
            break
        else:
            return "pas un terme"
    return canon(out)


for n in (3, 4):
    big = stabilizer_states(n)
    small = set(stabilizer_states(n - 1))
    bad = 0
    total = 0
    for s in big:
        g = to_gq(s)
        for var in range(n):
            for (w0, w1) in VEC1:
                vals = []
                for z in range(1 << (n - 1)):
                    lo = z & ((1 << var) - 1)
                    hi = z >> var
                    z0 = lo | (hi << (var + 1))
                    z1 = z0 | (1 << var)
                    vals.append(w0 * g[z0] + w1 * g[z1])
                c = to_code(vals)
                total += 1
                if c is not None and c not in small:
                    bad += 1
    print(f"contraction F_2^{n} -> F_2^{n-1} : {total} contractions, "
          f"{bad} hors des termes elementaires")

states = stabilizer_states(4)
idx = {s: j for j, s in enumerate(states)}
coefs = [GQ(a, b) for a in (-2, -1, 1, 2, 3) for b in (-1, 0, 1)]
ok = 0
TRIALS = 6
for t in range(TRIALS):
    sel = random.sample(range(len(states)), 3)
    cs = [random.choice(coefs) for _ in range(3)]
    f = [GQ(0)] * 16
    for j, c in zip(sel, cs):
        g = to_gq(states[j])
        f = [a + c * b for a, b in zip(f, g)]
    found, st = rank3_parallel(f, states, [sel[2]], workers=1)
    good = [x for x in found if x[0] != "degenere" and check_identity(x[0], x[1], f)]
    print(f"cible plantee {t} : {len(good)} ecriture(s) retrouvee(s) avec g1 = s3")
    ok += bool(good)
print(f"cibles plantees retrouvees : {ok}/{TRIALS}")

# 3. invariance
f = tensor(a_minus_delta(GQ(2)), a_minus_delta(GQ(2)))
found, _ = rank3_parallel(f, states, [idx[tuple([0] * 16)]], workers=1)
terms, sol = found[0]
print("ecriture de (2-d)(x)(2-d) :", [str(c) for c in sol], terms)
G = gl_matrices(2)
for _ in range(5):
    A, B = random.choice(G), random.choice(G)
    perm = block_perm([2, 2], [A, B])
    new = [act(perm, g) for g in terms]
    # le canon peut changer le scalaire : on resout a nouveau les coefficients
    from stab import solve_exact
    sol2 = solve_exact([to_gq(g) for g in new], f)
    print("  image par", A, B, ": ecriture valide :", sol2 is not None and
          check_identity(new, sol2, f))
