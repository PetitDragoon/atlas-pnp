"""Certificats des retournements entre les deux orientations de la fiche 131."""

import json
from collections import deque

from essai_glace import bit_initial, verifier_orientation
from reseau_glace import reseau


def cycles_du_desaccord(aretes, depart, cible):
    """Suit l'unique arc sortant de désaccord à chaque site de cette paire."""
    suivant = {}
    for e, (u, v) in enumerate(aretes):
        if depart[e] != cible[e]:
            queue, tete = (u, v) if depart[e] else (v, u)
            assert queue not in suivant
            suivant[queue] = e, tete
    assert set(suivant) == {tete for _, tete in suivant.values()}
    cycles = []
    vus = set()
    for origine in sorted(suivant):
        if origine in vus:
            continue
        cycle = []
        site = origine
        while site not in vus:
            vus.add(site)
            e, site = suivant[site]
            cycle.append(e)
        assert site == origine
        cycles.append(cycle)
    return cycles


def retourner(aretes, bits, cycle):
    """Contrôle le sens actuel, la fermeture simple et la lecture avant inversion."""
    assert cycle and 0 not in cycle
    queues = [aretes[e][1 - bits[e]] for e in cycle]
    tetes = [aretes[e][bits[e]] for e in cycle]
    assert len(set(queues)) == len(cycle) and tetes == queues[1:] + queues[:1]
    for e in cycle:
        bits[e] ^= 1


def plus_court_cycle_cache(nb_sites, aretes, bits):
    """BFS depuis chaque site sur tout le graphe caché de l'état de départ."""
    sortants = [[] for _ in range(nb_sites)]
    for e, bouts in enumerate(aretes):
        if e:
            sortants[bouts[1 - bits[e]]].append(bouts[bits[e]])
    minimum = nb_sites + 1
    for racine in range(nb_sites):
        distance = [-1] * nb_sites
        distance[racine] = 0
        file = deque([racine])
        while file:
            u = file.popleft()
            longueur = distance[u] + 1
            if longueur >= minimum:
                continue
            for v in sortants[u]:
                if v == racine:
                    minimum = longueur
                elif distance[v] < 0:
                    distance[v] = longueur
                    file.append(v)
    return minimum if minimum <= nb_sites else None


def enumerer_quatre(aretes, depart, cycles):
    mot_initial = sum(bit << e for e, bit in enumerate(depart))
    mots = {mot_initial}
    for cycle in cycles:
        masque = sum(1 << e for e in cycle)
        mots.update({mot ^ masque for mot in mots})
    # Chaque site A a deux bits à 1 ; chaque B, de degré 4, en a également deux.
    incidences = [0] * 128
    for e, (u, v) in enumerate(aretes):
        incidences[u] |= 1 << e
        incidences[v] |= 1 << e
    assert len(mots) == 2**16
    for mot in mots:
        assert mot & 1 and all((mot & masque).bit_count() == 2 for masque in incidences)
    return mots


def experience(n):
    coords, aretes = reseau(n)
    depart = [int(e % 4 in (0, 1)) for e in range(len(aretes))]
    cible = [bit_initial(e) for e in range(len(aretes))]
    for bits in (depart, cible):
        verifier_orientation(len(coords), aretes, {0: 1}, bits)
    cycles = cycles_du_desaccord(aretes, depart, cible)
    assert len(cycles) == n**2 and all(len(c) == 2 * n for c in cycles)
    etat = depart.copy()
    for cycle in cycles:
        retourner(aretes, etat, cycle)
        verifier_orientation(len(coords), aretes, {0: 1}, etat)
    assert etat == cible
    plus_court = plus_court_cycle_cache(len(coords), aretes, depart)
    assert plus_court == 2 * n
    resultat = dict(periode=n, sites=len(coords), liaisons=len(aretes),
                    cycles_du_desaccord=len(cycles), longueur=2 * n,
                    plus_court_cycle_cache_initial=plus_court)
    if n == 4:
        mots = enumerer_quatre(aretes, depart, cycles)
        # Colonne (x,y)=(1,0) : A_k -> B_k -> A_(k+1).
        colonne = []
        for k in range(n):
            colonne.append(4 * (k * n**2 + 1))
            colonne.append(4 * (((k + 1) % n) * n**2 + 1) + 3)
        tiers = depart.copy()
        retourner(aretes, tiers, colonne)
        verifier_orientation(len(coords), aretes, {0: 1}, tiers)
        assert sum(bit << e for e, bit in enumerate(tiers)) not in mots
        resultat.update(chemin_en_liaisons=cycles, etats_distincts_verifies=len(mots),
                        cycle_vers_etat_exterieur=colonne)
    return resultat


if __name__ == "__main__":
    print(json.dumps([experience(n) for n in (2, 4, 6, 8)], ensure_ascii=False, indent=2))
