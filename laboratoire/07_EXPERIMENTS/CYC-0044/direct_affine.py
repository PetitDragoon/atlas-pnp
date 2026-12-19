"""Compiler les quartets du DIMACS directement, avant toute recherche des interfaces."""
from assemblage import Equation, Interfaces, compiler
from partage import lire_dimacs, reperer_quartets


def preparer_brut(fichier, ports):
    publics = {abs(p) for p in ports}
    if len(publics) != len(ports) or 0 in publics:
        raise ValueError("Les littéraux publics doivent désigner des noms distincts.")
    clauses = tuple(lire_dimacs(fichier))
    ancres = reperer_quartets(clauses, publics)
    transitions = {}
    residu = []
    for i, clause in enumerate(clauses):
        if i not in ancres:
            residu.append(clause)
            continue
        noms = tuple(sorted(map(abs, clause)))
        if noms not in transitions:
            etats = tuple(v for v in noms if v not in publics)
            port, = (v for v in noms if v in publics)
            decalage = 1 ^ (sum(l < 0 for l in clause) % 2)
            transitions[noms] = Equation(etats, (port,), decalage)
    return compiler(Interfaces(tuple(ports), tuple(residu), tuple(transitions.values()), 0, 0))
