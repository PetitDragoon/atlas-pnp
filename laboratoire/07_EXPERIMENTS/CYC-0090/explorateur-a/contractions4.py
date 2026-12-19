"""Rang exact de contractions à quatre bits de C_3 (x) C_3 et de C_2^{(x)3}.

Usage : python3 -B contractions4.py NOM
NOM parmi les cibles définies dans TARGETS.

Lemme de contraction (rapport, Dérivation, lemme 1) : pour un terme
élémentaire s sur les variables contractées, R(sum_z s(z) f(., z)) <= R(f).

Cibles à quatre bits, blocs (x1,x2) = bits 0,1 et (y1,y2) = bits 2,3 :
* u0 = C_2 = C_3(., ., 0), u1 = 1 = C_3(., ., 1) ;
  Psi_s = sum_{a,b} s(a,b) u_a (x) u_b, s terme sur deux bits (x3, y3).
  Contraction de C_3 (x) C_3.
* pour C_2^{(x)3} : sum_z s(z) C_2(x, z) = (s0 + s1) - s0 delta_0(x),
  vecteur à un bit ; cible C_2 (x) phi (x) phi', etc.
"""
import sys
import time
from itertools import product
from stab import stabilizer_states, normalize
from certif import Certifier, close_group, orbit_reps


def gl2_perms():
    mats = []
    for a, b, c, d in product(range(2), repeat=4):
        if (a * d + b * c) % 2 == 1:
            mats.append((a, b, c, d))
    perms = []
    for a, b, c, d in mats:
        perm = []
        for x in range(4):
            x0, x1 = x & 1, (x >> 1) & 1
            y0 = (a * x0 + b * x1) % 2
            y1 = (c * x0 + d * x1) % 2
            perm.append(y0 + 2 * y1)
        perms.append(perm)
    return perms


def block_perm(p1, p2):
    """Permutation de F_2^4 : p1 sur les bits 0,1 et p2 sur les bits 2,3."""
    return tuple(p1[x & 3] + 4 * p2[x >> 2] for x in range(16))


SWAP = tuple((x >> 2) + 4 * (x & 3) for x in range(16))


def gtimes(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def gadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def tensor(u, v):
    """u sur les bits 0..(log|u|-1), v sur les bits suivants."""
    return [gtimes(u[x % len(u)], v[x // len(u)]) for x in range(len(u) * len(v))]


C2 = [(0, 0), (1, 0), (1, 0), (1, 0)]
ONE2 = [(1, 0)] * 4


def psi_from_s(s):
    """s : 4 valeurs de Z[i] indexées par a + 2b."""
    u = [C2, ONE2]
    out = [(0, 0)] * 16
    for a in range(2):
        for b in range(2):
            t = tensor(u[a], u[b])
            out = [gadd(o, gtimes(s[a + 2 * b], x)) for o, x in zip(out, t)]
    return out


def phi(s0, s1):
    """sum_z s(z) C_2(x, z) : vecteur à un bit (valeurs en x=0, x=1)."""
    return [s1, gadd(s0, s1)]


TARGETS = {}
# contractions de C_3 (x) C_3 par un terme produit s = (1, t) (x) (1, t')
for name, t in [("0", (0, 0)), ("1", (1, 0)), ("i", (0, 1)), ("mi", (0, -1))]:
    for name2, t2 in [("0", (0, 0)), ("1", (1, 0)), ("i", (0, 1)), ("mi", (0, -1))]:
        s = [(1, 0), t, t2, gtimes(t, t2)]
        TARGETS[f"C3C3_prod_{name}_{name2}"] = ("C3C3", s)
# contractions intriquées de C_3 (x) C_3
TARGETS["C3C3_bell"] = ("C3C3", [(1, 0), (0, 0), (0, 0), (1, 0)])
TARGETS["C3C3_cz"] = ("C3C3", [(1, 0), (1, 0), (1, 0), (-1, 0)])
TARGETS["C3C3_bell_moins"] = ("C3C3", [(1, 0), (0, 0), (0, 0), (-1, 0)])
TARGETS["C3C3_anti"] = ("C3C3", [(0, 0), (1, 0), (1, 0), (0, 0)])
TARGETS["C3C3_bell_i"] = ("C3C3", [(1, 0), (0, 0), (0, 0), (0, 1)])


def build(name):
    kind, data = TARGETS[name]
    if kind == "C3C3":
        return psi_from_s(data)
    raise ValueError(name)


def symmetry_group(psi, allow_swap=True):
    gl = gl2_perms()
    gens = [block_perm(p, list(range(4))) for p in gl] + [block_perm(list(range(4)), p) for p in gl]
    if allow_swap and all(psi[SWAP[x]] == psi[x] for x in range(16)):
        gens.append(SWAP)
    G = close_group(gens, 16)
    for g in G:
        assert all(psi[g[x]] == psi[x] for x in range(16)), "le groupe ne fixe pas Psi"
    return G


def is_real_up_to_scalar(psi):
    return all(b == 0 for (a, b) in psi)


def run(name, cert=None, out=print):
    psi = build(name)
    out(f"== {name}")
    out(f"   Psi = {psi}")
    t0 = time.time()
    if cert is None:
        cert = Certifier(4)
    ex1 = cert.rank_le1(psi)
    if ex1:
        out(f"   rang 1 (terme {ex1[0]})")
        return 1
    nm2, ex2 = cert.rank_le2(psi)
    out(f"   rang <= 2 : candidats mod P {nm2}, exacts {len(ex2)}")
    if ex2:
        out(f"   rang 2, écriture : termes {ex2[0]}")
        return 2
    G = symmetry_group(psi)
    use_conj = is_real_up_to_scalar(psi)
    reps = orbit_reps(cert.states, G, use_conj)
    idx = {s: j for j, s in enumerate(cert.states)}
    rep_idx = [idx[s] for s, _ in reps]
    assert sum(o for _, o in reps) == len(cert.states), "orbites incomplètes"
    out(f"   groupe de symétrie d'ordre {len(G)}, conjugaison {'oui' if use_conj else 'non'}, "
        f"{len(rep_idx)} représentants de g1 (somme des orbites = {sum(o for _, o in reps)})")
    nm3, ex3 = cert.rank_le3(psi, rep_idx, log=out, max_exact=5)
    out(f"   rang <= 3 : candidats mod P {nm3}, exacts {len(ex3)}")
    out(f"   durée {time.time() - t0:.1f} s")
    if ex3:
        out(f"   RANG 3, écriture : termes {ex3[0]}")
        return 3
    out("   RANG >= 4 (certifié)")
    return 4


if __name__ == "__main__":
    names = sys.argv[1:] or list(TARGETS)
    cert = Certifier(4)
    for nm in names:
        run(nm, cert, out=lambda s: print(s, flush=True))
