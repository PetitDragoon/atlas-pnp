"""Émettre le DIMACS du cycle XOR et des couples privés ; le bord est un argument de décision."""

import argparse
from hashlib import sha256
from itertools import product
from pathlib import Path
from random import Random


def construire(n, k):
    if n < 3 or k < 3 or k % 2 == 0:
        raise ValueError("La famille exige n ≥ 3 et k ≥ 3 impair.")
    ports = tuple(range(1, n + 1))
    y = tuple(range(n + 1, 2 * n + 1))
    a = tuple(2 * n + 1 + 2 * j for j in range(k))
    b = tuple(v + 1 for v in a)
    clauses = []
    for i, port in enumerate(ports):
        triplet = (y[i], port, y[(i + 1) % n])
        for bits in product((0, 1), repeat=3):
            if sum(bits) % 2:
                clauses.append(tuple(-v if bit else v for v, bit in zip(triplet, bits)))
    for i, (u, v) in enumerate(zip(a, b)):
        clauses.extend(((-u, v), (u, -v), (ports[0], -u, a[(i + 1) % k])))
    return tuple(clauses), ports, tuple(sorted((*a, *b)))


def dimacs(clauses):
    n = max((abs(lit) for c in clauses for lit in c), default=0)
    lignes = [f"p cnf {n} {len(clauses)}", *(" ".join(map(str, (*c, 0))) for c in clauses)]
    return ("\n".join(lignes) + "\n").encode("ascii")


def presenter(clauses, graine):
    noms = sorted({abs(lit) for c in clauses for lit in c})
    ordre = list(range(len(clauses)))
    image = {v: v for v in noms}
    if graine is None:
        return clauses, image, ordre
    rng = Random(graine)
    perm = noms.copy()
    rng.shuffle(perm)
    inversions = set(rng.sample(noms, len(noms) // 2))
    image = {v: (-w if v in inversions else w) for v, w in zip(noms, perm)}
    rng.shuffle(ordre)
    resultat = []
    for i in ordre:
        c = [image[abs(lit)] if lit > 0 else -image[abs(lit)] for lit in clauses[i]]
        rng.shuffle(c)
        resultat.append(tuple(c))
    return tuple(resultat), image, ordre


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    parser.add_argument("sortie", type=Path)
    parser.add_argument("--k", type=int)
    args = parser.parse_args()
    f, ports, _ = construire(args.n, args.k if args.k is not None else 2 * args.n**2 + 1)
    donnees = dimacs(f)
    args.sortie.write_bytes(donnees)
    print("Ports dans l'ordre du mot", *ports)
    print("SHA-256", sha256(donnees).hexdigest())
