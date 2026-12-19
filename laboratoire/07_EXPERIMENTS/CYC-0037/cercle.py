"""Compter des mots indexés sur le cercle 1..n et construire un modèle disjoint.

Les clauses sont données en littéraux DIMACS. Les trois compteurs rapides
peuvent s'abstenir. La décision par couplage couvre tous les supports disjoints.
"""

from collections import deque
from itertools import product

from emboites import compte_emboites


def normaliser(n, entree):
    if type(n) is not int or n < 5:
        raise ValueError("Le cercle doit avoir au moins cinq lampes.")
    clauses = []
    vus = set()
    disjoint = True
    for ligne in entree:
        c = tuple(ligne)
        if (len(c) != 3 or any(type(v) is not int or not 1 <= abs(v) <= n for v in c)
                or len({abs(v) for v in c}) != 3):
            raise ValueError("Une clause exige trois variables distinctes du cercle.")
        for v in c:
            if abs(v) in vus:
                disjoint = False
            vus.add(abs(v))
        clauses.append(c)
    return clauses, disjoint


def produit(a, b):
    """Produit dense de matrices quatre par quatre, entiers exacts."""
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)]
            for i in range(4)]


def reconnaitre_blocs(n, clauses):
    t = len(clauses)
    if n != 6 * t:
        return None
    for origine in range(6):
        groupes = [None] * t
        for c in clauses:
            positions = [((abs(v) - 1 - origine) % n, v > 0) for v in c]
            bloc = positions[0][0] // 6
            if groupes[bloc] is not None or any(p // 6 != bloc for p, _ in positions):
                break
            groupes[bloc] = tuple(sorted((p % 6, signe) for p, signe in positions))
        else:
            return origine, groupes
    return None


def matrice_bloc(motif):
    table = [[0] * 4 for _ in range(4)]
    for mot in product((0, 1), repeat=6):
        if not any(mot[p] == signe for p, signe in motif):
            continue
        for bord in range(4):
            chaine = (bord // 2, bord % 2) + mot
            if all(not chaine[i] == chaine[i+1] == chaine[i+2] for i in range(6)):
                table[bord][2 * mot[-2] + mot[-1]] += 1
    return table


def compte_blocs(n, clauses):
    gabarit = reconnaitre_blocs(n, clauses)
    if gabarit is None:
        return None, {}
    origine, groupes = gabarit
    cache = {motif: matrice_bloc(motif) for motif in set(groupes)}
    total = cache[groupes[0]]
    produits = 0
    if len(cache) == 1:
        base = total
        # Partant de M, lire les bits suivants de t de gauche à droite.
        for bit in bin(len(groupes))[3:]:
            total = produit(total, total)
            produits += 1
            if bit == "1":
                total = produit(total, base)
                produits += 1
    else:
        for motif in groupes[1:]:
            total = produit(total, cache[motif])
            produits += 1
    return sum(total[i][i] for i in range(4)), {
        "phase_lampes": origine, "etats_bord": 4, "matrices_locales": len(cache),
        "entrees_non_nulles_finales": sum(bool(x) for ligne in total for x in ligne),
        "mots_locaux_examines_par_matrice": 64, "produits_4x4": produits,
        "multiplications_scalaires_produits": 64 * produits,
        "bits_max_matrice_finale": max(x.bit_length() for ligne in total for x in ligne),
    }


def reconnaitre_bandes(n, clauses):
    t = len(clauses)
    if n != 6 * t:
        return None
    for origine in range(2):
        colonnes = [None] * t
        for c in clauses:
            positions = [((abs(v) - 1 - origine) % n, v > 0) for v in c]
            colonne = (positions[0][0] // 2) % t
            if colonnes[colonne] is not None:
                break
            motif = [None] * 3
            for position, signe in positions:
                paire, cote = divmod(position, 2)
                bande, indice = divmod(paire, t)
                if indice != colonne or motif[bande] is not None:
                    break
                motif[bande] = (cote, signe)
            else:
                colonnes[colonne] = tuple(motif)
                continue
            break
        else:
            return origine, colonnes
    return None


def paires_compatibles(u, v):
    a, b = divmod(u, 2)
    c, d = divmod(v, 2)
    return not (a == b == c or b == c == d)


def compte_bandes(n, clauses):
    gabarit = reconnaitre_bandes(n, clauses)
    if gabarit is None:
        return None, {}
    origine, motifs = gabarit
    etats = list(product(range(4), repeat=3))
    successeurs = [[j for j, v in enumerate(etats)
                    if all(paires_compatibles(x, y) for x, y in zip(u, v))]
                   for u in etats]
    admis = {}
    for motif in set(motifs):
        admis[motif] = {j for j, u in enumerate(etats)
                        if any(((paire >> (1-cote)) & 1) == signe
                               for paire, (cote, signe) in zip(u, motif))}
    transferts = {m: [[v for v in suite if v in candidats] for suite in successeurs]
                  for m, candidats in admis.items()}
    total = additions = fermetures = 0
    pic = 1
    for depart in admis[motifs[0]]:
        couche = {depart: 1}
        for i in range(1, len(motifs)):
            suite = {}
            table = transferts[motifs[i]]
            for u, nombre in couche.items():
                for v in table[u]:
                    suite[v] = suite.get(v, 0) + nombre
                    additions += 1
            couche = suite
            pic = max(pic, len(couche))
        a, b, c = etats[depart]
        cible = 16*b + 4*c + a
        for u, nombre in couche.items():
            if cible in successeurs[u]:
                total += nombre
                fermetures += 1
    premier = motifs[0]
    return total, {
        "phase_lampes": origine, "etats_colonne_bruts": len(etats),
        "origines_admises": len(admis[premier]), "pic_etats_vivants_par_origine": pic,
        "motifs": len(admis), "additions_de_transfert": additions,
        "termes_de_fermeture": fermetures,
        "arcs_admis_du_premier_motif_vers_lui_meme": sum(
            len(transferts[premier][u]) for u in admis[premier]),
    }


def modele_disjoint(n, clauses):
    """BFS d'augmentation itératif. Précondition : supports disjoints validés."""
    tailles = ([3] if n % 2 else []) + [2] * ((n - (3 if n % 2 else 0)) // 2)
    position = [(b, i) for b, taille in enumerate(tailles) for i in range(taille)]
    adj = []
    for c in clauses:
        choix = {}
        for v in c:
            b, i = position[abs(v) - 1]
            choix[b] = int(v > 0) ^ (i % 2)
        adj.append(choix)
    proprietaire = {}
    visites = inversions = 0
    for racine in range(len(clauses)):
        precedent = {racine: None}
        file = deque([racine])
        bloc_libre = None
        while file and bloc_libre is None:
            indice = file.popleft()
            for bloc in adj[indice]:
                visites += 1
                if bloc not in proprietaire:
                    bloc_libre = bloc
                    break
                suivant = proprietaire[bloc]
                if suivant not in precedent:
                    precedent[suivant] = (indice, bloc)
                    file.append(suivant)
        if bloc_libre is None:
            raise AssertionError("Le couplage garanti par Hall est introuvable.")
        while True:
            proprietaire[bloc_libre] = indice
            inversions += 1
            if precedent[indice] is None:
                break
            indice, bloc_libre = precedent[indice]
    debut = [0] * len(tailles)
    for bloc, indice in proprietaire.items():
        debut[bloc] = adj[indice][bloc]
    modele = tuple(debut[bloc] ^ (i % 2) for bloc, i in position)
    return modele, {"blocs": len(tailles), "clauses_appariees": len(proprietaire),
                    "aretes_examinees": visites, "affectations_de_bloc": inversions}


def resoudre(n, entree):
    clauses, disjoint = normaliser(n, entree)
    sortie = {"decision": "INCONNU", "modele": None, "statut_compte": "INCONNU",
              "compte": None, "methode": None, "mesures_compte": {}}
    if not disjoint:
        return sortie
    modele, mesures = modele_disjoint(n, clauses)
    sortie.update(decision="SAT", modele=modele, mesures_decision=mesures)
    for nom, compteur in (("blocs", compte_blocs), ("bandes", compte_bandes),
                          ("emboites", compte_emboites)):
        total, couts = compteur(n, clauses)
        if total is not None:
            sortie.update(statut_compte="EXACT", compte=total, methode=nom, mesures_compte=couts)
            break
    return sortie
