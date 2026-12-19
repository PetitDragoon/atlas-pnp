"""Certificat fini de couverture des implicats extérieurs sur les 71 noms historiques."""

from itertools import combinations, product
import json
from pathlib import Path

from minimales import Propagation, analyser_minimales, lire_dimacs


def modeles_verifies(formule, domaine):
    """Construire des modèles témoins. Chaque valuation retenue est relue sur F."""
    modeles = []
    externes = set(range(36, 68))
    for x, y, z, garde in product((False, True), repeat=4):
        xy = x ^ y
        sorties = (x, y, z, garde, xy, xy ^ z, x or y, x and y, xy or z, xy and z)
        if not (garde or not (xy ^ z)) or sum(sorties[:4]) < 3:
            continue
        vrais_bloc = {i for i, bit in enumerate(sorties, 1) if bit} | domaine
        for zero in (None, *sorted(externes)):
            if zero is not None and sum(sorties[:4]) < 4:
                continue
            for bits in product((False, True), repeat=4):
                frais = {i for i, bit in enumerate(bits, 68) if bit}
                vrais = vrais_bloc | (externes - {zero}) | frais
                if all(any((abs(lit) in vrais) == (lit > 0) for lit in c) for c in formule):
                    modeles.append(vrais)
    return modeles


def composantes(aretes):
    voisins = {}
    for a, b in aretes:
        voisins.setdefault(a, set()).add(b)
        voisins.setdefault(b, set()).add(a)
    restantes = set(voisins)
    tailles = []
    while restantes:
        pile = [min(restantes)]
        visite = set()
        while pile:
            v = pile.pop()
            if v not in visite:
                visite.add(v)
                pile.extend(voisins[v] - visite)
        restantes.difference_update(visite)
        tailles.append(len(visite))
    return sorted(tailles)


def campagne():
    source = Path(__file__).resolve().parents[1] / "CYC-0021" / "tore-ternaire.cnf"
    f = lire_dimacs(source)
    h = set(range(11, 36))
    dehors = sorted({abs(lit) for c in f for lit in c} - h)
    base = analyser_minimales(f)
    index = Propagation((*f, *base.paires, *((v,) for v in base.unites)))
    modeles = modeles_verifies(f, h)
    sondes = [(s*v,) for v in dehors for s in (-1, 1)]
    sondes += [(s*v, t*w) for v, w in combinations(dehors, 2) for s, t in product((-1, 1), repeat=2)]
    comptes = {1: [0, 0], 2: [0, 0]}
    unites = set()
    for clause in sondes:
        conflit = index.conflit(tuple(-lit for lit in clause))
        refutee = any(all((abs(lit) in vrais) != (lit > 0) for lit in clause) for vrais in modeles)
        assert conflit != refutee, clause
        comptes[len(clause)][0 if conflit else 1] += 1
        if conflit and len(clause) == 1:
            unites.add(clause[0])
    assert unites == base.unites == {4, 7}
    touchees = [c for c in f if any(abs(v) in h for v in c)]
    assert len(touchees) == 250 and all(any(v in h for v in c) and any(-v in h for v in c)
                                        for c in touchees)
    # Une valuation extérieure satisfait par elle-même toutes les clauses du fichier.
    libre = next(m for m in modeles if all(any(abs(v) not in h and (abs(v) in m) == (v > 0)
                                                for v in c) for c in f))
    couches = []
    for v in (1, 2):
        aretes = [tuple(abs(lit) for lit in c if abs(lit) in h) for c in touchees if v in c]
        assert len(set(frozenset(e) for e in aretes)) == len(aretes) == 25
        assert all(len(e) == 2 for e in aretes)
        assert all(sum(n in e for e in aretes) == 2 for n in h)
        assert composantes(aretes) == [5] * 5
        couches.append(aretes)
    assert composantes(couches[0] + couches[1]) == [25]
    return dict(noms_exterieurs=len(dehors), modeles_relus=len(modeles),
                sondes=len(sondes), unites_par_conflit=comptes[1][0], unites_par_contre_modele=comptes[1][1],
                binaires_par_conflit=comptes[2][0], binaires_par_contre_modele=comptes[2][1],
                unites_impliquees=sorted(unites), noms_vrais_fibre_libre=sorted(libre-h),
                cycles_par_couche=[5, 5], longueur_cycle=5, composante_reunie=25)


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
