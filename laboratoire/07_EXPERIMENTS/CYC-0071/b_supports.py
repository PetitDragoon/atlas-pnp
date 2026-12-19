"""Recenser les décagones cachés, leurs cordes et leurs chemins extérieurs courts."""
from collections import Counter
from pathlib import Path
import sys

RACINE = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(RACINE / "experiences"))
from reseau_glace import reseau


SITES, ARETES = reseau(4)
VOISINS = [[] for _ in SITES]
for numero, (a, b) in enumerate(ARETES):
    VOISINS[a].append((b, numero))
    VOISINS[b].append((a, numero))


def circuits(longueur):
    """Partir du site minimal et conserver un seul sens de parcours."""
    def rechercher(sites, etiquettes):
        dernier = sites[-1]
        for voisin, numero in VOISINS[dernier]:
            if numero == 0:
                continue
            if len(sites) == longueur:
                if voisin == sites[0] and sites[1] < dernier:
                    yield tuple(sites), tuple(etiquettes + [numero])
            elif voisin > sites[0] and voisin not in sites:
                yield from rechercher(sites + [voisin], etiquettes + [numero])

    for depart in range(len(SITES)):
        yield from rechercher([depart], [])


def raccourcis(sites, etiquettes):
    """Un chemin interne disjoint du circuit donnant deux cycles de longueur ≤ 8."""
    index = {v: i for i, v in enumerate(sites)}
    dedans = set(etiquettes)

    def chercher(depart, chemin, numeros):
        for suivant, numero in VOISINS[chemin[-1]]:
            if numero in dedans or suivant in chemin:
                continue
            trajet = numeros + [numero]
            if suivant in index:
                fin = index[suivant]
                if fin > depart and max(fin - depart, 10 + depart - fin) + len(trajet) <= 8:
                    yield tuple(trajet)
            elif len(trajet) < 3:
                yield from chercher(depart, chemin + [suivant], trajet)

    return tuple(p for i, v in enumerate(sites) for p in chercher(i, [v], []))


def masque(cycle):
    return sum(1 << e for e in cycle)


def catalogue():
    courts = {masque(c) for n in (6, 8) for _, c in circuits(n)}
    comptes, geometrie, recoupement = Counter(), Counter(), Counter()
    for sites, etiquettes in circuits(10):
        chemins = raccourcis(sites, etiquettes)
        cordes = [p[0] for p in chemins if len(p) == 1]
        classe = ("cachee" if any(e != 0 for e in cordes)
                  else "observee_seule" if 0 in cordes else "aucune")
        longueurs = tuple(sorted({len(p) for p in chemins if 0 not in p}))
        comptes[classe] += 1
        geometrie[classe, longueurs] += 1
        cible = masque(etiquettes)
        nb_paires = sum(cible ^ x in courts for x in courts) // 2
        nb_chemins = sum(0 not in p for p in chemins)
        recoupement[nb_chemins, nb_paires] += 1
        yield classe, sites, etiquettes, tuple(p for p in chemins if 0 not in p)
    assert sum(comptes.values()) == 5166
    print("Cordes", sorted(comptes.items()))
    print("Longueurs des chemins cachés", sorted(geometrie.items()))
    print("(chemins, paires de cycles)", sorted(recoupement.items()))


if __name__ == "__main__":
    for _ in catalogue():
        pass
