"""Contre-épreuve du détecteur par littéral sur les translations du plan fini."""
from argparse import ArgumentParser
from itertools import product
import json
from math import isqrt

from anneaux import dimacs, emballer, feuilles, geometrie, localiser, noms, portes_ou_et, sat, selectionner
from espaces import compiler
from liens_litteral import retirer_par_ancre
from reduction import reduire, verifier_domaine


def construire_tore(n, p, renomme):
    if p < 3 or any(p % k == 0 for k in range(2, isqrt(p) + 1)):
        raise ValueError("Le paramètre p doit être un nombre premier impair.")
    f, ids, bord, ref = portes_ou_et(n, False)
    base = [f[i] for i in sorted(ids)]
    anciens = sorted(noms(base))
    points = list(product(range(p), repeat=2))
    base_plan = [(1, 0), (0, 1)]
    pas = base_plan + [v for v in points if v != (0, 0) and v not in base_plan]
    if len(pas) < len(anciens):
        raise ValueError("Il faut au moins un pas différent par ancien nom.")
    auxiliaires = {point: max(anciens) + 1 + i for i, point in enumerate(points)}
    bloc = base.copy()
    for v, (dx, dy) in zip(anciens, pas):
        lit = v if v in ref else -v
        for (x, y), h in auxiliaires.items():
            cible = auxiliaires[((x + dx) % p, (y + dy) % p)]
            bloc.append((lit, -h, cible))
    return emballer(bloc, bord, ref.intersection(anciens), renomme)


def mesurer(n, p, renomme):
    f, ids, ports, modele = construire_tore(n, p, renomme)
    assert all(any((abs(l) in modele) == (l > 0) for l in c) for c in f)
    plan = selectionner(f)
    geo = geometrie(f, plan)
    i = localiser(plan, ids)
    assert feuilles(plan, i) == ids and set(geo.variables(geo.bords[i])) == set(ports)
    brut = [f[j] for j in sorted(ids)]
    # L'oracle d'attribution ne sert qu'après exécution de la recherche aveugle.
    sans, cert, ancre, nb = retirer_par_ancre(brut, ports)
    assert cert is None and ancre is None
    for elargi in (False, True):
        residue, petits = reduire(brut, ports, elargi=elargi)
        assert not petits and residue == sans
    rendu = compiler(sans, ports, indice=i)
    assert rendu.statut == "refus" and rendu.stats["tables"] == 0
    anciens = noms(c for c in brut if len(c) == 2)
    h = noms(brut) - anciens
    temoin = verifier_domaine(brut, h)
    assert temoin and len(h) == p*p and len(temoin.clauses) == (4*n-2)*p*p
    retirees = set(temoin.clauses)
    portes = [c for c in sans if c not in retirees]
    assert len(portes) == 9*n-8
    sortie = compiler(portes, ports, indice=i)
    assert sortie.statut == "affine"
    admis = 0
    for mot in product((0, 1), repeat=len(ports)):
        valeurs = dict(zip(ports, mot))
        ok = bool(mot[-1] or sum(mot[:-1]) % 2 == 0)
        assert sat(brut, valeurs.copy()) == ok
        assert sortie.accepte({v for v in ports if valeurs[v]}) == ok
        admis += ok
    return dict(n=n, p=p, renomme=renomme, fichier=len(f), bloc=len(brut), noeud=i, bord=ports,
                domaines_testes=nb, taille_domaine_fourni=len(h), retirees=len(retirees),
                residu=len(portes), admis=admis, mots=2**len(ports), certifie_par_ancre=False,
                compilateur=rendu.statut, branches_apres_domaine_fourni=sortie.branches)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--dimacs", action="store_true", help="émettre le témoin à trois données")
    if parser.parse_args().dimacs:
        print(dimacs(construire_tore(3, 5, False)[0]), end="")
    else:
        resultats = [mesurer(n, p, r) for n, p in ((3, 5), (4, 5), (3, 7)) for r in (False, True)]
        print(json.dumps(resultats, ensure_ascii=False, indent=2))
