"""Rang réel exact (termes réels 1_A (-1)^q, coefficients réels) de vecteurs
rationnels à trois bits, et balayage des contractions réelles à trois bits
de C_2^{(x)3}.

Termes réels à trois bits : les termes de stab.py à valeurs dans {0, +-1}
(à un scalaire réel près) ; on en compte 240 = 2^3 * 2 * 3 * 5.
Pour un vecteur rationnel, une dépendance linéaire sur R équivaut à une
dépendance sur Q : le rang réel se calcule par algèbre linéaire exacte.

Certificat « rang réel > r » (r <= 4) : on parcourt toutes les parties
{g1 < ... < g_{r-2}} des 240 termes ; dans V / <Psi, g1..g_{r-2}>, deux
termes d'indices plus grands doivent avoir des images proportionnelles
(ou une image nulle).  Toutes les paires de chaque classe sont examinées
et contrôlées exactement en fractions.

Lemme de contraction réel : la contraction d'un terme réel par un terme
réel est nulle ou un multiple réel d'un terme réel (rapport, lemme 1).
Les contractions Psi_s = sum s(a,b,c) w_a (x) w_b (x) w_c, s terme réel à
trois bits, w_0 = (0,1), w_1 = (1,1), minorent donc R_R(2,3).
"""
import sys
import time
from fractions import Fraction
from itertools import combinations
from stab import stabilizer_states

P = 1000000007


def real_states(n):
    out = []
    for s in stabilizer_states(n):
        if all(e in (-1, 0, 2) for e in s):
            out.append(tuple(0 if e < 0 else (1 if e == 0 else -1) for e in s))
    return out


def rank_q(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    rk = 0
    for c in range(len(M[0])):
        pr = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if pr is None:
            continue
        M[rk], M[pr] = M[pr], M[rk]
        inv = 1 / M[rk][c]
        M[rk] = [x * inv for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def in_span(psi, rows):
    return rank_q(rows + [psi]) == rank_q(rows)


def reduce_basis(vecs):
    basis, pivs = [], []
    for v in vecs:
        w = [x % P for x in v]
        for b, pc in zip(basis, pivs):
            if w[pc]:
                f = w[pc]
                w = [(x - f * y) % P for x, y in zip(w, b)]
        pc = next((j for j, x in enumerate(w) if x), None)
        if pc is None:
            return None
        inv = pow(w[pc], P - 2, P)
        w = [x * inv % P for x in w]
        for t in range(len(basis)):
            if basis[t][pc]:
                f = basis[t][pc]
                basis[t] = [(x - f * y) % P for x, y in zip(basis[t], w)]
        basis.append(w)
        pivs.append(pc)
    return basis, pivs


def key(w):
    for x in w:
        if x:
            inv = pow(x, P - 2, P)
            return tuple(y * inv % P for y in w)
    return None


def real_rank(psi, S, rmax=4):
    """Plus petit r <= rmax tel que psi soit combinaison réelle de r termes
    de S ; None si aucun (certificat : rang réel > rmax)."""
    if all(x == 0 for x in psi):
        return 0, ()
    for j, g in enumerate(S):
        if in_span(psi, [list(g)]):
            return 1, (j,)
    for r in range(2, rmax + 1):
        found = None
        for head in combinations(range(len(S)), r - 2):
            rb = reduce_basis([psi] + [S[j] for j in head])
            if rb is None:
                continue          # psi dans vect(head) : rang < r, déjà exclu
            basis, pivs = rb
            classes = {}
            start = head[-1] + 1 if head else 0
            for idx in range(start, len(S)):
                w = [x % P for x in S[idx]]
                for b, pc in zip(basis, pivs):
                    f = w[pc]
                    if f:
                        w = [(x - f * y) % P for x, y in zip(w, b)]
                classes.setdefault(key(w), []).append(idx)
            for k, mem in classes.items():
                cands = []
                if k is None:
                    cands += [head + (m,) for m in mem]
                cands += [head + (mem[a], mem[b]) for a in range(len(mem)) for b in range(a + 1, len(mem))]
                for c in cands:
                    if in_span(psi, [list(S[j]) for j in c]):
                        found = c
                        break
                if found:
                    break
            if found:
                break
        if found:
            return r, found
    return None, None


W = [[0, 1], [1, 1]]


def psi_of(s):
    out = []
    for X in range(8):
        x, y, z = X & 1, (X >> 1) & 1, (X >> 2) & 1
        out.append(sum(W[x][A & 1] * W[y][(A >> 1) & 1] * W[z][(A >> 2) & 1] * s[A] for A in range(8)))
    return out


if __name__ == "__main__":
    S = real_states(3)
    print(f"termes réels à trois bits : {len(S)}")
    # témoins
    phi = [1, 2]
    cube = [phi[X & 1] * phi[(X >> 1) & 1] * phi[X >> 2] for X in range(8)]
    print(f"témoin phi^(x)3, phi = (1,2) : rang réel {real_rank(cube, S)[0]} (attendu 4)")
    c2phi = [(0, 1, 1, 1)[X & 3] * (3, 4)[X >> 2] for X in range(8)]
    print(f"témoin C_2 (x) (3,4) : rang réel {real_rank(c2phi, S)[0]} (attendu 4)")
    t0 = time.time()
    hist = {}
    best = []
    for s in S:
        psi = psi_of(s)
        r, w = real_rank(psi, S, 4)
        hist[r] = hist.get(r, 0) + 1
        if r is None:
            best.append((s, psi))
    print(f"contractions réelles Psi_s (s parcourt les 240 termes réels) : répartition du rang réel "
          f"(None = > 4) : {hist} ; durée {time.time()-t0:.0f} s")
    for s, psi in best[:10]:
        print(f"   rang réel >= 5 : s = {s}, Psi_s = {psi}")
