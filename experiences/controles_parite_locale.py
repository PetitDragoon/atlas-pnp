"""Contrôles de parité gardée construits sans faire intervenir le sélecteur."""

from itertools import product
from random import Random

from decor_parite import PORTS, decor_irregulier, noms_de
from projections_sat import projeter


def _xor(a, b, sortie):
    """Exclure chacun des quatre triplets où sortie diffère de a XOR b."""
    return [(a, b, -sortie), (a, -b, sortie),
            (-a, b, sortie), (-a, -b, -sortie)]


def _bloc_direct(intact):
    premier = _xor(1, 2, 5)
    if not intact:
        # Pour a = b = 0 uniquement, le bit privé vaut désormais 1.
        premier[0] = (1, 2, 5)
    return premier + _xor(5, 3, 6) + [(4, -6)]


def _montage(graine, etats):
    """Mélanger en une seule fois les clauses et les noms de tous les décors."""
    rng = Random(graine)
    sources = []
    corriges = []
    decalage = 0
    for intact in etats:
        bloc = _bloc_direct(intact)
        decor = decor_irregulier(Random(rng.getrandbits(128)))
        indices = range(len(sources), len(sources) + len(bloc))
        corriges.append((indices, tuple(v + decalage for v in PORTS)))
        for clause in bloc + decor:
            sources.append(tuple(lit + decalage if lit > 0 else lit - decalage
                                 for lit in clause))
        decalage += max(noms_de(bloc + decor))

    noms = sorted(noms_de(sources))
    images = list(range(1, len(noms) + 1))
    rng.shuffle(images)
    image = {v: w if rng.getrandbits(1) else -w for v, w in zip(noms, images)}
    ordre = list(range(len(sources)))
    rng.shuffle(ordre)
    clauses = []
    for i in ordre:
        clause = [image[lit] if lit > 0 else -image[-lit] for lit in sources[i]]
        rng.shuffle(clause)
        clauses.append(tuple(clause))

    positions = {origine: i for i, origine in enumerate(ordre)}
    corrections = []
    for indices, ports in corriges:
        signes = [image[v] for v in ports]
        garde = signes[-1]
        corrections.append((frozenset(positions[i] for i in indices),
                            frozenset(map(abs, signes)), abs(garde), int(garde < 0),
                            sum(v < 0 for v in signes[:-1]) % 2))
    return clauses, corrections


def montage_controle(graine, intact=True):
    """Renvoyer les clauses et le corrigé du bloc intact, même pour le leurre."""
    clauses, (corrige,) = _montage(graine, [intact])
    return (clauses, *corrige)


def montage_double(graine):
    """Renvoyer les clauses et les deux corrigés de blocs à décors disjoints."""
    return _montage(graine, [True, True])


def verifier_controle(clauses, indices, ports, garde, active, parite, intact=True):
    """Énumérer les 64 affectations, puis comparer les 16 rôles possibles."""
    bloc = [c for i, c in enumerate(clauses) if i in indices]
    reste = [c for i, c in enumerate(clauses) if i not in indices]
    assert noms_de(bloc) & noms_de(reste) == ports
    assert len(bloc) == 9 and len(noms_de(bloc)) == 6 and len(ports) == 4
    bord = sorted(ports)
    support = projeter(bloc, bord)
    assert len(support) == 12
    roles = set()
    for position, nom in enumerate(bord):
        for valeur, cible in product((0, 1), repeat=2):
            table = {mot for mot in product((0, 1), repeat=4)
                     if mot[position] != valeur or (sum(mot) - mot[position]) % 2 == cible}
            if table == support:
                roles.add((nom, valeur, cible))
    assert roles == ({(garde, active, parite)} if intact else set())
    return support


if __name__ == "__main__":
    for graine in range(24):
        vrai = montage_controle(graine)
        faux = montage_controle(graine, intact=False)
        assert vrai[1:] == faux[1:]
        assert len(vrai[0]) == len(faux[0]) == 64
        for a, b in zip(vrai[0], faux[0]):
            assert tuple(map(abs, a)) == tuple(map(abs, b))
        assert sum(x != y for a, b in zip(vrai[0], faux[0]) for x, y in zip(a, b)) == 1
        support_vrai = verifier_controle(*vrai)
        support_faux = verifier_controle(*faux, intact=False)
        assert len(support_vrai ^ support_faux) == 2
        clauses, corriges = montage_double(graine)
        assert len(clauses) == 128 and len(corriges) == 2
        assert corriges[0][0].isdisjoint(corriges[1][0])
        assert corriges[0][1].isdisjoint(corriges[1][1])
        for corrige in corriges:
            verifier_controle(clauses, *corrige)
    print("24 graines vérifiées pour la parité directe, le leurre et le montage double.")
