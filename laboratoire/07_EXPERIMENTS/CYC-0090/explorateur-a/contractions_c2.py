"""Rang exact de contractions de C_2^{(x)3} (trois clauses binaires) à trois
et quatre bits.

Contraction d'une clause binaire sur sa seconde variable par s = (s0, s1) :
phi_s(x) = sum_z s(z) C_2(x, z) = (s1, s0 + s1).  Termes s non nuls à un
bit : (1,0),(0,1),(1,1),(1,-1),(1,i),(1,-i) ; seuls (1,1),(1,i),(1,-i)
donnent un phi non élémentaire : (1,2), (i,1+i), (-i,1-i).

Cibles :
* trois bits : phi (x) phi' (x) phi'' ;
* quatre bits : C_2 (bits 0,1) (x) phi (bit 2) (x) phi' (bit 3), et
  C_2 (x) tau, tau = sum s(a,b) w_a (x) w_b sur les bits 2,3 avec
  w_0 = C_2(., 0) = (0,1) et w_1 = C_2(., 1) = (1,1), s terme à deux bits
  (contraction intriquée de deux clauses).
"""
import sys
import time
from itertools import product
from certif import Certifier, close_group, orbit_reps
from contractions4 import gl2_perms, gtimes, gadd, tensor, C2

PHIS = {"2": [(1, 0), (2, 0)], "i": [(0, 1), (1, 1)], "mi": [(0, -1), (1, -1)]}


def is_real(psi):
    return all(b == 0 for (a, b) in psi)


def group3(psi):
    # permutations des trois bits qui fixent psi
    from itertools import permutations
    gens = []
    for p in permutations(range(3)):
        perm = tuple(sum(((x >> p[j]) & 1) << j for j in range(3)) for x in range(8))
        if all(psi[perm[x]] == psi[x] for x in range(8)):
            gens.append(perm)
    return close_group(gens, 8) if gens else [tuple(range(8))]


def group4(psi):
    gens = []
    for p in gl2_perms():
        gens.append(tuple(p[x & 3] + (x & 12) for x in range(16)))
    sw = tuple((x & 3) | (((x >> 2) & 1) << 3) | (((x >> 3) & 1) << 2) for x in range(16))
    if all(psi[sw[x]] == psi[x] for x in range(16)):
        gens.append(sw)
    G = close_group(gens, 16)
    for g in G:
        assert all(psi[g[x]] == psi[x] for x in range(16))
    return G


def rank_upto3(cert, psi, G, out):
    t0 = time.time()
    if cert.rank_le1(psi):
        out("   rang 1")
        return 1
    nm2, ex2 = cert.rank_le2(psi)
    out(f"   rang <= 2 : candidats mod P {nm2}, exacts {len(ex2)}")
    if ex2:
        out(f"   rang 2 : {ex2[0]}")
        return 2
    reps = orbit_reps(cert.states, G, is_real(psi))
    assert sum(o for _, o in reps) == len(cert.states)
    idx = {s: j for j, s in enumerate(cert.states)}
    rep_idx = [idx[s] for s, _ in reps]
    out(f"   groupe d'ordre {len(G)}, conjugaison {'oui' if is_real(psi) else 'non'}, {len(rep_idx)} représentants")
    nm3, ex3 = cert.rank_le3(psi, rep_idx, log=out, max_exact=5)
    out(f"   rang <= 3 : candidats mod P {nm3}, exacts {len(ex3)} ; durée {time.time()-t0:.1f} s")
    if ex3:
        out(f"   RANG 3 : {ex3[0]}")
        return 3
    out("   RANG >= 4 (certifié)")
    return 4


def main(which):
    out = lambda s: print(s, flush=True)
    if which in ("3", "tout"):
        cert = Certifier(3)
        done = set()
        for a, b, c in product(PHIS, repeat=3):
            key = tuple(sorted((a, b, c)))
            if key in done:
                continue
            done.add(key)
            psi = tensor(tensor(PHIS[a], PHIS[b]), PHIS[c])
            out(f"== trois bits : phi_{a} (x) phi_{b} (x) phi_{c}")
            rank_upto3(cert, psi, group3(psi), out)
    if which in ("4", "tout"):
        cert = Certifier(4)
        done = set()
        for a, b in product(PHIS, repeat=2):
            key = tuple(sorted((a, b)))
            if key in done:
                continue
            done.add(key)
            psi = tensor(C2, tensor(PHIS[a], PHIS[b]))
            out(f"== quatre bits : C_2 (x) phi_{a} (x) phi_{b}")
            rank_upto3(cert, psi, group4(psi), out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "tout")
