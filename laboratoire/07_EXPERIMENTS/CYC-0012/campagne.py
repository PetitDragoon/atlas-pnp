"""Campagnes sur ports copiés, câblages affines et portes OU/ET."""

from argparse import ArgumentParser
from itertools import combinations, product
import json
from pathlib import Path
from random import Random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0010"))
from masquage import construire, feuilles, geometrie, localiser, sat, selectionner
from ports_copies import instance as ports_historiques
from moteur import compiler_noeud as ancien
from substitution import compiler_noeud


def emballer(bloc, frontiere, vrais, renomme):
    noms_bloc = {abs(lit) for c in bloc for lit in c}
    debut = max(noms_bloc) + 1
    externes = range(debut, debut + len(noms_bloc) + 1 - len(frontiere))
    clique = (*frontiere, *externes)
    modele = vrais | set(clique)
    occurrences = [(c, True) for c in bloc] + [(c, False) for c in combinations(clique, 2)]
    noms = sorted(noms_bloc | set(clique))
    perm = noms.copy()
    if renomme:
        rng = Random(12027 + len(noms))
        rng.shuffle(occurrences)
        rng.shuffle(perm)
    images = dict(zip(noms, perm))

    def image(lit):
        return images[abs(lit)] if lit > 0 else -images[-lit]

    return (tuple(tuple(map(image, reversed(c) if renomme else c)) for c, _ in occurrences),
            frozenset(i for i, (_, dedans) in enumerate(occurrences) if dedans),
            tuple(map(image, frontiere)), set(map(image, modele)))


def xor_pair(noms):
    return [tuple(-v if b else v for v, b in zip(noms, bits))
            for bits in product((0, 1), repeat=3) if sum(bits) % 2]


def cablage(n, renomme, mode):
    clauses, bloc, bord, modele = ports_historiques(n, False)
    locales = [clauses[i] for i in sorted(bloc)]
    noms = {abs(lit) for c in locales for lit in c}
    frais = max(noms) + 1
    vrais = modele & noms
    resultat = []
    for c in locales:
        if len(c) != 2 or c[0] == bord[-1]:
            resultat.append(c)
            continue
        if c[0] > 0:
            continue  # La paire d'implications est remplacée une seule fois.
        s, copie = -c[0], c[1]
        h, k = frais, frais + 1
        frais += 2
        if mode == "affine":
            resultat.extend(xor_pair((s, h, k)) + xor_pair((copie, h, k)))
            if s in vrais:
                vrais.add(h)
        else:
            # h=¬s, k=h, copie=¬k. Aucun nom de bord ne change de signe.
            resultat.extend(((s, h), (-s, -h), (-h, k), (h, -k), (k, copie), (-k, -copie)))
            if s not in vrais:
                vrais.update((h, k))
    return emballer(resultat, bord, vrais, renomme)


def portes_ou_et(n, renomme):
    chaine = construire(n)
    suivant = 2 * n + 1
    bloc = []
    precedent = chaine.x[0]
    vrais = set((*chaine.x, chaine.a))
    for entree, sortie in zip(chaine.x[1:], chaine.privees):
        ou, et = suivant, suivant + 1
        suivant += 2
        bloc.extend(((-precedent, ou), (-entree, ou), (precedent, entree, -ou),
                     (precedent, -et), (entree, -et), (-precedent, -entree, et),
                     (ou, -sortie), (-et, -sortie), (-ou, et, sortie)))
        if precedent in vrais or entree in vrais:
            vrais.add(ou)
        if precedent in vrais and entree in vrais:
            vrais.add(et)
        if ou in vrais and et not in vrais:
            vrais.add(sortie)
        precedent = sortie
    bloc.append((chaine.a, -precedent))
    return emballer(bloc, (*chaine.x, chaine.a), vrais, renomme)


