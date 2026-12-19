"""Familles et permutation signée. Ce module n’est pas importé par le solveur."""

from itertools import product
from random import Random


def instance(k, partition, pivot_seul=False):
    if k < 3 or len(partition) != 2 * k:
        raise ValueError("Il faut une couleur pour chacune des deux obligations de chaque arête.")
    if pivot_seul and len(set(partition)) != 2 * k:
        raise ValueError("Le témoin du pivot seul part des cœurs distincts.")
    libre = k

    def frais():
        nonlocal libre
        libre += 1
        return libre

    commun = frais() if pivot_seul else None
    clauses, axes = [], {}
    for i, couleur in enumerate(partition):
        if couleur not in axes:
            noms = tuple(frais() for _ in range(4))
            axes[couleur] = noms
            for signes in product((1, -1), repeat=4):
                if signes == (1, 1, 1, 1):
                    continue
                a, b, c, d = (x * h for x, h in zip(noms, signes))
                z = commun if pivot_seul and signes == (-1, 1, -1, 1) else frais()
                clauses.extend(((a, b, z), (c, d, -z)))
        a, b, c, d = axes[couleur]
        u, v = i // 2 + 1, (i // 2 + 1) % k + 1
        p, q = (-u, v) if u < k else (u, v)
        if i % 2:
            p, q = -p, -q
        z, y, t = frais(), frais(), frais()
        clauses.extend(((a, b, z), (c, y, -z), (-y, d, t), (p, q, -t)))
    return libre, clauses


def melanger(n, clauses, graine):
    rng = Random(graine)
    noms = list(range(1, n + 1))
    rng.shuffle(noms)
    code = [0] + [x * rng.choice((-1, 1)) for x in noms]
    lignes = []
    for clause in clauses:
        ligne = [code[abs(x)] if x > 0 else -code[abs(x)] for x in clause]
        rng.shuffle(ligne)
        lignes.append(ligne)
    rng.shuffle(lignes)
    return lignes


def dimacs(n, clauses):
    return f"p cnf {n} {len(clauses)}\n" + "".join(
        " ".join(map(str, ligne)) + " 0\n" for ligne in clauses
    )
