"""Certifier que toute orientation de la fibre de période six admet un mouvement court."""

import argparse
from collections import Counter, deque
from hashlib import sha256
from itertools import combinations
import lzma
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ICI = Path(__file__).resolve().parent
PROJET = ICI.parents[2]
sys.path.insert(0, str(PROJET / "experiences"))
sys.path.insert(0, str(ICI.parent / "CYC-0071"))
from reseau_glace import reseau
from verifier_lrat import verifier_lrat


def cycles_caches(adjacences):
    """Énumérer les cycles cachés dans un ordre canonique, avec borne de retour."""
    for depart in range(len(adjacences)):
        # Les sites plus petits que le départ ne peuvent appartenir au parcours.
        distance = {depart: 0}
        file = deque([depart])
        while file:
            v = file.popleft()
            if distance[v] < 6:
                for w, _ in adjacences[v]:
                    if w >= depart and w not in distance:
                        distance[w] = distance[v] + 1
                        file.append(w)

        occupes = {depart}
        chemin = []

        def prolonger(v, premier):
            for w, e in adjacences[v]:
                if w == depart:
                    if len(chemin) >= 3 and premier < v:
                        yield (*chemin, e)
                elif w > depart and w not in occupes and len(chemin) + 1 + distance.get(w, 13) <= 12:
                    occupes.add(w)
                    chemin.append(e)
                    yield from prolonger(w, w if premier is None else premier)
                    chemin.pop()
                    occupes.remove(w)

        yield from prolonger(depart, None)


def verifier_support(cycle, aretes):
    """Reconstruire les sommets dans l’ordre à partir des véritables incidences."""
    assert 0 not in cycle and 4 <= len(cycle) <= 12 and len(cycle) % 2 == 0
    assert len(set(cycle)) == len(cycle)
    sites = []
    for i, e in enumerate(cycle):
        commun = set(aretes[e]).intersection(aretes[cycle[i - 1]])
        assert len(commun) == 1
        sites.append(commun.pop())
    assert len(set(sites)) == len(cycle)
    for i, e in enumerate(cycle):
        assert {sites[i], sites[(i + 1) % len(cycle)]} == set(aretes[e])


def controle_reference(aretes, n_sites):
    """Calculer les plus courts retours dans P par BFS orientée, sans catalogue."""
    entrants = [0] * n_sites
    sortants = [0] * n_sites
    arcs = []
    successeurs = [[] for _ in range(n_sites)]
    for e, (a, b) in enumerate(aretes):
        u, v = (a, b) if e % 4 in (0, 1) else (b, a)
        sortants[u] += 1
        entrants[v] += 1
        if e == 0:
            assert (u, v) == (a, b)
        else:
            arcs.append((u, v))
            successeurs[u].append(v)
    assert all(x == 2 for x in entrants + sortants)
    distances = []
    for origine in range(n_sites):
        d = {origine: 0}
        file = deque([origine])
        while file:
            v = file.popleft()
            for w in successeurs[v]:
                if w not in d:
                    d[w] = d[v] + 1
                    file.append(w)
        distances.append(d)
    return min(1 + distances[v][u] for u, v in arcs if u in distances[v])


def construire():
    coordonnees, aretes = reseau(6)
    n_sites = len(coordonnees)
    assert (n_sites, len(aretes)) == (432, 864)
    assert all(a % 2 == 0 and b % 2 == 1 for a, b in aretes)
    incidences = [[] for _ in coordonnees]
    adjacences = [[] for _ in coordonnees]
    for e, (a, b) in enumerate(aretes):
        incidences[a].append(e + 1)
        incidences[b].append(e + 1)
        if e:
            adjacences[a].append((b, e))
            adjacences[b].append((a, e))

    clauses = [(1,)]
    for incidentes in incidences:
        assert len(incidentes) == 4
        for triplet in combinations(incidentes, 3):
            clauses.extend((triplet, tuple(-i for i in triplet)))

    comptes = Counter()
    supports = set()
    for c in cycles_caches(adjacences):
        verifier_support(c, aretes)
        canonique = tuple(sorted(c))
        assert canonique not in supports
        supports.add(canonique)
        comptes[len(c)] += 1
        clause = tuple((e + 1) if i % 2 == 0 else -(e + 1) for i, e in enumerate(c))
        clauses.extend((clause, tuple(-i for i in clause)))
    assert comptes == {6: 858, 8: 1284, 10: 10248, 12: 43467}
    assert len(clauses) == 115171
    minimum = controle_reference(aretes, n_sites)
    assert minimum == 12
    return clauses, comptes, minimum


def ecrire_dimacs(clauses, chemin):
    with chemin.open("w", encoding="ascii", newline="\n") as fichier:
        print("p cnf", 864, len(clauses), file=fichier)
        for c in clauses:
            print(*c, 0, file=fichier)


def prouver(clauses, solveur):
    with tempfile.TemporaryDirectory() as dossier:
        cnf = Path(dossier) / "mobilite.cnf"
        preuve = Path(dossier) / "mobilite.lrat"
        ecrire_dimacs(clauses, cnf)
        verdict = subprocess.run([solveur, "-q", "--lrat", "--no-binary", cnf, preuve])
        if verdict.returncode != 20:
            raise RuntimeError(f"Code retour de CaDiCaL inattendu : {verdict.returncode}")
        ajouts = verifier_lrat(clauses, preuve)
        print("Ajouts RUP vérifiés jusqu’à la clause vide :", ajouts)
        print("SHA-256 DIMACS :", sha256(cnf.read_bytes()).hexdigest())
        print("SHA-256 LRAT :", sha256(preuve.read_bytes()).hexdigest())


def verifier_archive(clauses):
    with tempfile.TemporaryDirectory() as dossier:
        trace = Path(dossier) / "mobilite.lrat"
        with lzma.open(ICI / "mobilite.lrat.xz", "rb") as archive, trace.open("wb") as sortie:
            shutil.copyfileobj(archive, sortie)
        ajouts = verifier_lrat(clauses, trace)
        print("Ajouts RUP du certificat archivé vérifiés jusqu’à la clause vide :", ajouts)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Le contrôle des certificats demande Python sans -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prouver", action="store_true", help="produire puis vérifier la réfutation")
    parser.add_argument("--verifier", action="store_true", help="vérifier le certificat archivé sans solveur")
    parser.add_argument("--cnf", type=Path, help="écrire la formule DIMACS")
    parser.add_argument("--solveur", type=Path, help="chemin d’un exécutable CaDiCaL avec LRAT texte",
                        default=PROJET / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical")
    args = parser.parse_args()
    clauses, comptes, minimum = construire()
    print("Cycles cachés par longueur :", sorted(comptes.items()))
    print("Plus court mouvement depuis P :", minimum)
    if args.cnf:
        ecrire_dimacs(clauses, args.cnf)
    if args.verifier:
        verifier_archive(clauses)
    if args.prouver:
        prouver(clauses, args.solveur)
