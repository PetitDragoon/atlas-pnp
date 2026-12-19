"""Ordre d'élimination de largeur ≤ 5(k+1)−1 si la treewidth vaut au plus k."""

from collections import deque
from collections.abc import Hashable, Iterable, Mapping
from itertools import combinations
from typing import TypeVar

Sommet = TypeVar("Sommet", bound=Hashable)


def _coeur_non_vide(voisins, k):
    """Un sous-graphe de degré minimum > k certifie une treewidth > k."""
    degres = [len(adj) for adj in voisins]
    file = deque(v for v, degre in enumerate(degres) if degre <= k)
    retires = 0
    while file:
        v = file.popleft()
        retires += 1
        for u in voisins[v]:
            degres[u] -= 1
            if degres[u] == k:
                file.append(u)
    return retires < len(voisins)


def _coupe_par_couches(voisins, domaine, marques, budget):
    """Essaie d'abord une couche de parcours en largeur dans le graphe induit."""
    limite = 2 * len(marques) // 3
    a_visiter = domaine.copy()
    avant = 0
    while a_visiter:
        depart = min(a_visiter)
        a_visiter.remove(depart)
        couche = {depart}
        while couche:
            poids = len(couche & marques)
            apres = len(marques) - avant - poids
            if len(couche) <= budget and avant <= limite and apres <= limite:
                return couche
            avant += poids
            if avant > limite:
                return None
            suivante = set()
            for v in couche:
                for u in voisins[v]:
                    if u in a_visiter:
                        a_visiter.remove(u)
                        suivante.add(u)
            couche = suivante
    return None


def _coupe_entre(voisins, domaine, gauche, droite, budget):
    """Coupe minimale de sommets, avec terminaux protégés et arrêt à budget+1."""
    # Pour v, 2v est l'entrée et 2v+1 la sortie. Les deux derniers indices
    # sont les terminaux globaux. Les flots sont entiers.
    source = 2 * len(voisins)
    puits = source + 1
    residuel = [{} for _ in range(puits + 1)]
    infini = budget + 1

    def arc(u, v, capacite):
        residuel[u][v] = capacite
        residuel[v][u] = 0

    proteges = gauche | droite
    for v in sorted(domaine):
        arc(2 * v, 2 * v + 1, infini if v in proteges else 1)
        for u in voisins[v]:
            if u in domaine:
                arc(2 * v + 1, 2 * u, infini)
    for v in sorted(gauche):
        arc(source, 2 * v, infini)
    for v in sorted(droite):
        arc(2 * v + 1, puits, infini)

    flot = 0
    while flot <= budget:
        parent = {source: source}
        file = deque([source])
        while file and puits not in parent:
            u = file.popleft()
            for v, capacite in residuel[u].items():
                if capacite and v not in parent:
                    parent[v] = u
                    file.append(v)
        if puits not in parent:
            return {
                v for v in domaine if 2 * v in parent and 2 * v + 1 not in parent
            }
        v = puits
        ajout = infini - flot
        while v != source:
            u = parent[v]
            ajout = min(ajout, residuel[u][v])
            v = u
        v = puits
        while v != source:
            u = parent[v]
            residuel[u][v] -= ajout
            residuel[v][u] += ajout
            v = u
        flot += ajout
    return None


def _separateur(voisins, domaine, marques, s):
    rapide = _coupe_par_couches(voisins, domaine, marques, s)
    if rapide is not None:
        return rapide
    limite = 2 * len(marques) // 3
    for taille in range(s + 1):
        for choix in combinations(sorted(marques), taille):
            retires = set(choix)
            autres = sorted(marques - retires)
            premier, *suite = autres
            # Le premier sommet fixe l'orientation gauche/droite.
            for poids in range(len(autres) - limite, limite + 1):
                for groupe in combinations(suite, poids - 1):
                    gauche = {premier, *groupe}
                    droite = marques - retires - gauche
                    if any(u in droite for v in gauche for u in voisins[v]):
                        continue
                    coupe = _coupe_entre(
                        voisins, domaine - retires, gauche, droite, s - taille
                    )
                    if coupe is not None:
                        return retires | coupe
    return None


def _enfants(voisins, domaine, sac):
    """Chaque composante hors du sac revient avec ses seuls voisins dans le sac."""
    restants = domaine - sac
    while restants:
        depart = min(restants)
        restants.remove(depart)
        composante = {depart}
        bord = set()
        pile = [depart]
        while pile:
            for u in voisins[pile.pop()]:
                if u in sac:
                    bord.add(u)
                elif u in restants:
                    restants.remove(u)
                    composante.add(u)
                    pile.append(u)
        yield composante | bord, bord


def ordre_secours(
    graphe: Mapping[Sommet, Iterable[Sommet]], k: int
) -> list[Sommet] | None:
    """Renvoie un ordre de largeur ≤ 5(k+1)−1, ou None (impliquant tw > k).

    Le graphe simple, symétrique, contient une clé par sommet, isolés inclus.
    Les choix utilisent le rang des clés dans l'ordre d'itération du dictionnaire.
    """
    if not isinstance(k, int) or k < 0:
        raise ValueError("Le paramètre k doit être un entier positif ou nul.")
    noms = list(graphe)
    rang = {v: i for i, v in enumerate(noms)}
    try:
        adj = [{rang[u] for u in graphe[v]} for v in noms]
    except KeyError as exc:
        raise ValueError("Une extrémité manque dans les clés du graphe.") from exc
    for v, voisins in enumerate(adj):
        if v in voisins or any(v not in adj[u] for u in voisins):
            raise ValueError("Le graphe doit être simple, sans boucle et symétrique.")
    s = k + 1
    quota = 4 * s
    if len(noms) <= quota:
        return noms
    voisins = [sorted(a) for a in adj]
    if _coeur_non_vide(voisins, k):
        return None
    pile = [(set(range(len(noms))), set())]
    preordre = []
    while pile:
        domaine, bord = pile.pop()
        if len(domaine) <= quota:
            sac = domaine
        else:
            marques = bord.union(sorted(domaine - bord)[:quota - len(bord)])
            coupe = _separateur(voisins, domaine, marques, s)
            if coupe is None:
                return None
            sac = marques | coupe
            pile.extend(_enfants(voisins, domaine, sac))
        preordre.extend(sorted(sac - bord))
    return [noms[v] for v in reversed(preordre)]
