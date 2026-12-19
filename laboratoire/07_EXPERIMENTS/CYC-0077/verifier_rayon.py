"""Contrôler exhaustivement la boule de Hamming ouverte de rayon 24 autour de P."""

from collections import Counter, defaultdict, deque
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "experiences"))
sys.path.insert(0, str(ICI.parent / "CYC-0075"))
from reseau_glace import reseau
from mobilite import cycles_caches


HELICE = (1, 3, 13, 15, 152, 155, 164, 167, 297, 299, 309, 311,
          436, 439, 448, 451, 581, 583, 593, 595, 720, 723, 732, 735)


def masque(support):
    return sum(1 << e for e in support)


def verifier_cycle_dirige(ecart, support, arcs):
    """Reconstituer le parcours dans P inversé sur ecart, depuis les incidences."""
    if not support or support & 1:
        return False
    suivant = {}
    reste = support
    while reste:
        bit = reste & -reste
        u, v = arcs[bit.bit_length() - 1]
        if bit & ecart:
            u, v = v, u
        if u in suivant:
            return False
        suivant[u] = v
        reste ^= bit
    depart = next(iter(suivant))
    u = depart
    for i in range(1, len(suivant) + 1):
        if u not in suivant:
            return False
        u = suivant[u]
        if u == depart:
            return i == len(suivant)
    return False


def enumerer_circuits(sorties, entrees, longueur_max):
    """Partir de chaque minimum possible et borner par une distance de retour."""
    for premier in range(len(sorties)):
        distance = {premier: 0}
        file = deque([premier])
        while file:
            v = file.popleft()
            for u in entrees[v]:
                if u >= premier and u not in distance and distance[v] + 1 < longueur_max:
                    distance[u] = distance[v] + 1
                    file.append(u)
        occupes = {premier}

        def prolonger(u, support, longueur):
            for v, e in sorties[u]:
                if v == premier:
                    yield support | (1 << e)
                elif v not in occupes and longueur + 1 + distance.get(v, longueur_max) <= longueur_max:
                    occupes.add(v)
                    yield from prolonger(v, support | (1 << e), longueur + 1)
                    occupes.remove(v)

        yield from prolonger(premier, 0, 0)


def chemins_courts(sorties):
    """Indexer les chemins orientés de P, jusqu’à six arêtes, par bouts et longueur."""
    chemins = defaultdict(list)
    for origine in range(len(sorties)):
        front = [(origine, 0)]
        for longueur in range(1, 7):
            front = [(v, support | (1 << e)) for u, support in front for v, e in sorties[u]]
            for v, support in front:
                chemins[origine, v, longueur].append(support)
    return chemins


def trouver_predecesseur(ecart, arcs, chemins, connus, cibles):
    """Essayer de remplacer un segment du circuit de P par un chemin de mêmes bouts."""
    longueur = ecart.bit_count()
    suivant = {}
    reste = ecart
    while reste:
        bit = reste & -reste
        u, v = arcs[bit.bit_length() - 1]
        suivant[u] = (v, bit)
        reste ^= bit
    for origine in suivant:
        u = origine
        retire = 0
        for taille in range(1, 12):
            u, bit = suivant[u]
            retire |= bit
            for cible in cibles:
                ajout = taille + cible - longueur
                if not 1 <= ajout <= 6 or taille + ajout > 12:
                    continue
                for chemin in chemins.get((origine, u, ajout), ()):
                    if chemin & ecart:
                        continue
                    mouvement = retire ^ chemin
                    arrivee = ecart ^ mouvement
                    if arrivee in connus and verifier_cycle_dirige(ecart, mouvement, arcs):
                        assert mouvement.bit_count() <= 12 and arrivee.bit_count() == cible
                        return arrivee
    return None


def verifier():
    sites, aretes = reseau(6)
    arcs = [(a, b) if e % 4 in (0, 1) else (b, a) for e, (a, b) in enumerate(aretes)]
    assert Counter(u for u, _ in arcs) == Counter({u: 2 for u in range(len(sites))})
    assert Counter(v for _, v in arcs) == Counter({v: 2 for v in range(len(sites))})
    sorties = [[] for _ in sites]
    entrees = [[] for _ in sites]
    adjacences = [[] for _ in sites]
    for e, (u, v) in enumerate(arcs):
        if e:
            sorties[u].append((v, e))
            entrees[v].append(u)
            adjacences[u].append((v, e))
            adjacences[v].append((u, e))

    circuits = defaultdict(set)
    for support in enumerer_circuits(sorties, entrees, 23):
        famille = circuits[support.bit_count()]
        assert support not in famille
        famille.add(support)
    effectifs = {longueur: len(famille) for longueur, famille in circuits.items()}
    assert effectifs == {12: 781, 16: 22260, 20: 319032}
    print("Circuits dirigés en P par longueur", sorted(effectifs.items()))

    douze = set()
    helice = masque(HELICE)
    assert helice.bit_count() == 24 and verifier_cycle_dirige(0, helice, arcs)
    sorties_helice = Counter()
    nb_supports = 0
    for cycle in cycles_caches(adjacences):
        nb_supports += 1
        support = masque(cycle)
        if verifier_cycle_dirige(0, support, arcs):
            douze.add(support)
        if verifier_cycle_dirige(helice, support, arcs):
            sorties_helice[(helice ^ support).bit_count()] += 1
    assert nb_supports == 55857 and douze == circuits[12]
    assert sorties_helice == {28: 70, 32: 164, 36: 659}
    print("Supports simples cachés de longueur ≤ 12 relus", nb_supports)
    print("Poids après un mouvement depuis l’hélice", sorted(sorties_helice.items()))

    chemins = chemins_courts(sorties)
    connus = {0: 0}
    for support in douze:
        assert verifier_cycle_dirige(support, support, arcs)
        connus[support] = 1
    for longueur in (16, 20):
        restants = circuits[longueur].copy()
        plus_courts = [k for k in (12, 16) if k < longueur]
        for cibles in (plus_courts, [longueur]):
            nouveaux = {}
            for ecart in restants:
                arrivee = trouver_predecesseur(ecart, arcs, chemins, connus, cibles)
                if arrivee is not None:
                    nouveaux[ecart] = connus[arrivee] + 1
            print("Poids", longueur, "vers", cibles, "états certifiés", len(nouveaux))
            connus.update(nouveaux)
            restants.difference_update(nouveaux)
        assert not restants
    assert len(connus) == 342074 and max(connus.values()) <= 5
    print("États certifiés, P compris", len(connus), "maximum des trajets", max(connus.values()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Exécuter le contrôle Python sans -O.")
    verifier()
