"""Localiser des composantes privées et projeter chaque candidat sur ses ports publics."""
import argparse
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0036"))
from interface import MOTS, compiler, lire_dimacs, tomographier
sys.path.insert(0, str(ICI.parent / "CYC-0004" / "deux_cnf"))
from supports import Mesures, clause_reduite, conjonction, projeter


@dataclass(frozen=True)
class Candidat:
    prives: frozenset[int]
    ports: tuple[int, ...]
    indices: tuple[int, ...]
    clauses: tuple[tuple[int, ...], ...]
    garde: int


@dataclass(frozen=True)
class Decouverte:
    candidats: tuple[Candidat, ...]
    composantes: int
    occurrences_publiques: int
    visites_voisins: int


def decouvrir(clauses, ports):
    """Le graphe brut conserve les multiplicités et exclut les sommets publics."""
    position = {abs(p): i for i, p in enumerate(ports)}
    if len(position) != len(ports) or 0 in position:
        raise ValueError("Les ports doivent être des littéraux de noms distincts et non nuls.")
    voisins = {}
    for c in clauses:
        if len(c) > 3 or 0 in c:
            raise ValueError("Une entrée de largeur au plus trois est requise.")
        prives = [abs(lit) for lit in c if abs(lit) not in position]
        if prives:
            racine = prives[0]
            liste = voisins.setdefault(racine, [])
            for v in prives[1:]:
                if v != racine:
                    liste.append(v)
                    voisins.setdefault(v, []).append(racine)

    composante, groupes = {}, []
    visites = 0
    for v in voisins:
        if v in composante:
            continue
        numero = len(groupes)
        groupe = set()
        composante[v] = numero
        pile = [v]
        while pile:
            u = pile.pop()
            groupe.add(u)
            for w in voisins[u]:
                visites += 1
                if w not in composante:
                    composante[w] = numero
                    pile.append(w)
        groupes.append(groupe)

    indices = [[] for _ in groupes]
    publiques = 0
    for i, c in enumerate(clauses, 1):
        numero = next((composante[abs(l)] for l in c if abs(l) in composante), None)
        if numero is None:
            publiques += 1
        else:
            indices[numero].append(i)

    candidats = []
    for groupe, lignes in zip(groupes, indices):
        bord = set()
        gardes = None
        binaire = False
        for i in lignes:
            clause = clauses[i - 1]
            attaches = {abs(l) for l in clause if abs(l) in position}
            bord.update(attaches)
            if len(clause) == 3:
                gardes = attaches.copy() if gardes is None else gardes & attaches
            if len(clause) == 2:
                binaire = True
        if len(bord) == 3 and binaire and gardes and len(gardes) == 1:
            interface = tuple(ports[i] for i in sorted(position[v] for v in bord))
            garde = ports[position[next(iter(gardes))]]
            candidats.append(Candidat(frozenset(groupe), interface, tuple(lignes),
                                      tuple(clauses[i - 1] for i in lignes), garde))
    return Decouverte(tuple(candidats), len(groupes), publiques, visites)


def reference_28(bloc):
    """Conditionner la garde puis appeler le projecteur original sur les deux 2-CNF."""
    indice = bloc.ports.index(bloc.garde)
    support, tranches = set(), []
    for bit in (0, 1):
        vrai = bloc.garde if bit else -bloc.garde
        reduites = []
        for c in bloc.clauses:
            if vrai in c:
                continue
            residuelle = tuple(lit for lit in c if lit != -vrai)
            if len(residuelle) > 2:
                raise ValueError("La garde doit rencontrer chaque ternaire.")
            courte = clause_reduite(residuelle)
            if courte is not None:
                reduites.append(courte)
        compteurs = Mesures()
        formule = projeter(conjonction(reduites), bloc.prives, compteurs)
        tranches.append(dict(bit=bit, clauses=formule, **asdict(compteurs)))
        for mot in MOTS:
            if mot[indice] == bit:
                vrais = {p if b else -p for p, b in zip(bloc.ports, mot)}
                if all(any(l in vrais for l in c) for c in formule):
                    support.add(mot)
    return support, tranches


def remplacer(clauses, bloc, support):
    """Remplacer un candidat par composante et son support sur ses ports, dans le fichier courant."""
    # Les indices bruts et la fermeture du domaine doivent appartenir au fichier courant.
    attendues = iter(zip(bloc.indices, bloc.clauses, strict=True))
    contexte = []
    for i, c in enumerate(clauses, 1):
        if bloc.prives.isdisjoint(map(abs, c)):
            contexte.append(c)
        elif next(attendues, None) != (i, c):
            raise ValueError("Les occurrences du domaine ont changé. Relocaliser le bloc.")
    if next(attendues, None) is not None:
        raise ValueError("Les occurrences du domaine ont changé. Relocaliser le bloc.")
    _, relation = compiler(bloc, support)
    return tuple(contexte) + relation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dimacs", type=Path)
    parser.add_argument("--ports", type=int, nargs="+", required=True)
    parser.add_argument("--projection", choices=("fiche28", "tomographie"), default="fiche28")
    args = parser.parse_args()
    clauses = tuple(lire_dimacs(args.dimacs))
    resultat = decouvrir(clauses, args.ports)
    inventaire = []
    for bloc in resultat.candidats:
        ligne = dict(prives=sorted(bloc.prives), indices=bloc.indices, ports=bloc.ports, garde=bloc.garde)
        if args.projection == "fiche28":
            support, ligne["tranches"] = reference_28(bloc)
        else:
            try:
                support, ligne["tranches"] = tomographier(bloc)
            except ValueError as erreur:
                ligne["refus"] = str(erreur)
                inventaire.append(ligne)
                continue
        ligne.update(support=sorted(support), relation=compiler(bloc, support)[1])
        inventaire.append(ligne)
    print(json.dumps(dict(composantes=resultat.composantes, candidats=inventaire), indent=2))


if __name__ == "__main__":
    main()
