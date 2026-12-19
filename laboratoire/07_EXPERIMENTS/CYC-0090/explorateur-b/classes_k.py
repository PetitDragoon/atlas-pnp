"""Contractions a quatre variables de C_2^{(x)3} et classes de Clifford.

1. Verifie par enumeration que H (transformee de Fourier sur une variable,
   non normalisee), S (multiplication par i^{x_j}) et CZ (multiplication par
   (-1)^{x_j x_k}) envoient l'ensemble des 36 720 termes de F_2^4 sur
   lui-meme.  Donc R(U f) = R(f) pour toute f sur F_2^4 et tout produit U de
   ces portes (U est lineaire inversible et preserve l'ensemble des termes).
2. Les contractions de C_2 (x) C_2 par un terme s sur une variable de chaque
   bloc donnent K(x1, y1) ; la cible a quatre variables est K (x) C_2 (blocs
   x1 | y1 | (z1, z2)).  On regroupe les K par orbite sous le groupe de
   Clifford a deux variables (engendre par H, S, CZ, a un scalaire pres) et on
   ecrit un representant par classe.
"""
from stab import GQ, IEX, stabilizer_states, canon, clause, tensor
import rang4

# ---- 1. les portes preservent l'ensemble des termes de F_2^4
st4 = stabilizer_states(4)
S4 = set(st4)


def gate_H(vec, j, n):
    out = [GQ(0)] * (1 << n)
    for z in range(1 << n):
        z0 = z & ~(1 << j)
        z1 = z0 | (1 << j)
        sign = GQ(-1) if (z >> j) & 1 else GQ(1)
        out[z] = vec[z0] + sign * vec[z1]
    return out


def gate_S(vec, j, n):
    return [v * (IEX[1] if (z >> j) & 1 else GQ(1)) for z, v in enumerate(vec)]


def gate_CZ(vec, j, k, n):
    return [v * (GQ(-1) if (z >> j) & 1 and (z >> k) & 1 else GQ(1))
            for z, v in enumerate(vec)]


def code_of(vals):
    nz = [v for v in vals if not v.iszero()]
    ref = nz[0]
    out = []
    for v in vals:
        if v.iszero():
            out.append(-1)
            continue
        r = v * ref.inv()
        for k in range(4):
            if (r - IEX[k]).iszero():
                out.append(k)
                break
        else:
            return None
    return canon(out)


bad = 0
for s in st4:
    g = [GQ(0) if v < 0 else IEX[v] for v in s]
    imgs = [gate_H(g, j, 4) for j in range(4)] + [gate_S(g, j, 4) for j in range(4)]
    imgs += [gate_CZ(g, j, k, 4) for j in range(4) for k in range(j + 1, 4)]
    for im in imgs:
        c = code_of(im)
        if c is None or c not in S4:
            bad += 1
print(f"portes H, S, CZ sur F_2^4 : {len(st4)} termes x 14 portes, {bad} images "
      f"hors de l'ensemble")


# ---- 2. classes des K
def normalize(K):
    nz = next(v for v in K if not v.iszero())
    inv = nz.inv()
    return tuple((v * inv).a for v in K) + tuple((v * inv).b for v in K)


def orbit(K):
    seen = {normalize(K): K}
    stack = [K]
    while stack:
        u = stack.pop()
        nxt = [gate_H(u, 0, 2), gate_H(u, 1, 2), gate_S(u, 0, 2), gate_S(u, 1, 2),
               gate_CZ(u, 0, 1, 2)]
        for w in nxt:
            key = normalize(w)
            if key not in seen:
                seen[key] = w
                stack.append(w)
    return seen


st2 = set(stabilizer_states(2))
Ks = rang4.k_list()
classes = []
for idx, K in enumerate(Ks):
    key = normalize(K)
    if any(key in c[1] for c in classes):
        continue
    orb = orbit(K)
    is_stab = code_of(K) is not None and code_of(K) in st2
    classes.append((idx, orb, is_stab))
for idx, orb, is_stab in classes:
    print(f"classe du K numero {idx} : {[str(v) for v in Ks[idx]]}, orbite "
          f"{len(orb)} (a un scalaire pres), terme elementaire : {is_stab}, "
          f"contient {sum(1 for j, K in enumerate(Ks) if normalize(K) in orb)} "
          f"des {len(Ks)} contractions")
