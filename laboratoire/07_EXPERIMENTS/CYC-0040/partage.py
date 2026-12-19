"""Séparer un cœur XOR reconnaissable puis projeter un bloc sur son interface réelle."""
import argparse
from collections import defaultdict
from dataclasses import dataclass
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0038"))
from blocs import Mesures, clause_reduite, conjonction, lire_dimacs, projeter
from decision import decider


@dataclass(frozen=True)
class Bloc:
    indices: tuple[int, ...]
    ports: tuple[int, ...]
    etats: tuple[int, ...]
    interieurs: frozenset[int]
    garde: int | None
    projectable: bool


@dataclass(frozen=True)
class Decoupage:
    clauses: tuple[tuple[int, ...], ...]
    ancres: frozenset[int]
    blocs: tuple[Bloc, ...]
    publics: tuple[int, ...]


def simplifier_clause(c):
    """Simplification logique après attribution des occurrences et des états incidents."""
    signes = set(c)
    if any(-l in signes for l in signes):
        return None
    return tuple(dict.fromkeys(c))


def reperer_quartets(clauses, publics):
    groupes = defaultdict(dict)
    for i, c in enumerate(clauses):
        if len(c) != 3:
            continue
        noms = tuple(sorted(map(abs, c)))
        if len(set(noms)) == 3 and sum(v in publics for v in noms) == 1:
            signes = tuple(v if v in c else -v for v in noms)
            groupes[noms].setdefault(signes, []).append(i)
    ancres = set()
    for motifs in groupes.values():
        parites = {sum(l < 0 for l in motif) % 2 for motif in motifs}
        if len(motifs) == 4 and len(parites) == 1:
            for occurrences in motifs.values():
                ancres.update(occurrences)
    return ancres


def decouvrir(clauses, ports):
    """Aucun nom d’état, indice de bloc ou nombre de liaisons en entrée."""
    brutes = tuple(tuple(c) for c in clauses)
    publics = set(map(abs, ports))
    if len(publics) != len(ports) or 0 in publics:
        raise ValueError("Les ports doivent être des littéraux distincts en valeur absolue.")
    if any(len(c) > 3 or 0 in c for c in brutes):
        raise ValueError("La découverte exige des occurrences de largeur au plus trois.")
    ancres = reperer_quartets(brutes, publics)
    exterieurs = {abs(l) for i in ancres for l in brutes[i] if abs(l) not in publics}
    voisins = {}
    for i, c in enumerate(brutes):
        if i in ancres:
            continue
        prives = [abs(l) for l in c if abs(l) not in publics]
        if prives:
            liste = voisins.setdefault(prives[0], [])
            for v in prives[1:]:
                liste.append(v)
                voisins.setdefault(v, []).append(prives[0])

    numero, domaines = {}, []
    for depart in voisins:
        if depart in numero:
            continue
        k = len(domaines)
        numero[depart] = k
        domaine, pile = [], [depart]
        while pile:
            v = pile.pop()
            domaine.append(v)
            for w in voisins[v]:
                if w not in numero:
                    numero[w] = k
                    pile.append(w)
        domaines.append(domaine)

    lignes = [[] for _ in domaines]
    interfaces = [[] for _ in domaines]
    groupes_publics = defaultdict(set)
    gardes = [None for _ in domaines]
    for i, c in enumerate(brutes):
        if i in ancres:
            continue
        k = next((numero[abs(l)] for l in c if abs(l) in numero), None)
        if k is None:
            continue
        lignes[k].append(i)
        attaches = {abs(l) for l in c if abs(l) in publics}
        for p in attaches:
            groupes_publics[p].add(k)
        if len(c) == 3 and len(set(map(abs, c))) == 3:
            gardes[k] = attaches if gardes[k] is None else gardes[k] & attaches
    for p in ports:
        for k in groupes_publics[abs(p)]:
            interfaces[k].append(p)
    blocs = []
    for k, domaine in enumerate(domaines):
        commun = gardes[k]
        garde = next((p for p in interfaces[k] if commun and abs(p) in commun), None)
        blocs.append(Bloc(tuple(lignes[k]), tuple(interfaces[k]),
                          tuple(v for v in domaine if v in exterieurs),
                          frozenset(v for v in domaine if v not in exterieurs),
                          garde, commun is None or garde is not None))
    return Decoupage(brutes, frozenset(ancres), tuple(blocs), tuple(ports))


def conditionner(clauses, vrais):
    faux = {-l for l in vrais}
    return [tuple(l for l in c if l not in faux) for c in clauses if vrais.isdisjoint(c)]


def essentielles(formule, etats):
    """Une clause falsifiée après le changement d’un seul bit fournit un test 2-SAT."""
    utiles, appels = set(), 0
    for c in formule:
        for lit in c:
            v = abs(lit)
            if v not in etats or v in utiles:
                continue
            hypotheses = [lit] + [-l for l in c if l != lit]
            appels += 1
            if decider(formule, hypotheses, (1,) * len(hypotheses)).oui:
                utiles.add(v)
    return utiles, appels


@dataclass(frozen=True)
class Projection:
    etats_essentiels: frozenset[int]
    relation: tuple[tuple[int, ...], ...]
    tailles_tranches: tuple[int, ...]
    appels_influence: int
    paires_resolution: int


def projection(decoupage, numero):
    bloc = decoupage.blocs[numero]
    if not bloc.projectable:
        raise ValueError("Les ternaires du bloc ne possèdent pas de garde publique commune.")
    locales = tuple(c for i in bloc.indices if (c := simplifier_clause(decoupage.clauses[i])) is not None)
    gardes = (bloc.garde, -bloc.garde) if bloc.garde is not None else (None,)
    etats = set(bloc.etats)
    utiles, tranches = set(), []
    appels = paires = 0
    for garde in gardes:
        residu = conditionner(locales, {garde} if garde is not None else set())
        binaires = (clause_reduite(c) for c in residu)
        mesures = Mesures()
        f = projeter(conjonction(c for c in binaires if c is not None), bloc.interieurs, mesures)
        actifs, nb = essentielles(f, etats)
        utiles.update(actifs)
        tranches.append(f)
        appels += nb
        paires += mesures.paires
    # Une variable indépendante peut prendre la valeur faux dans chaque tranche.
    fixes = {-v for v in etats - utiles}
    clauses = []
    for garde, tranche in zip(gardes, tranches):
        prefixe = (-garde,) if garde is not None else ()
        clauses.extend(prefixe + c for c in conditionner(tranche, fixes))
    return Projection(frozenset(utiles), conjonction(clauses), tuple(map(len, tranches)), appels, paires)


def remplacer(decoupage, numero):
    bloc = decoupage.blocs[numero]
    resultat = projection(decoupage, numero)
    supprimees = set(bloc.indices)
    contexte = tuple(c for i, c in enumerate(decoupage.clauses) if i not in supprimees)
    return contexte + resultat.relation


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dimacs", type=Path)
    p.add_argument("--ports", type=int, nargs="*", required=True)
    args = p.parse_args()
    d = decouvrir(lire_dimacs(args.dimacs), args.ports)
    reponse = []
    for i, bloc in enumerate(d.blocs):
        item = dict(indices_base_un=[j+1 for j in bloc.indices], ports=bloc.ports,
                    etats_partages=bloc.etats, garde=bloc.garde, projectable=bloc.projectable)
        if bloc.projectable:
            r = projection(d, i)
            item.update(essentiels=sorted(r.etats_essentiels), relation=r.relation)
        reponse.append(item)
    print(json.dumps(dict(occurrences_xor=len(d.ancres), blocs=reponse), indent=2))


if __name__ == "__main__":
    main()
