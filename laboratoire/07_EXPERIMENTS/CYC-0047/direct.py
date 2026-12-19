"""Compiler les clauses brutes en comptant les arêtes utilisables par composante."""
from dataclasses import dataclass

from commun import HorsDomaine, noms_publics


@dataclass
class Incidences:
    voisins: list[list[int]]
    publics: list[list[int]]


def decouvrir(clauses, ports):
    noms = noms_publics(ports)
    voisins = [[] for _ in clauses]
    publics = [[] for _ in clauses]
    premiers = {}
    completes = set()
    for numero, clause in enumerate(clauses):
        for lit in clause:
            nom = abs(lit)
            if nom in noms:
                publics[numero].append(lit)
                continue
            if nom in completes:
                raise HorsDomaine("Un privé a plus de deux occurrences.")
            if nom not in premiers:
                premiers[nom] = (numero, lit)
                continue
            autre, premier = premiers.pop(nom)
            if premier != -lit or autre == numero:
                raise HorsDomaine("Un privé doit relier deux clauses sous signes opposés.")
            completes.add(nom)
            voisins[autre].append(numero)
            voisins[numero].append(autre)
    if premiers:
        raise HorsDomaine("Un privé n'a qu'une occurrence.")
    return Incidences(voisins, publics)


def compiler(graphe):
    """Une orientation peut couvrir toute composante cyclique ou tout arbre déjà ancré."""
    vus = set()
    relation = []
    for depart in range(len(graphe.voisins)):
        if depart in vus:
            continue
        pile = [depart]
        vus.add(depart)
        sommets = degres = 0
        bord = set()
        while pile:
            v = pile.pop()
            sommets += 1
            degres += len(graphe.voisins[v])
            bord.update(graphe.publics[v])
            for w in graphe.voisins[v]:
                if w not in vus:
                    vus.add(w)
                    pile.append(w)
        if degres // 2 < sommets and not any(-lit in bord for lit in bord):
            relation.append(frozenset(bord))
    return tuple(relation)
