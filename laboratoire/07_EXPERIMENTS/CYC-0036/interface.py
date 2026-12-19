"""Localiser un bloc privé et projeter son support sous les deux réglages de sa garde."""
import argparse
from dataclasses import dataclass
from itertools import product
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0033"))
from comptage import certifier, lire_dimacs
from decision import decider


def noms_binaires(clauses):
    return {abs(lit) for c in clauses if len(c) == 2 for lit in c}


def reference_binaire(clauses):
    """Le certificat historique reçoit les occurrences inchangées. Aucun port en entrée."""
    return certifier(clauses, noms_binaires(clauses))


@dataclass(frozen=True)
class Bloc:
    prives: frozenset
    ports: tuple
    indices: tuple
    clauses: tuple
    contexte: tuple


def localiser(clauses, ports):
    publics = set(map(abs, ports))
    if len(publics) != len(ports) or 0 in publics:
        raise ValueError("Le bord doit contenir des noms distincts et non nuls.")
    prives = noms_binaires(clauses) - publics
    attaches, indices, bloc, contexte = set(), [], [], []
    for i, c in enumerate(clauses, 1):
        noms = set(map(abs, c))
        if noms.isdisjoint(prives):
            contexte.append(c)
        else:
            if noms - prives - publics:
                raise ValueError("Une occurrence toucherait un privé extérieur au domaine proposé.")
            attaches.update(noms & publics)
            indices.append(i)
            bloc.append(c)
    interface = tuple(p for p in ports if abs(p) in attaches)
    if len(interface) != 3:
        raise ValueError("La comparaison à huit réglages exige trois ports incidents.")
    return Bloc(frozenset(prives), interface, tuple(indices), tuple(bloc), tuple(contexte))


MOTS = tuple(product((0, 1), repeat=3))


def huit_reglages(bloc):
    support = set()
    visites = lectures = 0
    for mot in MOTS:
        resultat = decider(bloc.clauses, bloc.ports, mot)
        visites += resultat.visites_aller + resultat.visites_retour
        lectures += resultat.occurrences_lues
        if resultat.oui:
            support.add(mot)
    return support, dict(resolutions=8, occurrences_lues=lectures, visites_dfs=visites)


def classes_de_tranche(clauses, garde_vraie):
    """Dans un graphe d'implications équilibré chaque arête impose une équivalence."""
    adj, bilan = {}, {}
    implications = 0
    for c in clauses:
        if garde_vraie in c:
            continue
        reste = tuple(l for l in c if l != -garde_vraie)
        if len(reste) != 2:
            raise ValueError("La tranche sort de la famille des binaires équilibrées.")
        a, b = reste
        for u, v in ((-a, b), (-b, a)):
            implications += 1
            adj.setdefault(u, []).append(v)
            adj.setdefault(v, []).append(u)
            bilan[u] = bilan.get(u, 0) + 1
            bilan[v] = bilan.get(v, 0) - 1
    if any(bilan.values()):
        raise ValueError("Le graphe de tranche ne satisfait pas le critère d'équilibre.")
    composante = {}
    visites = 0
    for depart in adj:
        if depart in composante:
            continue
        composante[depart] = depart
        pile = [depart]
        while pile:
            sommet = pile.pop()
            for voisin in adj[sommet]:
                visites += 1
                if voisin not in composante:
                    composante[voisin] = depart
                    pile.append(voisin)
    incompatible = any(composante[l] == composante[-l] for l in composante)
    return composante, incompatible, implications, visites


def tomographier(bloc):
    ternaires = [c for c in bloc.clauses if len(c) == 3]
    possibles = set(map(abs, bloc.ports))
    for c in ternaires:
        possibles.intersection_update(map(abs, c))
    if not ternaires or len(possibles) != 1:
        raise ValueError("Une seule garde publique commune aux ternaires est requise.")
    indice = next(i for i, p in enumerate(bloc.ports) if abs(p) in possibles)
    support = set()
    arcs = visites = 0
    for bit in (0, 1):
        garde = bloc.ports[indice] if bit else -bloc.ports[indice]
        classes, incompatible, nb_arcs, nb_visites = classes_de_tranche(bloc.clauses, garde)
        arcs += nb_arcs
        visites += nb_visites
        if incompatible:
            continue
        for mot in MOTS:
            if mot[indice] != bit:
                continue
            lits = [p if b else -p for i, (p, b) in enumerate(zip(bloc.ports, mot)) if i != indice]
            vrais = {classes.get(l, l) for l in lits}
            faux = {classes.get(-l, -l) for l in lits}
            if vrais.isdisjoint(faux):
                support.add(mot)
    return support, dict(tranches=2, garde=bloc.ports[indice],
                         occurrences_tranches=2 * len(bloc.clauses), implications=arcs,
                         visites_dfs=visites)


def compiler(bloc, support):
    influents = []
    for i, p in enumerate(bloc.ports):
        if any(m[:i]+(1-m[i],)+m[i+1:] not in support for m in support):
            influents.append(p)
    interdites = tuple(tuple(-p if b else p for p, b in zip(bloc.ports, m))
                       for m in MOTS if m not in support)
    return tuple(influents), interdites


def preparer(fichier, ports, voie, *, jalon=None):
    clauses = tuple(lire_dimacs(fichier))
    if jalon is not None:
        jalon("lecture")
    if voie == "directe":
        return clauses, {}
    bloc = localiser(clauses, ports)
    if jalon is not None:
        jalon("localisation")
    if voie == "huit":
        support, compteurs = huit_reglages(bloc)
    elif voie == "tomographie":
        support, compteurs = tomographier(bloc)
    else:
        raise ValueError("Voie inconnue.")
    if jalon is not None:
        jalon("projection")
    influents, relation = compiler(bloc, support)
    residu = bloc.contexte + relation
    diagnostic = dict(
        occurrences_entree=len(clauses), prives=len(bloc.prives), interface=bloc.ports,
        indices=bloc.indices, influents=influents, support=sorted(support), relation=relation,
        projection=compteurs)
    if jalon is not None:
        jalon("compilation")
    return residu, diagnostic


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dimacs", type=Path)
    p.add_argument("--ports", type=int, nargs="+")
    p.add_argument("--voie", choices=("binaire","huit","tomographie","directe"), default="tomographie")
    p.add_argument("--mot")
    args = p.parse_args()
    if args.voie == "binaire":
        cert = reference_binaire(tuple(lire_dimacs(args.dimacs)))
        resultat = None if cert is None else dict(domaine=cert.domaine, vrais=cert.vrais, indices=cert.indices)
    else:
        if not args.ports:
            p.error("Cette voie demande les ports publics dans l'ordre des bits.")
        formule, resultat = preparer(args.dimacs, args.ports, args.voie)
        if args.mot is not None:
            resultat["oui"] = decider(formule, args.ports, tuple(map(int, args.mot))).oui
    print(json.dumps(resultat, indent=2))
