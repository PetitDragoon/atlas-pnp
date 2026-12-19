"""Certifier la descente de toute la fibre de période quatre et construire les chemins."""

import argparse
from collections import Counter
from dataclasses import dataclass
import gzip
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile

from b_supports import ARETES, RACINE, circuits, masque
from historique import Cycle, exclure

ICI = Path(__file__).resolve().parent
REFERENCE = sum(1 << e for e in range(256) if e % 4 in (0, 1))
TOUT = (1 << 256) - 1
EMPREINTE_CNF = "0c85ba361db2dd4079962da88cc966e2480dc6eb6d6126fa1dc82635e501ce81"


def score(ecart):
    return ecart.bit_count(), ecart


@dataclass(frozen=True)
class Regle:
    support: int
    initial: int
    cycles: tuple


def certifier_regle(codes, natifs):
    """Retrouver les bits initiaux nécessaires à chaque pas, puis rejouer en avant."""
    support = initial = changements = 0
    suite = []
    for code in codes:
        assert 1 <= abs(code) <= len(natifs)
        cycle = natifs[abs(code) - 1]
        exige = cycle.alternes if code > 0 else cycle.support ^ cycle.alternes
        avant = exige ^ (changements & cycle.support)
        assert (initial ^ avant) & support & cycle.support == 0
        initial |= avant
        support |= cycle.support
        changements ^= cycle.support
        suite.append(cycle)

    courant = initial
    for cycle in suite:
        assert cycle.support & ~support == 0 and cycle.dirige(courant)
        courant ^= cycle.support
    reference_locale = REFERENCE & support
    assert score(courant ^ reference_locale) < score(initial ^ reference_locale)
    return Regle(support, initial, tuple(suite))


def catalogue():
    natifs = sorted((Cycle.creer(c) for n in (6, 8) for _, c in circuits(n)),
                    key=lambda cycle: cycle.support)
    assert len({c.support for c in natifs}) == 903
    assert all(c.support & 1 == 0 for c in natifs)
    with gzip.open(ICI / "descentes.txt.gz", "rt", encoding="ascii") as donnees:
        regles = [certifier_regle(tuple(map(int, ligne.split())), natifs) for ligne in donnees]
    assert Counter(len(r.cycles) for r in regles) == {1: 903, 2: 23894, 3: 18752,
                                                       4: 8614, 5: 1824}
    assert len({(r.support, r.initial) for r in regles}) == len(regles)
    return regles


def verifier_etat(mot):
    assert 0 <= mot <= TOUT and mot & 1
    for site in range(128):
        assert sum((mot >> e) & 1 for e, bouts in enumerate(ARETES) if site in bouts) == 2


def ecrire_cnf(regles, chemin):
    clauses = [[1], exclure(TOUT, REFERENCE)]
    for site in range(128):
        incidences = [e + 1 for e, bouts in enumerate(ARETES) if site in bouts]
        assert len(incidences) == 4
        for triplet in combinations(incidences, 3):
            clauses.extend((triplet, tuple(-n for n in triplet)))
    clauses.extend(exclure(r.support, r.initial) for r in regles)
    assert len(clauses) == 55013
    with chemin.open("w", encoding="ascii", newline="\n") as fichier:
        print("p cnf 256", len(clauses), file=fichier)
        for clause in clauses:
            print(*clause, 0, file=fichier)
    assert sha256(chemin.read_bytes()).hexdigest() == EMPREINTE_CNF


def normaliser(mot, regles):
    verifier_etat(mot)
    chemin = []
    while mot != REFERENCE:
        regle = next(r for r in regles if mot & r.support == r.initial)
        precedent = score(mot ^ REFERENCE)
        for cycle in regle.cycles:
            assert cycle.dirige(mot)
            chemin.append(cycle)
            mot ^= cycle.support
        assert score(mot ^ REFERENCE) < precedent
    return chemin


def retourner(mot, etiquettes, regles):
    assert len(etiquettes) == len(set(etiquettes)) and len(etiquettes) >= 3
    assert all(1 <= e < 256 for e in etiquettes)
    sites = []
    for i, e in enumerate(etiquettes):
        communs = set(ARETES[e]) & set(ARETES[etiquettes[i - 1]])
        assert len(communs) == 1
        sites.append(communs.pop())
    assert len(set(sites)) == len(sites)
    cible = Cycle.creer(etiquettes)
    assert cible.dirige(mot)
    fin = mot ^ cible.support
    chemin = normaliser(mot, regles) + list(reversed(normaliser(fin, regles)))
    for c in chemin:
        assert c.dirige(mot)
        mot ^= c.support
    assert mot == fin
    return chemin


def prouver(cnf, temp):
    trace = temp / "descente.lrat"
    solveur = RACINE / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical"
    verdict = subprocess.run([solveur, "-q", "--lrat", "--no-binary", cnf, trace])
    if verdict.returncode != 20:
        raise RuntimeError(f"Verdict CaDiCaL inattendu : {verdict.returncode}")
    controleur = temp / "verifier-rup"
    subprocess.run(["c++", "-std=c++17", "-O2", ICI / "verifier_rup.cpp", "-o", controleur],
                   check=True)
    subprocess.run([controleur, cnf, trace], check=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les certificats demandent une exécution de Python sans -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf", type=Path, help="écrire la formule dont il faut prouver l'insatisfiabilité")
    parser.add_argument("--prouver", action="store_true", help="régénérer la trace LRAT et la contrôler")
    parser.add_argument("--mot", help="orientation initiale hexadécimale à normaliser vers P")
    parser.add_argument("--cycle", help="étiquettes cycliques séparées par des virgules, pour un retour exact")
    args = parser.parse_args()
    if args.cycle and not args.mot:
        parser.error("--cycle demande aussi --mot")
    regles = catalogue()
    verifier_etat(REFERENCE)
    if args.cnf:
        ecrire_cnf(regles, args.cnf)
    if args.prouver:
        with tempfile.TemporaryDirectory() as dossier:
            temp = Path(dossier)
            cnf = temp / "descente.cnf"
            ecrire_cnf(regles, cnf)
            prouver(cnf, temp)
    if args.mot:
        mot = int(args.mot, 16)
        if args.cycle:
            chemin = retourner(mot, tuple(map(int, args.cycle.split(","))), regles)
        else:
            chemin = normaliser(mot, regles)
        for cycle in chemin:
            print(*cycle.ordre)
    elif not args.prouver:
        print(len(regles), "règles de descente vérifiées.")
