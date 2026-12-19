"""Descente vérifiée pour tout état de période six à distance de P inférieure à 24."""

from collections import Counter, deque
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "experiences"))
sys.path.insert(0, str(ICI.parent / "CYC-0075"))
from mobilite import cycles_caches, verifier_support
from reseau_glace import reseau


def circuits_orientes(successeurs, predecesseurs, plafond):
    """Une origine minimale par circuit. La distance de retour minore la longueur du chemin restant."""
    for origine in range(len(successeurs)):
        retour = {origine: 0}
        file = deque([origine])
        while file:
            v = file.popleft()
            for u in predecesseurs[v]:
                if u > origine and u not in retour and retour[v] + 1 < plafond:
                    retour[u] = retour[v] + 1
                    file.append(u)

        visites = {origine}

        def prolonger(u, taille, masque, chemin):
            for v, e in successeurs[u]:
                nouveau = masque | (1 << e)
                if v == origine:
                    yield nouveau, sorted((*chemin, e))
                elif v not in visites and taille + 1 + retour.get(v, plafond) <= plafond:
                    visites.add(v)
                    chemin.append(e)
                    yield from prolonger(v, taille + 1, nouveau, chemin)
                    chemin.pop()
                    visites.remove(v)

        yield from prolonger(origine, 0, 0, [])


def preparer(aretes, nb_sites, reference):
    voisins = [[] for _ in range(nb_sites)]
    successeurs = [[] for _ in voisins]
    predecesseurs = [[] for _ in voisins]
    for e, (a, b) in enumerate(aretes):
        if e:
            voisins[a].append((b, e))
            voisins[b].append((a, e))
            u, v = (a, b) if reference >> e & 1 else (b, a)
            successeurs[u].append((v, e))
            predecesseurs[v].append(u)

    regles = []
    index = [{} for _ in aretes]
    for cycle in cycles_caches(voisins):
        verifier_support(cycle, aretes)
        support = sum(1 << e for e in cycle)
        alternance = sum(1 << e for e in cycle[::2])
        for sens in (alternance, support ^ alternance):
            requis = sens ^ (support & reference)
            regles.append((support, requis))
            oppose = support ^ requis
            if (oppose.bit_count(), oppose) < (requis.bit_count(), requis):
                premier = (requis & -requis).bit_length() - 1
                dernier = requis.bit_length() - 1
                index[premier].setdefault(dernier, []).append((support, requis))
    assert len(regles) == 2 * 55857
    return successeurs, predecesseurs, regles, index


def descentes(mot, bits, index):
    for i, e in enumerate(bits):
        ligne = index[e]
        for f in bits[i + 1:]:
            for support, requis in ligne.get(f, ()):
                if mot & support == requis:
                    yield mot ^ support


def positions(mot):
    while mot:
        bit = mot & -mot
        yield bit.bit_length() - 1
        mot ^= bit


def rang(mot):
    return mot.bit_count(), mot


def raccorder(mot, regles, index):
    """Aux puits à un pas, rejouer deux mouvements et comparer les deux extrémités."""
    for support, requis in regles:
        if mot & support == requis:
            milieu = mot ^ support
            for fin in descentes(milieu, list(positions(milieu)), index):
                if rang(fin) < rang(mot):
                    return support, milieu ^ fin, milieu.bit_count(), fin.bit_count()
    raise ValueError(f"Aucun détour certifié pour {mot:x}")


def verifier():
    sites, aretes = reseau(6)
    reference = sum(1 << e for e in range(len(aretes)) if e % 4 < 2)
    succ, pred, regles, index = preparer(aretes, len(sites), reference)
    totaux, directs, detours = Counter(), Counter(), Counter()
    for mot, bits in circuits_orientes(succ, pred, 23):
        taille = len(bits)
        assert taille == mot.bit_count() and not mot & 1
        totaux[taille] += 1
        if next(descentes(mot, bits, index), None) is not None:
            directs[taille] += 1
        else:
            _, _, milieu, fin = raccorder(mot, regles, index)
            detours[taille, milieu, fin] += 1
    assert totaux == {12: 781, 16: 22260, 20: 319032}
    assert directs == {12: 781, 16: 22260, 20: 319021}
    assert sum(detours.values()) == 11
    print("Distance, états, descentes en un pas")
    for h in sorted(totaux):
        print(h, totaux[h], directs[h])
    print("Détours (départ, intermédiaire, arrivée), effectif", dict(detours))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Exécuter sans -O pour conserver les contrôles.")
    verifier()
