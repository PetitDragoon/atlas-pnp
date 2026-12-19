"""Décider la 2-CNF obtenue sous le mot du bord et compter les arcs effectivement visités."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Decision:
    oui: bool
    vrais_prives: tuple[int, ...]
    occurrences_lues: int
    clauses_residuelles: int
    sommets: int
    arcs_construits: int
    visites_aller: int
    visites_retour: int


def decider(clauses, ports, mot) -> Decision:
    if len(ports) != len(mot) or len({abs(p) for p in ports}) != len(ports) or 0 in ports:
        raise ValueError("Le mot doit donner une valeur à chaque port distinct.")
    if any(bit not in (0, 1) for bit in mot):
        raise ValueError("Un mot utilise les bits 0 et 1.")
    vrais = {p if b else -p for p, b in zip(ports, mot)}
    faux = {-lit for lit in vrais}
    graphe, inverse = {}, {}
    lues = courtes = arcs = 0
    for clause in clauses:
        lues += 1
        if not vrais.isdisjoint(clause):
            continue
        reste = tuple(lit for lit in clause if lit not in faux)
        courtes += 1
        if not reste:
            return Decision(False, (), lues, courtes, len(graphe), arcs, 0, 0)
        if len(reste) > 2:
            raise ValueError("Le mot fourni ne ramène pas ce fichier à une 2-CNF.")
        a, b = reste[0], reste[-1]
        for v in (a, -a, b, -b):
            if v not in graphe:
                graphe[v], inverse[v] = [], []
        for origine, cible in ((-a, b), (-b, a)):
            graphe[origine].append(cible)
            inverse[cible].append(origine)
            arcs += 1

    # Kosaraju itératif comme dans CYC-0019. Les compteurs sont placés à la lecture des voisins.
    vus, ordre = set(), []
    aller = 0
    for debut in graphe:
        if debut in vus:
            continue
        vus.add(debut)
        pile = [(debut, iter(graphe[debut]))]
        while pile:
            z, voisins = pile[-1]
            suivant = next(voisins, None)
            if suivant is None:
                ordre.append(z)
                pile.pop()
            else:
                aller += 1
                if suivant not in vus:
                    vus.add(suivant)
                    pile.append((suivant, iter(graphe[suivant])))

    comp = {}
    retour = 0
    for numero, debut in enumerate(reversed(ordre)):
        if debut in comp:
            continue
        comp[debut] = numero
        pile_sommets = [debut]
        while pile_sommets:
            z = pile_sommets.pop()
            for suivant in inverse[z]:
                retour += 1
                if suivant not in comp:
                    comp[suivant] = numero
                    pile_sommets.append(suivant)
    noms = [v for v in graphe if v > 0]
    oui = all(comp[v] != comp[-v] for v in noms)
    modele = tuple(v for v in noms if comp[v] > comp[-v]) if oui else ()
    return Decision(oui, modele, lues, courtes, len(graphe), arcs, aller, retour)
