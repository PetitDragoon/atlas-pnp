"""Séparation par lecture de parités. Tests finis sans dépendance, sans écriture."""

from functools import lru_cache
from itertools import combinations, product
from random import Random


def famille(longueur):
    """Deux branches gardées, deux chemins par branche. Littéraux signés dès 1."""
    assert longueur >= 3
    chemins = []
    clauses = []
    prochain = 2
    for b in (0, 1):
        pivot = prochain
        prochain += 1
        for depart in (pivot, -pivot):
            chemin = [depart, *range(prochain, prochain + longueur - 1), -depart]
            prochain += longueur - 1
            chemins.append(chemin)
            garde = 1 if b == 0 else -1
            clauses.extend((garde, -x, y) for x, y in zip(chemin, chemin[1:]))
    assert prochain - 1 == 4 * longueur - 1
    assert len({tuple(sorted(map(abs, c))) for c in clauses}) == 4 * longueur
    return chemins, clauses


def faux(litteral, bit):
    return bit == (litteral < 0)


def controle_retraits(chemins, clauses, longueur):
    for cible in range(len(clauses)):
        chemin, saut = divmod(cible, longueur)
        valeurs = {1: chemin // 2}
        for j, lit in enumerate(chemins[chemin]):
            valeurs[abs(lit)] = (j <= saut) ^ (lit < 0)
        erreurs = [i for i, clause in enumerate(clauses)
                   if all(faux(l, valeurs.get(abs(l), 0)) for l in clause)]
        assert erreurs == [cible]


def controle_hall(clauses):
    """Examen de toutes les sous-familles, sans doublons de clauses."""
    supports = [sum(1 << (abs(x) - 1) for x in c) for c in clauses]
    meilleur = len(clauses)
    for taille in range(1, len(clauses) + 1):
        if taille >= meilleur:
            break
        for groupe in combinations(supports, taille):
            support = 0
            for bloc in groupe:
                support |= bloc
            n = support.bit_count()
            if n < taille + 2:
                meilleur = min(meilleur, n)
    return meilleur


def parite(x):
    return x.bit_count() & 1


@lru_cache(maxsize=None)
def noyaux(dimension):
    # Toutes les paires de lignes possibles, y compris les rangs 0 et 1.
    mots = range(1 << dimension)
    nuls = [sum(1 << x for x in mots if not parite(a & x)) for a in mots]
    return set(a & b for a, b in product(nuls, repeat=2))


def controle_petits_poids(clauses, longueur):
    """Pour chaque départ, chercher directement une translation passant les clauses."""
    variables = [abs(l) for clause in clauses for l in clause]
    blocs = [7 << (3*i) for i in range(len(clauses))]
    copies = {v: sum(1 << i for i, k in enumerate(variables) if k == v)
              for v in set(variables)}
    visites = 0
    tests = 0
    for poids in range(longueur + 1):
        for positions in combinations(range(len(variables)), poids):
            visites += 1
            y = sum(1 << i for i in positions)
            if not any(y & c == c for c in blocs):
                continue  # La translation nulle convient à toutes les paires.
            actifs = sorted({variables[i] for i in positions})
            translations = [0]
            for v in actifs:
                translations += [x ^ copies[v] for x in translations]
            ok = sum(1 << i for i, t in enumerate(translations)
                     if all((y ^ t) & c != c for c in blocs))
            for noyau in noyaux(len(actifs)):
                assert ok & noyau
                tests += 1
    return visites, tests


def controle_arbre(chemins, clauses, longueur):
    """Chaque feuille désigne une clause fausse sur son chemin de réponses."""
    feuilles = set()

    def verifier(numero, bas, haut, reponses):
        chemin = chemins[numero]
        if haut - bas == 1:
            indice = numero * longueur + bas
            assert indice not in feuilles
            feuilles.add(indice)
            assert all(faux(l, reponses[abs(l)]) for l in clauses[indice])
            assert len(reponses) <= 2 + (longueur - 1).bit_length()
            return
        milieu = (bas + haut) // 2
        cle = chemin[milieu]
        assert cle > 0 and cle not in reponses
        verifier(numero, bas, milieu, {**reponses, cle: 0})
        verifier(numero, milieu, haut, {**reponses, cle: 1})

    for i, chemin in enumerate(chemins):
        verifier(i, 0, longueur, {1: i // 2, abs(chemin[0]): int(chemin[0] > 0)})
    assert feuilles == set(range(4 * longueur))


def controle_interpolation(chemins, clauses, longueur):
    """Évaluer la somme des produits relevés sur les occurrences."""
    lits = [l for clause in clauses for l in clause]
    reperes = {abs(l): i for i, l in enumerate(lits)}

    def valeur(mot):
        def lire(lit):
            return mot[reperes[abs(lit)]] ^ (lit < 0)

        def rec(i, a, b):
            if a + 1 == b:
                k = i * longueur + a
                return int(all(faux(l, mot[3*k+j]) for j, l in enumerate(clauses[k])))
            m = (a+b) // 2
            chaine = chemins[i]
            return ((1 ^ lire(chaine[b])) & rec(i, a, m)) ^ (lire(chaine[a]) & rec(i, m, b))

        return sum(rec(i, 0, longueur) for i in range(4)) % 2

    alea = Random(53)
    if longueur <= 4:
        affectations = product((0, 1), repeat=4*longueur-1)
    else:
        affectations = ([alea.randrange(2) for _ in reperes] for _ in range(20))
    for x in affectations:
        assert valeur([x[abs(l)-1] for l in lits]) == 1
    for _ in range(20):
        mot = [alea.randrange(2) for _ in lits]
        for k, clause in enumerate(clauses):
            if all(faux(l, mot[3*k+j]) for j, l in enumerate(clause)):
                mot[3*k] ^= 1
        assert valeur(mot) == 0


def controle_transformation(longueur):
    """Un module par clause, y compris si les occurrences sources sont incohérentes."""
    for signes in product((0, 1), repeat=3):
        gardes = [(0, 2, 1)[i % 3] for i in range(2*longueur)]
        for mot in product((0, 1), repeat=3):
            a, b, c = [x ^ s for x, s in zip(mot, signes)]
            gardes_vraies = [(a, b, c)[j] for j in gardes]
            # Inclusion affine d'un mot brut de la clause dans le module.
            premier = [1, 1 ^ a, b] + [0]*(longueur-2)
            second = [0]*longueur + [1]
            erreurs = []
            for numero, chemin in enumerate((premier, second)):
                for i, (x, y) in enumerate(zip(chemin, chemin[1:])):
                    j = numero*longueur + i
                    if x and not y and not gardes_vraies[j]:
                        erreurs.append(j)
            assert erreurs == ([] if a or b or c else [1])
    if longueur <= 6:
        # Vérifier la projection et le polynôme du défaut sur toutes les extensions.
        for valeurs in product((0, 1), repeat=3):
            possible = False
            for extension in product((0, 1), repeat=2*longueur-1):
                u = extension[0]
                chemins = [[u, *extension[1:longueur], 1 ^ u],
                           [1 ^ u, *extension[longueur:], u]]
                erreurs = []
                for i, g in enumerate(gardes):
                    numero, j = divmod(i, longueur)
                    x, y = chemins[numero][j:j+2]
                    erreurs.append((1 ^ valeurs[g])*x*(1 ^ y))
                possible |= not any(erreurs)

                def rec(numero, a, b):
                    if b == a+1:
                        i = numero*longueur + a
                        return erreurs[i] * int(not any(valeurs[t] for t in range(3)
                                                        if t != gardes[i]))
                    mid = (a+b)//2
                    return ((1 ^ chemins[numero][b])*rec(numero, a, mid)
                            ^ chemins[numero][a]*rec(numero, mid, b))

                assert rec(0, 0, longueur) ^ rec(1, 0, longueur) == int(not any(valeurs))
            assert possible == any(valeurs)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les contrôles exigent les assertions Python.")
    for longueur in (3, 4, 5, 6, 8, 16, 64, 256, 1024):
        controle_transformation(longueur)
        chemins, clauses = famille(longueur)
        controle_retraits(chemins, clauses, longueur)
        controle_arbre(chemins, clauses, longueur)
        controle_interpolation(chemins, clauses, longueur)
        if longueur <= 6:
            assert controle_hall(clauses) == longueur + 1
        cas = controle_petits_poids(clauses, longueur) if longueur <= 4 else None
        print(longueur, len(clauses), cas)
