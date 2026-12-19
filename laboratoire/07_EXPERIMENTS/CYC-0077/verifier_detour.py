"""Explorer jusqu’au poids 28 la composante de l’hélice figée au poids 24."""

from collections import Counter, defaultdict, deque
from verifier_rayon import HELICE, cycles_caches, masque, reseau, verifier_cycle_dirige


TRAJET = (
    (317, 318, 432, 434, 436, 439, 456, 459, 576, 579, 581, 583),
    (308, 309, 448, 451, 452, 455, 572, 574, 594, 595, 717, 719),
    (452, 453, 528, 530, 552, 554, 572, 574, 673, 675, 718, 719),
    (1, 3, 164, 167, 308, 311, 453, 455, 576, 579, 720, 723),
    (441, 442, 461, 462, 481, 482, 525, 526, 545, 546, 565, 566),
    (296, 297, 317, 318, 442, 443, 458, 459, 461, 462, 480, 481),
    (504, 506, 525, 526, 545, 546, 673, 675, 712, 715, 717, 718),
    (432, 434, 456, 458, 480, 482, 504, 506, 528, 530, 552, 554),
    (565, 566, 588, 591, 593, 594, 712, 715),
    (13, 15, 152, 155, 296, 299, 441, 443, 588, 591, 732, 735),
)


def verifier():
    sites, aretes = reseau(6)
    arcs = [(u, v) if e % 4 < 2 else (v, u) for e, (u, v) in enumerate(aretes)]
    adjacences = [[] for _ in sites]
    for e, (a, b) in enumerate(aretes):
        if e:
            adjacences[a].append((b, e))
            adjacences[b].append((a, e))

    # À chacune des deux orientations d'un support correspond exactement une
    # intersection locale avec l'écart D. S'il reste au moins un bit requis,
    # l'indexer par l'un de ces bits évite de parcourir tout le catalogue.
    index = defaultdict(list)
    for cycle in cycles_caches(adjacences):
        support = masque(cycle)
        motif = masque(e for i, e in enumerate(cycle) if (i % 2 == 0) != (e % 4 < 2))
        for requis in (motif, support ^ motif):
            assert verifier_cycle_dirige(requis, support, arcs)
            variation = len(cycle) - 2 * requis.bit_count()
            index[requis & -requis].append((support, requis, variation))

    origine = masque(HELICE)
    assert verifier_cycle_dirige(0, origine, arcs)
    courant = origine
    profil = [courant.bit_count()]
    for cycle in TRAJET:
        support = masque(cycle)
        assert len(cycle) == support.bit_count() <= 12
        assert verifier_cycle_dirige(courant, support, arcs)
        courant ^= support
        profil.append(courant.bit_count())
    assert courant == 0 and max(profil) == 36
    print("Profil du trajet de l’hélice à P", profil)

    visites = {origine}
    file = deque([origine])
    while file:
        etat = file.popleft()
        poids = etat.bit_count()
        cles = [0]
        reste = etat
        while reste:
            bit = reste & -reste
            cles.append(bit)
            reste ^= bit
        for cle in cles:
            for support, requis, variation in index[cle]:
                if poids + variation <= 28 and support & etat == requis:
                    arrivee = etat ^ support
                    if arrivee not in visites:
                        visites.add(arrivee)
                        file.append(arrivee)
    effectifs = Counter(etat.bit_count() for etat in visites)
    assert 0 not in visites and len(visites) == 9048 and min(effectifs) == 24
    print("Composante de l’hélice sous le plafond 28", sorted(effectifs.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Exécuter le contrôle Python sans -O.")
    verifier()
