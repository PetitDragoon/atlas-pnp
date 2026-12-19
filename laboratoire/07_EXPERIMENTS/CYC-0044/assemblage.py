"""Décider sur le fichier entier, sur ses interfaces Krom ou après élimination affine."""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0040"))
from affine40 import projeter_coeurs
from partage import decouvrir, lire_dimacs, projection, simplifier_clause
from decision import decider


class HorsPromesse(ValueError):
    """Une représentation demandée ne couvre pas toutes les occurrences."""


@dataclass(frozen=True)
class Equation:
    etats: tuple[int, ...]
    publics: tuple[int, ...]
    bit: int


@dataclass(frozen=True)
class Interfaces:
    ports: tuple[int, ...]
    clauses: tuple[tuple[int, ...], ...]
    equations: tuple[Equation, ...]
    coeurs: int
    blocs_residuels: int


def preparer_interfaces(clauses, ports):
    d = decouvrir(clauses, ports)
    publics = set(map(abs, d.publics))
    coeurs = projeter_coeurs(d)
    lignes = []
    for coeur in coeurs:
        if coeur.forme == "hors promesse":
            raise HorsPromesse("Une composante XOR sort de la famille des chemins et cycles reconnus.")
        for noms, bit in coeur.equations:
            lignes.append(Equation(tuple(v for v in noms if v not in publics),
                                   tuple(v for v in noms if v in publics), bit))
    contraintes = [c for c in d.clauses if all(abs(l) in publics for l in c)]
    for i, bloc in enumerate(d.blocs):
        if not bloc.projectable:
            raise HorsPromesse("Un bloc résiduel sort de la projection binaire ou à garde publique.")
        contraintes.extend(projection(d, i).relation)
    return Interfaces(d.publics, tuple(contraintes), tuple(lignes), len(coeurs), len(d.blocs))


def noms_vrais(ports, mot):
    if len(ports) != len(mot) or any(b not in (0, 1) for b in mot):
        raise ValueError("Un bit par littéral public est requis.")
    return {abs(l) for l, b in zip(ports, mot) if bool(b) == (l > 0)}


def parite(noms, vrais):
    return sum(v in vrais for v in noms) % 2


def decision_interfaces(plan, mot):
    vrais = noms_vrais(plan.ports, mot)
    contraintes = list(plan.clauses)
    for eq in plan.equations:
        bit = eq.bit ^ parite(eq.publics, vrais)
        if not eq.etats:
            if bit:
                return False
        elif len(eq.etats) == 1:
            v, = eq.etats
            contraintes.append((v if bit else -v,))
        else:
            a, b = eq.etats
            signe = -b if bit else b
            contraintes.extend(((-a, signe), (a, -signe)))
    return decider(contraintes, plan.ports, mot).oui


@dataclass(frozen=True)
class Compilation:
    ports: tuple[int, ...]
    publiques: tuple[tuple[int, ...], ...]
    tests: tuple[tuple[frozenset[int], int], ...]
    aretes: int
    circuits: int
    aretes_parcourues_aux_circuits: int


def compiler(plan):
    """Compiler les égalités et oppositions détectées ; un cycle fondamental par corde."""
    publics = set(map(abs, plan.ports))
    publiques, mixtes = [], set()
    for brute in plan.clauses:
        c = simplifier_clause(brute)
        if c is None:
            continue
        if all(abs(l) in publics for l in c):
            publiques.append(c)
        else:
            mixtes.add(tuple(sorted(c)))
    equations = list(plan.equations)
    while mixtes:
        c = mixtes.pop()
        if len(c) == 1:
            l, = c
            equations.append(Equation((abs(l),), (), int(l > 0)))
            continue
        opposee = tuple(sorted(-l for l in c))
        if len(c) != 2 or opposee not in mixtes:
            raise HorsPromesse("Une contrainte mixte ne forme pas une unité ou une paire affine.")
        mixtes.remove(opposee)
        noms = tuple(map(abs, c))
        equations.append(Equation(tuple(v for v in noms if v not in publics),
                                  tuple(v for v in noms if v in publics),
                                  1 ^ (sum(l < 0 for l in c) % 2)))

    graphe, aretes, tests = defaultdict(list), [], []
    for eq in equations:
        if not eq.etats:
            tests.append((frozenset(eq.publics), eq.bit))
            continue
        a = eq.etats[0]
        b = eq.etats[1] if len(eq.etats) == 2 else 0  # sommet de référence fixé à zéro
        numero = len(aretes)
        aretes.append((a, b, eq.publics, eq.bit))
        graphe[a].append((b, numero))
        graphe[b].append((a, numero))
    parents, profondeur, foret = {}, {}, set()
    for racine in graphe:
        if racine in parents:
            continue
        parents[racine] = (racine, None)
        profondeur[racine] = 0
        pile = [racine]
        while pile:
            u = pile.pop()
            for v, numero in graphe[u]:
                if v not in parents:
                    parents[v] = (u, numero)
                    profondeur[v] = profondeur[u] + 1
                    foret.add(numero)
                    pile.append(v)
    circuits = visites = 0
    for i, (u, v, etiquette, constante) in enumerate(aretes):
        if i in foret:
            continue
        circuits += 1
        visites += 1
        termes, bit = set(etiquette), constante
        while u != v:
            if profondeur[u] < profondeur[v]:
                u, v = v, u
            u, numero = parents[u]
            _, _, noms, decalage = aretes[numero]
            termes.symmetric_difference_update(noms)
            bit ^= decalage
            visites += 1
        if termes or bit:
            tests.append((frozenset(termes), bit))
    return Compilation(plan.ports, tuple(publiques), tuple(tests), len(aretes), circuits, visites)


def decision_compilee(plan, mot):
    vrais = noms_vrais(plan.ports, mot)
    return (all(any((abs(l) in vrais) == (l > 0) for l in c) for c in plan.publiques)
            and all(parite(noms, vrais) == bit for noms, bit in plan.tests))


VOIES = ("direct", "interfaces", "compile")


def preparer(fichier, ports, voie):
    clauses = tuple(lire_dimacs(fichier))
    if voie == "direct":
        return clauses
    interfaces = preparer_interfaces(clauses, ports)
    if voie == "interfaces":
        return interfaces
    if voie == "compile":
        return compiler(interfaces)
    raise ValueError("Voie inconnue.")


def repondre(plan, ports, mot, voie):
    if voie == "direct":
        return decider(plan, ports, mot).oui
    if voie == "interfaces":
        return decision_interfaces(plan, mot)
    if voie == "compile":
        return decision_compilee(plan, mot)
    raise ValueError("Voie inconnue.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dimacs", type=Path)
    p.add_argument("--ports", type=int, nargs="*", required=True)
    p.add_argument("--voie", choices=VOIES, required=True)
    p.add_argument("--mot", required=True)
    args = p.parse_args()
    try:
        plan = preparer(args.dimacs, args.ports, args.voie)
    except HorsPromesse as erreur:
        p.exit(2, f"Hors promesse. {erreur}\n")
    print("OUI" if repondre(plan, args.ports, tuple(map(int, args.mot)), args.voie) else "NON")
