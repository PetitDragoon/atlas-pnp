"""Comparer chaque mot du bord aux projections des modèles énumérés sur les noms bruts."""

from collections import Counter
from itertools import product
from random import Random

from substitution import compiler


def verifier(formule, bord, total):
    noms = sorted({abs(lit) for clause in formule for lit in clause} | set(bord))
    masque = set()
    for bits in product((0, 1), repeat=len(noms)):
        vrais = {v for v, bit in zip(noms, bits) if bit}
        if all(any((abs(lit) in vrais) == (lit > 0) for lit in c) for c in formule):
            masque.add(frozenset(vrais & bord))
    resultat = compiler(formule, bord)
    total[resultat.statut] += 1
    if resultat.statut != "refus":
        for bits in product((0, 1), repeat=len(bord)):
            vrais = frozenset(v for v, bit in zip(sorted(bord), bits) if bit)
            assert resultat.accepte(vrais) == (vrais in masque), (formule, bord, vrais)
            total["cles"] += 1
    return resultat


def signes(noms):
    return [tuple(n if bit else -n for n, bit in zip(noms, bits))
            for bits in product((0, 1), repeat=len(noms))]


def controles():
    total = Counter()
    trois = signes((2, 5, 17))
    deux = signes((2, 5))
    bords = [{n for n, b in zip((2, 5, 17), bits) if b}
             for bits in product((0, 1), repeat=3)]
    for masque in range(256):
        formule = [c for i, c in enumerate(trois) if masque >> i & 1]
        for bord in bords:
            verifier(formule, bord, total)
    for masque in range(16):
        binaires = [c for i, c in enumerate(deux) if masque >> i & 1]
        for ternaire in trois:
            for bord in bords:
                verifier([*binaires, ternaire], bord, total)

    rng = Random(12012)
    for _ in range(400):
        largeur = (1, 2, 2, 3, 3, 3)
        formule = [tuple(rng.choice((-1, 1)) * rng.randint(1, 6)
                         for _ in range(rng.choice(largeur))) for _ in range(rng.randint(1, 21))]
        bord = {v for v in range(1, 7) if rng.randrange(2)}
        verifier(formule, bord, total)

    # Même classe, deux noms de bord distincts, un privé et un nom libre au bord.
    distant = (1 << 4096) + 17
    egalites = [(-1, 2), (1, -2), (-2, distant), (2, -distant)]
    r = verifier(egalites, {1, distant, 77}, total)
    assert r.stats["substitutions"] == 1 and r.statut != "refus"
    opposes = [(-1, -2), (1, 2), (-2, -3), (2, 3), (1, -1), (-2, -3)]
    r = verifier(opposes, {1, 3}, total)
    assert r.stats["substitutions"] == 1
    r = verifier([*opposes, (1,), (-3,)], {1, 3}, total)
    assert r.statut != "refus" and not r.accepte({1, 3})
    r = verifier([(2,), (-2, 3, 3), (-3, 4, 5)], {4, 5}, total)
    assert r.stats["constantes"] == 2
    for f in ([], [()], [(), (3,)], [(1, -1), (2, -2)], [(7,), (-7,)]):
        verifier(f, {1, 7}, total)
    # Deux sélecteurs à quatre incidences peuvent dépendre de quatre ports.
    # Leur projection est le OU des quatre ports, hors du gabarit autorisé.
    quatre_ports = [(1, 2, 3), (1, -2, 4), (-1, 2, 5), (-1, -2, 6)]
    r = verifier(quatre_ports, {3, 4, 5, 6}, total)
    assert r.statut == "refus" and r.stats["condensations"] == 0
    print(dict(total))


if __name__ == "__main__":
    controles()
