"""Retrouver une parité gardée, intacte ou privée d'un seul mot du bord."""

from time import perf_counter

from projection_tomographique import projeter_bloc


def marges(manager, racine, debut, largeur):
    """Cardinal du support et, pour chaque bit, nombre de 1 moins nombre de 0."""
    fin = debut + largeur
    niveaux = {0: fin, 1: fin}
    pile = [racine]
    while pile:
        noeud = pile.pop()
        if noeud not in niveaux:
            niveau, bas, haut = manager.nodes[noeud]
            niveaux[noeud] = niveau
            pile.extend((bas, haut))

    # Dans le ROBDD les enfants ont été créés avant leurs parents.
    ordre = sorted(n for n in niveaux if n > 1)
    suffixes = {0: 0, 1: 1}

    def completions(enfant, apres):
        return suffixes[enfant] << (niveaux[enfant] - apres)

    for noeud in ordre:
        niveau, bas, haut = manager.nodes[noeud]
        suffixes[noeud] = completions(bas, niveau + 1) + completions(haut, niveau + 1)

    prefixes = {racine: 1 << (niveaux[racine] - debut)}
    ecarts = [0] * largeur
    for noeud in reversed(ordre):
        niveau, bas, haut = manager.nodes[noeud]
        poids = prefixes[noeud]
        ecarts[niveau - debut] += poids * (
            completions(haut, niveau + 1) - completions(bas, niveau + 1)
        )
        # Un niveau sauté représente les deux valeurs, à marges égales.
        for enfant in (bas, haut):
            if enfant > 1:
                prefixes[enfant] = prefixes.get(enfant, 0) + (
                    poids << (niveaux[enfant] - niveau - 1)
                )
    return completions(racine, debut), ecarts


def modeles(manager, debut, largeur, garde, active):
    """Deux racines pour la même garde, avec parité exigée paire puis impaire."""
    pair, impair = 1, 0
    for niveau in reversed(range(debut, debut + largeur)):
        if niveau == garde:
            if active == 0:
                pair, impair = manager.mk(niveau, pair, 1), manager.mk(niveau, impair, 1)
            else:
                pair, impair = manager.mk(niveau, 1, pair), manager.mk(niveau, 1, impair)
        else:
            pair, impair = manager.mk(niveau, pair, impair), manager.mk(niveau, impair, pair)
    return pair, impair


def branches(manager, noeud, niveau):
    if noeud > 1 and manager.nodes[noeud][0] == niveau:
        return manager.nodes[noeud][1:]
    return noeud, noeud


def absence_unique(manager, observe, attendu, debut, largeur):
    """Trouver un désaccord puis vérifier symboliquement que le corriger suffit."""
    racine_attendue = attendu
    chemin = []
    for niveau in range(debut, debut + largeur):
        obas, ohaut = branches(manager, observe, niveau)
        abas, ahaut = branches(manager, attendu, niveau)
        if obas != abas:
            chemin.append((niveau, 0, ohaut))
            observe, attendu = obas, abas
        else:
            chemin.append((niveau, 1, obas))
            observe, attendu = ohaut, ahaut
    if (observe, attendu) != (0, 1):
        return None
    corrige = 1
    for niveau, bit, autre in reversed(chemin):
        if bit == 0:
            corrige = manager.mk(niveau, corrige, autre)
        else:
            corrige = manager.mk(niveau, autre, corrige)
    if corrige == racine_attendue:
        return [bit for _, bit, _ in chemin]
    return None


def analyser(clauses, bord):
    """Comparer ∃privés.clauses à chaque parité gardée, à une suppression près.

    Le mot manquant et le vecteur des marges utilisent l'ordre fourni du bord.
    Les deux polarités de la garde et les deux phases de parité sont admissibles.
    """
    ordre_fourni = list(bord)
    noms = sorted(ordre_fourni)
    if len(noms) < 2 or len(set(noms)) != len(noms):
        raise ValueError("Le bord doit contenir au moins deux variables distinctes.")
    positions = {nom: i for i, nom in enumerate(noms)}
    permutation = [positions[nom] for nom in ordre_fourni]
    debut_projection = perf_counter()
    manager, racine, stats = projeter_bloc(clauses, noms)
    fin_projection = perf_counter()
    debut = stats["prives"]
    largeur = len(noms)
    compte, ecarts = marges(manager, racine, debut, largeur)
    desequilibre = 1 << (largeur - 2)
    deficit = 3 * desequilibre - compte
    candidats = []
    comparaisons = 0
    if deficit in (0, 1):
        for i, nom in enumerate(noms):
            for active, marge in ((0, desequilibre), (1, -desequilibre)):
                if abs(ecarts[i] - marge) != deficit:
                    continue
                for parite, modele in enumerate(modeles(manager, debut, largeur, debut + i, active)):
                    comparaisons += 1
                    manquant = None
                    if deficit == 0:
                        if racine != modele:
                            continue
                    else:
                        manquant = absence_unique(manager, racine, modele, debut, largeur)
                        if manquant is None:
                            continue
                        manquant = [manquant[j] for j in permutation]
                    candidats.append(dict(garde=nom, active=active, parite=parite, manquant=manquant))
    statut = "hors_modele"
    if len(candidats) > 1:
        statut = "ambigu"
    elif candidats:
        statut = "un_manquant" if deficit else "exact"
    marges_fournies = [ecarts[j] for j in permutation]
    stats.update(comparaisons=comparaisons, total_alloues=len(manager.nodes) - 2,
                 secondes_projection=fin_projection - debut_projection,
                 secondes_reconnaissance=perf_counter() - fin_projection)
    return dict(statut=statut, candidats=candidats, compte=compte, ordre_bord=ordre_fourni,
                marges=marges_fournies, stats=stats)
