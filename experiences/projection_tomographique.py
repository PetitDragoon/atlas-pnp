"""Projection existentielle d'un bloc de clauses DIMACS sur un bord donné."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from pathlib import Path


_SOURCE = (Path(__file__).resolve().parents[1]
           / "laboratoire/07_EXPERIMENTS/CYC-0004/obdd/campagne.py")
_SPEC = spec_from_file_location("obdd_cyc_0004", _SOURCE)
_obdd = module_from_spec(_SPEC)
_SPEC.loader.exec_module(_obdd)


def _combiner(operation, gauche, droite):
    """Réutiliser Apply. Si la profondeur épuise la pile Python, finir sur une pile explicite."""
    try:
        return operation.run(gauche, droite)
    except RecursionError:
        pass

    # Le cache hérité contient déjà les paires terminées lors du premier parcours.
    def paire(a, b):
        return (a, b) if a <= b else (b, a)

    initiale = paire(gauche, droite)
    pile = [(initiale, False)]
    cache = operation.memo
    manager = operation.manager
    while pile:
        cle, retour = pile.pop()
        if not retour:
            operation.calls += 1
        if cle in cache:
            continue
        a, b = cle
        if a == b:
            cache[cle] = a
        elif a == 0:
            cache[cle] = 0 if operation.op == "AND" else b
        elif a == 1:
            cache[cle] = b if operation.op == "AND" else 1
        else:
            va, la, ha = manager.nodes[a]
            vb, lb, hb = manager.nodes[b]
            niveau = min(va, vb)
            bas = paire(la if va == niveau else a, lb if vb == niveau else b)
            haut = paire(ha if va == niveau else a, hb if vb == niveau else b)
            if retour:
                cache[cle] = manager.mk(niveau, cache[bas], cache[haut])
            else:
                pile.extend(((cle, True), (haut, False), (bas, False)))
    return cache[initiale]


def _ordre_prive(clauses, prives):
    """Éliminer un sommet de degré privé minimal, en reliant ses voisins."""
    voisins = {v: set() for v in prives}
    for clause in clauses:
        locaux = {abs(lit) for lit in clause} & prives
        for a, b in combinations(locaux, 2):
            voisins[a].add(b)
            voisins[b].add(a)
    ordre = []
    while voisins:
        pivot = min(voisins, key=lambda v: (len(voisins[v]), v))
        reste = voisins.pop(pivot)
        for v in reste:
            voisins[v].remove(pivot)
            voisins[v].update(reste - {v})
        ordre.append(pivot)
    return ordre


def projeter_bloc(clauses, bord):
    """Renvoyer le ROBDD, sa racine projetée et les compteurs de compilation.

    Chaque nom de variable est un entier strictement positif. Le niveau du
    i-ème bit du bord trié est stats['prives'] + i, même si ce bit est libre.
    Une clause vide est fausse et une conjonction vide est vraie.
    """
    bord = sorted(set(bord))
    clauses = [frozenset(clause) for clause in clauses]
    if any(v <= 0 for v in bord) or any(0 in clause for clause in clauses):
        raise ValueError("Les noms de variables doivent être strictement positifs.")
    prives = {abs(lit) for clause in clauses for lit in clause} - set(bord)
    clauses = [c for c in clauses if all(-lit not in c for lit in c)]
    ordre = _ordre_prive(clauses, prives)
    niveaux = {v: i for i, v in enumerate(ordre + bord)}
    manager = _obdd.ROBDD(len(bord))
    manager.r = len(prives)
    conjonction = _obdd.Apply(manager, "AND")
    disjonction = _obdd.Apply(manager, "OR")
    # Le dernier seau reçoit les facteurs qui ne dépendent plus d'un privé.
    seaux = [[] for _ in range(len(ordre) + 1)]

    def ranger(racine):
        if racine == 1:
            return
        niveau = manager.nodes[racine][0] if racine > 1 else len(ordre)
        seaux[min(niveau, len(ordre))].append(racine)

    for clause in clauses:
        racine = 0
        for lit in sorted(clause, key=lambda x: niveaux[abs(x)], reverse=True):
            bas, haut = (racine, 1) if lit > 0 else (1, racine)
            racine = manager.mk(niveaux[abs(lit)], bas, haut)
        ranger(racine)

    for niveau, facteurs in enumerate(seaux):
        racine = 1
        for facteur in facteurs:
            racine = _combiner(conjonction, racine, facteur)
        if niveau < len(ordre):
            # Les autres seaux sont indépendants du privé de ce niveau.
            # Si le produit en dépend encore, ses enfants sont les cofacteurs.
            if racine > 1 and manager.nodes[racine][0] == niveau:
                _, bas, haut = manager.nodes[racine]
                racine = _combiner(disjonction, bas, haut)
            ranger(racine)

    return manager, racine, {
        "prives": len(ordre), "alloues": len(manager.unique),
        "accessibles": manager.reachable(racine), "appels_mk": manager.mk_calls,
        "AND": conjonction.counts(), "OR": disjonction.counts(),
    }
