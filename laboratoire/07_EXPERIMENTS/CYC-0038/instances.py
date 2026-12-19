"""Générateur et vérité d’évaluation. Le localiseur n’importe pas ce module."""
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0036"))
from mesures import instance
from cycle_xor import dimacs, presenter


def variante(n, k, cas):
    brutes, ports = instance(n, k)
    brutes = list(brutes)
    h = set(range(2*n + 1, 2*n + 2*k + 1))
    debut = max(h) + 1
    y, a = n + 1, 2*n + 1
    indices = list(range(4*n, len(brutes)))
    attendus = [(h, indices)]

    def egalite(u, v):
        brutes.extend(((-u, v), (u, -v)))

    if cas in ("etat", "recablage"):
        egalite(y, debut)
        if cas == "recablage":
            brutes[0] = tuple((debut if lit > 0 else -debut) if abs(lit) == y else lit
                              for lit in brutes[0])
    elif cas == "port_attache":
        egalite(ports[1], debut)
    elif cas == "port_exterieur":
        egalite(ports[-1], debut)
    elif cas == "contexte_croissant":
        egalite(y, debut)
        for i in range(k):
            u, v = debut + i, debut + i + 1
            brutes.extend(((-u, v), (v, -ports[i % n])))
    elif cas == "contexte_insatisfaisable":
        u, v = debut, debut + 1
        brutes.extend(((u, v), (-u, v), (u, -v), (-u, -v)))
    elif cas == "public":
        brutes.append((ports[1], ports[2]))
    elif cas == "jumeau":
        copie = {v: debut + j for j, v in enumerate(sorted(h))}
        depart = len(brutes)
        for i in indices:
            brutes.append(tuple((1 if lit > 0 else -1) * copie.get(abs(lit), abs(lit))
                                for lit in brutes[i]))
        attendus.append((set(copie.values()), list(range(depart, len(brutes)))))
    elif cas == "pont":
        egalite(y, a)
        attendus = []
    elif cas == "maillon_retire":
        i = brutes.index((ports[0], -a, a+2))
        brutes.pop(i)
        attendus = [(h, list(range(4*n, len(brutes))))]
    elif cas != "base":
        raise ValueError(cas)
    return tuple(brutes), ports, attendus