def verifier_absence_copies(locales, garde):
    """DPLL sur les clauses des portes, sans utiliser leurs tables calculées."""
    noms = sorted({abs(lit) for c in locales for lit in c} - {garde})
    assert sat(locales, {garde: False})
    for v in noms:
        assert all(sat(locales, {garde: True, v: b}) for b in (False, True))
    paires = 0
    for v, w in combinations(noms, 2):
        for ecart in (False, True):
            assert any(sat(locales, {garde: True, v: b, w: b ^ ecart})
                       for b in (False, True))
        paires += 1
    return paires


def mesurer(n, mode, renomme):
    if mode == "ports":
        clauses, bloc, bord, modele = ports_historiques(n, renomme)
    elif mode == "portes":
        clauses, bloc, bord, modele = portes_ou_et(n, renomme)
    else:
        clauses, bloc, bord, modele = cablage(n, renomme, mode)
    assert all(any((abs(lit) in modele) == (lit > 0) for lit in c) for c in clauses)
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    i = localiser(plan, bloc)
    assert feuilles(plan, i) == bloc and set(geo.variables(geo.bords[i])) == set(bord)
    locales = [clauses[j] for j in sorted(bloc)]
    sortie = compiler_noeud(clauses, plan, geo, i)
    racine = compiler_noeud(clauses, plan, geo, plan.racine)
    assert racine.statut == "refus" or racine.accepte(set())
    if mode == "portes":
        assert sortie.statut == "refus" and sortie.stats["paquets"] == 0
        assert not any(sortie.stats[k] for k in ("substitutions", "condensations", "retraits"))
    else:
        assert sortie.statut == "affine" and not sortie.visibles
        attendues = {((tuple(sorted(bord[:-1])), 0),), (((bord[-1],), 1),)}
        assert set(sortie.branches) == attendues
        assert racine.statut != "refus"
        assert sortie.stats["paquets"] == n - 1
        assert sortie.stats["condensations"] == 4 * (n - 1)
        assert sortie.stats["substitutions"] == (3 if mode == "signe" else 1) * 4 * (n - 1)
        if mode == "affine":
            assert sortie.stats["retraits"] == 4 * (n - 1)
    precedent = ancien(clauses, plan, geo, i) if mode == "ports" else None
    if precedent is not None:
        assert precedent.statut == "refus"
    limite_oracle = {"ports": 5, "affine": 3, "signe": 4, "portes": 8}[mode]
    paires = verifier_absence_copies(locales, bord[-1]) if mode == "portes" and n <= 5 else 0
    mots = admis = 0
    if n <= limite_oracle:
        for bits in product((False, True), repeat=len(bord)):
            valeur = sat(locales, dict(zip(bord, bits)))
            assert valeur == (bits[-1] or sum(bits[:-1]) % 2 == 0)
            if sortie.statut != "refus":
                assert sortie.accepte({v for v, bit in zip(bord, bits) if bit}) == valeur
            mots += 1
            admis += valeur
    return dict(n=n, mode=mode, renomme=renomme, noeud=i, clauses=len(clauses),
                feuilles=len(bloc), largeur_bord=len(bord), stats=sortie.stats,
                ancien=precedent.statut if precedent else None, statut=sortie.statut,
                racine=racine.statut, mots_oracle=mots, admis_oracle=admis,
                paires_hors_garde_controlees=paires)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("ports", "affine", "signe", "portes"))
    parser.add_argument("--tailles", type=int, nargs="+")
    args = parser.parse_args()
    tailles = {"ports": (3, 4, 5, 8, 16, 32), "signe": (3, 4, 8, 16),
               "affine": (3, 4, 8, 16), "portes": (3, 4, 5, 8, 16, 32)}
    resultats = [mesurer(n, mode, r)
                 for mode in ([args.mode] if args.mode else tailles)
                 for n in (args.tailles or tailles[mode]) for r in (False, True)]
    print(json.dumps(resultats, ensure_ascii=False, indent=2))
