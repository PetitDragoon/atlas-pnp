"""Projeter des liaisons binaires sur leurs lampes extérieures, pour chaque mot des ports."""

from itertools import product


def liaisons_signees(clauses, liaisons):
    """Restituer les deux littéraux de chaque liaison, côté intérieur en premier."""
    resultat = []
    for indice, interieur, exterieur in liaisons:
        a, b = clauses[indice]
        if abs(a) == exterieur:
            a, b = b, a
        if (abs(a), abs(b)) != (interieur, exterieur) or interieur == exterieur:
            raise ValueError("Les extrémités annoncées ne correspondent pas à la clause.")
        resultat.append((a, b))
    return resultat


def resumer_liaisons(ports, bord, support, liaisons):
    """Pour chaque mot des ports, renvoyer un OU de conjonctions de littéraux extérieurs.

    Le support donne les valeurs conjointes possibles sur le bord (ports et prises).
    Aucun terme signifie faux. Un terme vide signifie vrai pour tout réglage extérieur.
    """
    position = {nom: i for i, nom in enumerate(bord)}
    positions_ports = tuple(position[p] for p in ports)
    conditions = [(position[abs(t)], int(t > 0), z) for t, z in liaisons]
    termes = {p: set() for p in product((0, 1), repeat=len(ports))}

    for mot in support:
        p = tuple(mot[i] for i in positions_ports)
        # Un littéral intérieur faux force l'autre littéral de cette clause.
        imposes = frozenset(z for i, valeur, z in conditions if mot[i] != valeur)
        if not any(-z in imposes for z in imposes):
            termes[p].add(imposes)

    resultat = {}
    for p, possibilites in termes.items():
        # Dans un OU, une conjonction incluse dans une autre suffit à couvrir les deux.
        minimaux = []
        for terme in sorted(possibilites, key=len):
            if not any(autre <= terme for autre in minimaux):
                minimaux.append(terme)
        resultat[p] = tuple(sorted(tuple(sorted(terme)) for terme in minimaux))
    return resultat
