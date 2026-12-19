"""Outils communs (explorateur C, CYC-0090).

Termes élémentaires sur F_2^n : g(x) = 1_A(x) i^{l(x)} (-1)^{q(x)}.
Un terme est codé par un tuple de longueur 2^n : -1 hors du support,
e dans {0,1,2,3} pour la valeur i^e. Normalisation : la première valeur
non nulle vaut 1 (e = 0). Les points sont des entiers (bits = coordonnées).
Bibliothèque standard seulement.
"""
from itertools import product, combinations


def popc(v):
    return bin(v).count("1")


def linear_subspaces(n):
    """Toutes les sous-espaces linéaires de F_2^n, comme frozenset de points,
    avec une base."""
    seen = {}
    # génération par fermeture : on ajoute des vecteurs un à un
    frontier = {frozenset([0]): []}
    seen.update(frontier)
    while frontier:
        new = {}
        for S, basis in frontier.items():
            for v in range(1, 2 ** n):
                if v in S:
                    continue
                T = frozenset(list(S) + [s ^ v for s in S])
                if T not in seen and T not in new:
                    new[T] = basis + [v]
        seen.update(new)
        frontier = new
    return seen  # dict frozenset -> base


def affine_subspaces(n):
    """Liste de (points triés, offset, base) pour tous les sous-espaces affines."""
    out = []
    seenA = set()
    for S, basis in linear_subspaces(n).items():
        for x0 in range(2 ** n):
            A = frozenset(s ^ x0 for s in S)
            if A in seenA:
                continue
            seenA.add(A)
            out.append((A, x0, basis))
    return out


def stabilizer_states(n, real=False):
    """Ensemble des termes élémentaires normalisés (tuples de codes)."""
    N = 2 ** n
    states = set()
    for A, x0, basis in affine_subspaces(n):
        d = len(basis)
        pts = []
        for t in range(2 ** d):
            x = x0
            for i in range(d):
                if (t >> i) & 1:
                    x ^= basis[i]
            pts.append(x)
        pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
        lam_range = [0] if real else range(2 ** d)
        for lam in lam_range:
            for a in range(2 ** d):
                for b in range(2 ** len(pairs)):
                    vec = [-1] * N
                    for t in range(2 ** d):
                        l = popc(lam & t) & 1
                        q = popc(a & t) & 1
                        for k, (i, j) in enumerate(pairs):
                            if (b >> k) & 1 and (t >> i) & 1 and (t >> j) & 1:
                                q ^= 1
                        vec[pts[t]] = (l + 2 * q) % 4
                    first = next(v for v in vec if v >= 0)
                    vec = tuple((v - first) % 4 if v >= 0 else -1 for v in vec)
                    states.add(vec)
    return sorted(states)


def count_stab(n):
    tot = 2 ** n
    for j in range(1, n + 1):
        tot *= 2 ** j + 1
    return tot


IPOW = [1, 1j, -1, -1j]


def to_complex(vec):
    return [0j if v < 0 else IPOW[v] for v in vec]


def gl2_perms_block(nb):
    """Permutations de F_2^nb induites par GL(nb,2)."""
    mats = []
    N = 2 ** nb
    for cols in product(range(1, N), repeat=nb):
        # image des vecteurs de base
        imgs = set()
        ok = True
        for t in range(N):
            v = 0
            for i in range(nb):
                if (t >> i) & 1:
                    v ^= cols[i]
            imgs.add(v)
        if len(imgs) != N:
            continue
        perm = []
        for t in range(N):
            v = 0
            for i in range(nb):
                if (t >> i) & 1:
                    v ^= cols[i]
            perm.append(v)
        mats.append(tuple(perm))
    return mats


def product_symmetries(k, m, swap=True):
    """Permutations des points de F_2^{km} : GL(k,2)^m et permutations des blocs.
    Un point est l'entier dont les bits [i*k,(i+1)*k) forment le bloc i."""
    from itertools import permutations
    G = gl2_perms_block(k)
    N = 2 ** (k * m)
    mask = 2 ** k - 1
    perms = set()
    blockperms = list(permutations(range(m))) if swap else [tuple(range(m))]
    for gs in product(G, repeat=m):
        for bp in blockperms:
            perm = []
            for p in range(N):
                blocks = [(p >> (i * k)) & mask for i in range(m)]
                imgb = [gs[i][blocks[i]] for i in range(m)]
                newb = [0] * m
                for i in range(m):
                    newb[bp[i]] = imgb[i]
                q = 0
                for i in range(m):
                    q |= newb[i] << (i * k)
                perm.append(q)
            perms.add(tuple(perm))
    return sorted(perms)


def apply_perm(vec, perm):
    """(g o perm^{-1}) : la valeur au point perm[p] est vec[p]; renormalise."""
    N = len(vec)
    out = [-1] * N
    for p in range(N):
        out[perm[p]] = vec[p]
    first = next(v for v in out if v >= 0)
    return tuple((v - first) % 4 if v >= 0 else -1 for v in out)


def clause_product(k, m):
    N = 2 ** (k * m)
    mask = 2 ** k - 1
    return [1 if all((p >> (i * k)) & mask for i in range(m)) else 0
            for p in range(N)]


if __name__ == "__main__":
    for n in range(1, 5):
        S = stabilizer_states(n)
        print(n, len(S), count_stab(n))
