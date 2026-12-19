"""Oracle par sous-ensembles et projection exhaustive d'une CNF avant/après balayage."""

from collections import Counter
from itertools import combinations, product
from random import Random

from espaces import balayer, compiler, interieurs


def voisins_bruts(clauses):
    graphe = {}
    for c in clauses:
        noms = set(map(abs, c))
        for nom in noms:
            graphe.setdefault(nom, set()).update(noms - {nom})
    return graphe


def oracle_candidats(g, bord, k):
    resultat = set()
    for taille in range(1, k + 1):
        for noms in combinations(sorted(g.keys() - bord), taille):
            ensemble = set(noms)
            voisins = set.union(*(g[v] for v in noms))
            ports = voisins - ensemble
            if len(ports) != 3:
                continue
            vus = {noms[0]}
            while True:
                nouveaux = set.union(*(g[v] for v in vus)) & ensemble - vus
                if not nouveaux:
                    break
                vus.update(nouveaux)
            if vus == ensemble:
                resultat.add((noms, tuple(sorted(ports))))
    return resultat


def mots(clauses, bord):
    noms = sorted(set(bord) | {abs(lit) for c in clauses for lit in c})
    admis = set()
    for bits in product((False, True), repeat=len(noms)):
        vrais = {v for v, bit in zip(noms, bits) if bit}
        if all(any((abs(lit) in vrais) == (lit > 0) for lit in c) for c in clauses):
            admis.add(frozenset(vrais & bord))
    return admis


def xor(noms, valeur):
    return [tuple(-v if bit else v for v, bit in zip(noms, bits))
            for bits in product((0, 1), repeat=len(noms)) if sum(bits) % 2 != valeur]


def verifier(clauses, bord, k, total):
    avant = mots(clauses, bord)
    apres, certs, stats = balayer(clauses, bord, k=k)
    assert avant == mots(apres, bord)
    sortie = compiler(clauses, bord, k=k)
    for bits in product((False, True), repeat=len(bord)):
        cle = frozenset(v for v, b in zip(sorted(bord), bits) if b)
        if sortie.statut != "refus":
            assert sortie.accepte(cle) == (cle in avant)
    total[sortie.statut] += 1
    total["cles_avant_apres"] += 2 ** len(bord)
    total["certificats"] += len(certs)
    return stats


def main():
    rng = Random(281114)
    total = Counter()
    for essai in range(360):
        clauses = [tuple(v * rng.choice((-1, 1)) for v in rng.sample(range(1, 9), rng.randint(1, 3)))
                   for _ in range(rng.randint(1, 18))]
        bord = {v for v in range(1, 9) if rng.randrange(3) == 0}
        k = rng.randrange(5)
        g = voisins_bruts(clauses)
        liste = list(interieurs(g, bord, k, {"etats": 0}))
        reference = oracle_candidats(g, bord, k)
        assert set(liste) == reference and len(liste) == len(reference)
        total["graphes"] += 1
        total["groupes_geometriques"] += len(reference)
        if essai < 160:
            verifier(clauses, bord, k, total)
    # Deux projections valides qui possèdent deux clauses d'égalité en commun.
    for p, q in ((1, 2), (2**1024 + 7, 3)):
        for parite in (0, 1):
            f = [(-p, q), (p, -q)] + xor((p, 8, 9), parite) + xor((q, 8, 9), parite)
            stats = verifier(f + [f[0], (9, -9)], {8, 9}, 2, total)
            assert (stats["candidats_positifs"], stats["retenus"]) == (2, 1)
    for f in ([], [()], [(1, -1)], [(1,), (-1,)]):
        verifier(f, {1, 4}, 2, total)
    print(dict(total))


if __name__ == "__main__":
    main()
