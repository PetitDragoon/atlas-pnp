"""Projeter aussi le côté XOR de la coupure, par sommes de parités sur les segments."""
import argparse
from collections import defaultdict
from dataclasses import asdict, dataclass
import json
from pathlib import Path

from partage import decouvrir, lire_dimacs


@dataclass(frozen=True)
class Coeur:
    indices: tuple[int, ...]
    forme: str
    etats: tuple[int, ...]
    essentiels: tuple[int, ...]
    equations: tuple[tuple[tuple[int, ...], int], ...]


def projeter_coeurs(decoupage):
    publics = set(map(abs, decoupage.publics))
    hors = set()
    indices = defaultdict(list)
    graphe = defaultdict(list)
    for i, c in enumerate(decoupage.clauses):
        if i not in decoupage.ancres:
            hors.update(map(abs, c))
            continue
        p, = (abs(l) for l in c if abs(l) in publics)
        a, b = sorted(abs(l) for l in c if abs(l) not in publics)
        cle = (p, a, b)
        if cle not in indices:
            # Les quatre motifs interdits ont la parité opposée à celle de la transition.
            parite = 1 ^ (sum(l < 0 for l in c) % 2)
            graphe[a].append((b, p, parite))
            graphe[b].append((a, p, parite))
        indices[cle].append(i)

    vus, resultats = set(), []
    for origine in graphe:
        if origine in vus:
            continue
        domaine, aretes = [], set()
        pile = [origine]
        vus.add(origine)
        while pile:
            a = pile.pop()
            domaine.append(a)
            for b, p, _ in graphe[a]:
                aretes.add((p, min(a, b), max(a, b)))
                if b not in vus:
                    vus.add(b)
                    pile.append(b)
        lignes = tuple(i for cle in aretes for i in indices[cle])
        partages = tuple(v for v in domaine if v in hors)
        marques = set(partages)
        bouts = [v for v in domaine if len(graphe[v]) == 1]
        cycle = not bouts
        simple = all(len(graphe[v]) <= 2 for v in domaine) and (
            len(bouts) == 2 or (cycle and len(domaine) >= 3))
        if not simple or len({p for p, _, _ in aretes}) != len(aretes):
            resultats.append(Coeur(lignes, "hors promesse", partages, (), ()))
            continue

        depart = (partages[0] if partages else origine) if cycle else bouts[0]
        dernier = depart if depart in marques else None
        courant, precedent = depart, None
        segment, constante, equations = [], 0, []
        for _ in range(len(aretes)):
            suivant, port, bit = next(e for e in graphe[courant] if e[1] != precedent)
            segment.append(port)
            constante ^= bit
            precedent, courant = port, suivant
            if courant in marques or (cycle and courant == depart):
                if dernier is not None or cycle:
                    bornes = () if dernier is None or dernier == courant else (dernier, courant)
                    equations.append(((*bornes, *segment), constante))
                dernier, segment, constante = courant, [], 0
        utiles = partages if len(partages) >= 2 else ()
        resultats.append(Coeur(lignes, "cycle" if cycle else "chemin",
                               partages, utiles, tuple(equations)))
    return tuple(resultats)


def accepte(coeur, valeurs):
    """Valeurs indexées par noms physiques positifs, une équation représente XOR(noms)=bit."""
    if coeur.forme == "hors promesse":
        raise ValueError("Cette composante n’est pas un chemin ou cycle simple à ports distincts.")
    return all(sum(valeurs[v] for v in noms) % 2 == bit for noms, bit in coeur.equations)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dimacs", type=Path)
    p.add_argument("--ports", type=int, nargs="*", required=True)
    args = p.parse_args()
    d = decouvrir(lire_dimacs(args.dimacs), args.ports)
    lignes = []
    for c in projeter_coeurs(d):
        ligne = asdict(c)
        ligne["indices_base_un"] = sorted(i+1 for i in ligne.pop("indices"))
        lignes.append(ligne)
    print(json.dumps(lignes, indent=2))
