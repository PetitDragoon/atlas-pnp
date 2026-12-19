"""Attaque par clauses impliquées et contrôle d'une omission pour la découverte seule."""
from argparse import ArgumentParser
from itertools import product
import json
from pathlib import Path
import sys

from incidence import certifier, chercher, domaines_structurels

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[2] / "experiences"))
from essai_localisation_parite import lire_dimacs


def positions_de_base(lignes, noms):
    """Une ligne dépendante des précédentes ne peut rien changer si on l'écarte."""
    bits = {v: 1 << j for j, v in enumerate(noms)}
    pivots = {}
    positions = []
    for i, support in enumerate(lignes):
        ligne = sum(bits[v] for v in support)
        while ligne:
            pivot = ligne.bit_length()
            if pivot not in pivots:
                pivots[pivot] = ligne
                positions.append(i)
                break
            ligne ^= pivots[pivot]
    return positions


def chercher_avec_omission(clauses):
    """Omettre un support non signé distinct, puis certifier la formule intacte."""
    clauses = tuple(tuple(c) for c in clauses)
    _, _, domaines, initiaux = chercher(clauses)
    vus = set(map(tuple, domaines))
    solutions = {s.domaine: (s, None) for s in initiaux}
    occurrences = {}
    for indice, clause in enumerate(clauses, 1):
        lits = set(clause)
        if any(-lit in lits for lit in lits):
            continue
        support = tuple(sorted(abs(lit) for lit in lits))
        occurrences.setdefault(support, []).append(indice)
    lignes = tuple(occurrences)
    noms = sorted({v for ligne in lignes for v in ligne})
    positions = positions_de_base(lignes, noms)
    for i in positions:
        _, _, nouveaux = domaines_structurels(lignes[:i] + lignes[i + 1:], noms)
        for d in nouveaux:
            cle = tuple(d)
            if cle in vus:
                continue
            vus.add(cle)
            cert = certifier(clauses, cle)
            if cert is not None:
                solutions[cle] = (cert, occurrences[lignes[i]])
    return solutions, len(positions)


def mesurer(clauses, ajouts, groupe, references, attendu):
    formule = clauses + ajouts
    rang, dimension, _, directs = chercher(formule)
    solutions, essais = chercher_avec_omission(formule)
    assert not directs and dimension == 0
    assert set(solutions) == ({groupe} if attendu else set())
    temoin = certifier(formule, groupe)
    assert temoin is not None and len(temoin.clauses) == 250 + len(ajouts)
    origine = None
    if groupe in solutions:
        trouve, origine = solutions[groupe]
        assert origine == list(range(len(clauses) + 1, len(formule) + 1))
        assert trouve.indices == temoin.indices and set(origine) <= set(trouve.indices)
    return dict(clauses=len(formule), ajouts=ajouts, rang=rang, dimension=dimension,
                classes_certifiees_directes=len(directs), omissions_essayees=essais,
                domaines_certifies_apres_omission=[list(d) for d in sorted(solutions)],
                occurrences_du_support_omis=origine,
                retrouve=groupe in solutions, occurrences_certifiees_si_fourni=len(temoin.clauses),
                mots_admis=references)


def campagne():
    sys.path.insert(0, str(ICI.parent / "CYC-0019"))
    from anneaux import sat
    fichier = ICI / "tore-ternaire.cnf"
    clauses = list(lire_dimacs(fichier))
    groupe = tuple(range(11, 36))
    # Comparer les mots du bloc est un contrôle postérieur, indépendant du repéreur.
    # Les deux noms de masquage internes, absents du décor, sont propres à ce fichier.
    internes = set(range(5, 36)) | {68, 69}
    bloc = [c for c in clauses if any(abs(lit) in internes for lit in c)]
    assert len(bloc) == 296 and len(clauses) == 1592
    resultats = []
    # Une variable portée seulement par la ligne omise reste une colonne du noyau.
    unitaire, _ = chercher_avec_omission([(91,)])
    assert unitaire[(91,)][0].indices == (1,) and unitaire[(91,)][1] == [1]
    # Le même support omis peut fournir deux unités opposées au contrôle signé.
    signes_opposes = [(-1, 7, 11), (-1, 7, -11)]
    solutions, _ = chercher_avec_omission(clauses + signes_opposes)
    assert groupe not in solutions and certifier(clauses + signes_opposes, groupe) is None
    # La certification par 2-SAT s'arrête si la ligne rétablie a trois noms du candidat.
    largeur_trois = [(1, 2), (2, 3), (1, 2, 3)]
    assert domaines_structurels(largeur_trois[:2])[2] == ((1, 2, 3),)
    assert certifier(largeur_trois, (1, 2, 3)) is None
    for ajouts, attendu in (([(-1, 7, 11)], True),
                            ([(-1, 7, 11), (11, -1, 7)], True),
                            ([(-1, 7, 11), (-1, 7, 12)], False)):
        cible = bloc + ajouts
        assert not sat(bloc, {1: True, 7: False})
        admis = 0
        for mot in product((False, True), repeat=4):
            ok = sat(cible, dict(zip((1, 2, 3, 4), mot)))
            assert ok == bool(mot[-1] or sum(mot[:3]) % 2 == 0)
            admis += ok
        resultats.append(mesurer(clauses, ajouts, groupe, admis, attendu))
    return resultats


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, help="chercher sur un fichier entier quelconque")
    args = parser.parse_args()
    if args.cnf:
        solutions, essais = chercher_avec_omission(lire_dimacs(args.cnf))
        sortie = dict(omissions=essais, certificats=[
            dict(domaine=d, vrais=c.vrais, retirees=len(c.indices),
                 occurrences_du_support_omis=indices)
            for d, (c, indices) in solutions.items()])
    else:
        sortie = campagne()
    print(json.dumps(sortie, ensure_ascii=False, indent=2))
