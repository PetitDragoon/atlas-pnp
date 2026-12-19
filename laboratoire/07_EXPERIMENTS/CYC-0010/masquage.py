"""Objection masquée et essai de condensation sur le bord du nœud observé."""

from argparse import ArgumentParser
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations, product
import json
from pathlib import Path
from random import Random
import sys

EXPERIENCES = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPERIENCES / "CYC-0008"))
from adversaire import construire, feuilles, localiser, sat
from fusion import geometrie
from regle import selectionner


@dataclass
class Temoin:
    clauses: tuple
    bloc: frozenset
    x: tuple
    a: int
    privees: frozenset
    contraction_attendue: Counter
    modele: frozenset


def vrai(lit, affectation):
    return (abs(lit) in affectation) == (lit > 0)


def masquer(n, renommer):
    chaine = construire(n)
    locales = [chaine.clauses[i] for i in sorted(chaine.bloc)]
    # Les 2n noms utiles de la chaîne précèdent les nouvelles variables.
    frais = 2 * n + 1
    auxiliaires = set()
    etiquetees = []
    modele = set((*chaine.x, chaine.a, *chaine.privees[1::2]))
    for clause in locales:
        if len(clause) == 2:
            etiquetees.append((clause, True))
            continue
        l1, l2, l3 = clause
        t, s = frais, frais + 1
        frais += 2
        auxiliaires.update((t, s))
        choix = next(i for i, lit in enumerate(clause) if vrai(lit, modele))
        if choix == 1:
            modele.add(s)
        elif choix == 2:
            modele.add(t)
        etiquetees.extend((c, True) for c in
                          ((l1, t, s), (l2, t, -s), (l3, -t, s), (l3, -t, -s)))
    noms_bloc = frais - 1
    clique = (*chaine.x, chaine.a, *range(frais, frais + noms_bloc - n))
    assert len(clique) == noms_bloc + 1
    modele.update(clique)
    etiquetees.extend((c, False) for c in combinations(clique, 2))

    noms = list(range(1, max(clique) + 1))
    if renommer:
        Random(10100 + n).shuffle(noms)
        Random(20100 + n).shuffle(etiquetees)
        etiquetees = [(c[::-1], b) for c, b in etiquetees]

    def image(lit):
        return noms[abs(lit) - 1] * (1 if lit > 0 else -1)

    clauses = tuple(tuple(map(image, c)) for c, _ in etiquetees)
    return Temoin(
        clauses, frozenset(i for i, (_, b) in enumerate(etiquetees) if b),
        tuple(map(image, chaine.x)), image(chaine.a),
        frozenset(map(image, set(chaine.privees) | auxiliaires)),
        Counter(tuple(sorted(map(image, c))) for c in locales),
        frozenset(map(image, modele)),
    )


def condenser(clauses, bord):
    """Règle expérimentale aveugle aux noms, au témoin et à l'ordre du plan."""
    occurrences = defaultdict(list)
    for i, clause in enumerate(clauses):
        for nom in {abs(lit) for lit in clause} - bord:
            occurrences[nom].append(i)
    groupes = defaultdict(list)
    for nom, indices in occurrences.items():
        if len(indices) == 4:
            groupes[tuple(indices)].append(nom)

    retirees, remplacements = set(), []
    evaluations = 0
    for indices, noms in groupes.items():
        if len(noms) != 2:
            continue
        locales = [clauses[i] for i in indices]
        peripherie = sorted({abs(lit) for c in locales for lit in c} - set(noms))
        if len(peripherie) > 3:
            continue
        interdites = []
        for mot in product((False, True), repeat=len(peripherie)):
            vrais = {v for v, bit in zip(peripherie, mot) if bit}
            admis = False
            for bits in product((False, True), repeat=2):
                valeurs = vrais | {v for v, bit in zip(noms, bits) if bit}
                evaluations += 1
                if all(any(vrai(lit, valeurs) for lit in c) for c in locales):
                    admis = True
                    break
            if not admis:
                interdites.append(tuple(-v if bit else v for v, bit in zip(peripherie, mot)))
        if len(interdites) == 1:
            # Des paires distinctes sont disjointes. Une clause de largeur trois
            # ne peut contenir deux paires disjointes de deux noms.
            assert retirees.isdisjoint(indices)
            retirees.update(indices)
            remplacements.append(interdites[0])
    conservees = [c for i, c in enumerate(clauses) if i not in retirees]
    return conservees + remplacements, len(remplacements), evaluations


def campagne(n, renommer, n_oracle):
    from moteur import compiler, compiler_noeud

    temoin = masquer(n, renommer)
    clauses = temoin.clauses
    plan = selectionner(clauses)
    assert set(plan.ordre[:len(temoin.privees)]) == temoin.privees
    indice = localiser(plan, temoin.bloc)
    assert feuilles(plan, indice) == temoin.bloc
    geo = geometrie(clauses, plan)
    bord = set(geo.variables(geo.bords[indice]))
    assert bord == {*temoin.x, temoin.a}
    locales = [clauses[j] for j in sorted(temoin.bloc)]
    assert all(any(vrai(lit, temoin.modele) for lit in c) for c in clauses)

    sortie = compiler_noeud(clauses, plan, geo, indice)
    assert sortie.statut == "refus" and sortie.stats["paquets"] == 0
    assert sortie.motif["clauses_mixtes"] == len(locales)
    preuve = sortie.motif["resolution"]
    pivot = preuve["pivot"]
    pos, neg = set(preuve["positive"]), set(preuve["negative"])
    resolvante = (pos - {pivot}) | (neg - {-pivot})
    assert pivot in pos and -pivot in neg
    assert resolvante == set(preuve["resolvante"]) and len(resolvante) > 3
    assert all(-lit not in resolvante for lit in resolvante)

    red, compte, evaluations = condenser(locales, bord)
    assert compte == 4 * (n - 1)
    assert Counter(tuple(sorted(c)) for c in red) == temoin.contraction_attendue
    reparee = compiler(red, bord)
    assert reparee.statut == "affine" and reparee.stats["paquets"] == n - 1
    oracle = None
    if n <= n_oracle:
        noms = (*temoin.x, temoin.a)
        admis = 0
        for mot in product((False, True), repeat=len(noms)):
            affectation = dict(zip(noms, mot))
            reference = sat(locales, affectation.copy())
            attendu = mot[-1] or sum(mot[:-1]) % 2 == 0
            vrais = {v for v, bit in affectation.items() if bit}
            assert reference == attendu == reparee.accepte(vrais)
            admis += int(reference)
        oracle = {"mots": 2 ** (n + 1), "admis": admis}
    return {
        "n": n, "presentation": "R" if renommer else "I", "clauses": len(clauses),
        "noeud": indice, "methode": plan.methode, "bord": len(bord),
        "clauses_bloc": len(locales), "paquets_masques": sortie.stats["paquets"],
        "mixtes": sortie.motif["clauses_mixtes"], "statut": sortie.statut,
        "pivot": pivot, "positive": sorted(pos), "negative": sorted(neg),
        "resolvante": sorted(resolvante), "paires_condensees": compte,
        "evaluations_locales": evaluations, "paquets_retrouves": reparee.stats["paquets"],
        "branches": len(reparee.branches), "oracle": oracle, "modele_global_verifie": True,
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("tailles", type=int, nargs="*", default=[3, 4, 5, 6, 8, 16, 32])
    parser.add_argument("--oracle-jusqua", type=int, default=6)
    args = parser.parse_args()
    mesures = [campagne(n, r, args.oracle_jusqua) for n in args.tailles for r in (False, True)]
    print(json.dumps(mesures, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
