"""Autarcies privées sur une 3-CNF explicite, au bord brut fixé (CYC-0019)."""

from collections import defaultdict
from dataclasses import dataclass
from itertools import combinations, product


Clause = tuple[int, ...]
Formule = tuple[Clause, ...]


@dataclass(frozen=True)
class Certificat:
    domaine: tuple[int, ...]
    vrais: tuple[int, ...]
    clauses: Formule
    methode: str


def normaliser_formule(clauses) -> Formule:
    """Retirer les tautologies et les doublons, sans absorber les clauses par ⊥."""
    resultat = set()
    for clause in clauses:
        lits = set(clause)
        if 0 in lits:
            raise ValueError("Le littéral 0 est réservé au séparateur DIMACS.")
        if any(-lit in lits for lit in lits):
            continue
        if len(lits) > 3:
            raise ValueError("Une clause normalisée dépasse la largeur trois.")
        resultat.add(tuple(sorted(lits)))
    return tuple(sorted(resultat))


def _incidences(formule, bord):
    incidences = defaultdict(set)
    for clause in formule:
        for lit in clause:
            if abs(lit) not in bord:
                incidences[abs(lit)].add(clause)
    return incidences


def _temoin_valide(touchees, domaine, vrais):
    vrais = set(vrais)
    lits_vrais = {nom if nom in vrais else -nom for nom in domaine}
    return all(any(lit in lits_vrais for lit in clause) for clause in touchees)


def _petits(incidences):
    noms = sorted(incidences)
    for taille in (1, 2):
        for domaine in combinations(noms, taille):
            touchees = set.union(*(incidences[nom] for nom in domaine))
            for valeurs in product((False, True), repeat=taille):
                vrais = tuple(nom for nom, bit in zip(domaine, valeurs) if bit)
                if _temoin_valide(touchees, domaine, vrais):
                    yield Certificat(domaine, vrais, tuple(sorted(touchees)), "petit")
                    break


def _composantes(formule, prives):
    tiers = defaultdict(set)
    for clause in formule:
        if len(clause) == 3:
            for i, lit in enumerate(clause):
                paire = clause[:i] + clause[i + 1:]
                if all(abs(v) in prives for v in paire):
                    tiers[paire].add(abs(lit))
    voisins = defaultdict(set)
    for (a, b), noms in tiers.items():
        if len(noms) >= 2:
            x, y = abs(a), abs(b)
            voisins[x].add(y)
            voisins[y].add(x)
    vus = set()
    for depart in sorted(voisins):
        if depart in vus:
            continue
        composante = {depart}
        pile = [depart]
        while pile:
            suivants = voisins[pile.pop()] - composante
            composante.update(suivants)
            pile.extend(suivants)
        vus.update(composante)
        yield tuple(sorted(composante))


def _deux_sat(domaine, contraintes):
    """Kosaraju itératif sur les implications des clauses unitaires ou binaires."""
    graphe = {lit: [] for nom in domaine for lit in (nom, -nom)}
    inverse = {lit: [] for lit in graphe}
    for clause in contraintes:
        a, b = clause[0], clause[-1]
        for source, cible in ((-a, b), (-b, a)):
            graphe[source].append(cible)
            inverse[cible].append(source)

    ordre, vus = [], set()
    for depart in graphe:
        if depart in vus:
            continue
        vus.add(depart)
        pile = [(depart, iter(graphe[depart]))]
        while pile:
            sommet, voisins = pile[-1]
            suivant = next(voisins, None)
            if suivant is None:
                ordre.append(sommet)
                pile.pop()
            elif suivant not in vus:
                vus.add(suivant)
                pile.append((suivant, iter(graphe[suivant])))

    rang = {}
    for indice, depart in enumerate(reversed(ordre)):
        if depart in rang:
            continue
        rang[depart] = indice
        pile = [depart]
        while pile:
            for suivant in inverse[pile.pop()]:
                if suivant not in rang:
                    rang[suivant] = indice
                    pile.append(suivant)
    if any(rang[nom] == rang[-nom] for nom in domaine):
        return None
    return tuple(nom for nom in domaine if rang[nom] > rang[-nom])


def _tester_composante(domaine, incidences):
    noms = set(domaine)
    touchees = tuple(sorted(set.union(*(incidences[nom] for nom in domaine))))
    contraintes = [tuple(lit for lit in c if abs(lit) in noms) for c in touchees]
    if any(len(c) > 2 for c in contraintes):
        return None
    vrais = _deux_sat(domaine, contraintes)
    if vrais is None:
        return None
    if not _temoin_valide(touchees, domaine, vrais):
        raise AssertionError("Le témoin 2-SAT ne couvre pas toutes les clauses touchées.")
    return Certificat(domaine, vrais, touchees, "composante")


def verifier_domaine(clauses, domaine) -> Certificat | None:
    """Tester un domaine privé fourni, actif et non vide, par projection 2-SAT.

    L'appelant garantit la disjonction avec son bord. Renvoie None si un nom
    est inactif, une projection dépasse deux littéraux, ou le test échoue.
    """
    incidences = _incidences(normaliser_formule(clauses), set())
    domaine = tuple(sorted(set(domaine)))
    if not domaine or any(nom not in incidences for nom in domaine):
        return None
    return _tester_composante(domaine, incidences)


def _priorite(cert):
    return -len(cert.clauses), cert.domaine


def reduire(clauses, bord, *, elargi=True) -> tuple[Formule, tuple[Certificat, ...]]:
    """Supprimer les autarcies certifiées successives sans modifier le bord."""
    formule = normaliser_formule(clauses)
    bord = set(bord)
    certificats = []
    while True:
        incidences = _incidences(formule, bord)
        cert = min(_petits(incidences), key=_priorite, default=None)
        if cert is None and elargi:
            essais = (_tester_composante(d, incidences)
                      for d in _composantes(formule, incidences))
            cert = min((c for c in essais if c is not None), key=_priorite, default=None)
        if cert is None:
            return formule, tuple(certificats)
        certificats.append(cert)
        retirees = set(cert.clauses)
        formule = tuple(clause for clause in formule if clause not in retirees)
