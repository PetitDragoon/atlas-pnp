"""Contrôle distinct des modes figés : composantes autour d’un littéral d’ancrage."""
from collections import defaultdict
from itertools import product
import json

from reduction import normaliser_formule, verifier_domaine


def domaines_par_litteral(formule, bord):
    """Pour chaque littéral, joindre les deux autres noms privés de ses ternaires."""
    graphes = defaultdict(dict)
    for c in formule:
        if len(c) != 3:
            continue
        for i, ancre in enumerate(c):
            v, w = abs(c[(i + 1) % 3]), abs(c[(i + 2) % 3])
            if v in bord or w in bord:
                continue
            g = graphes[ancre]
            g.setdefault(v, set()).add(w)
            g.setdefault(w, set()).add(v)
    candidats = {}
    for ancre, graphe in sorted(graphes.items()):
        vus = set()
        for depart in graphe:
            if depart in vus:
                continue
            pile, composante = [depart], {depart}
            while pile:
                suivants = graphe[pile.pop()] - composante
                composante.update(suivants)
                pile.extend(suivants)
            vus.update(composante)
            candidats.setdefault(tuple(sorted(composante)), ancre)
    return candidats


def retirer_par_ancre(clauses, bord):
    """Un seul retrait, vérifié sur toutes les incidences du domaine choisi."""
    formule = normaliser_formule(clauses)
    candidats = domaines_par_litteral(formule, set(bord))
    meilleur, ancre = None, None
    for domaine, ancre_candidate in candidats.items():
        cert = verifier_domaine(formule, domaine)
        if cert is None:
            continue
        if meilleur is None or (-len(cert.clauses), domaine) < (-len(meilleur.clauses), meilleur.domaine):
            meilleur, ancre = cert, ancre_candidate
    if meilleur is None:
        return formule, None, None, len(candidats)
    retirees = set(meilleur.clauses)
    return tuple(c for c in formule if c not in retirees), meilleur, ancre, len(candidats)


def campagne():
    from anneaux import construire, compiler, feuilles, geometrie, localiser, sat, selectionner

    mesures = []
    for n, r in ((3, 3), (3, 11), (4, 17), (5, 19), (3, 31)):
        disperse = r != 3
        for renomme in (False, True):
            clauses, indices, ports, _ = construire(n, r, disperse, renomme)
            # La seconde présentation combine permutation du générateur et changement de signes.
            def polarite(v):
                return renomme and abs(v) % 3 == 1
            cnf = [tuple(-v if polarite(v) else v for v in c) for c in clauses]
            plan = selectionner(cnf)
            nbloc = localiser(plan, indices)
            geo = geometrie(cnf, plan)
            assert feuilles(plan, nbloc) == indices and set(geo.variables(geo.bords[nbloc])) == set(ports)
            brut = [cnf[i] for i in sorted(indices)]
            residu, cert, ancre, nb = retirer_par_ancre(brut, ports)
            assert cert is not None and len(cert.domaine) == r and len(cert.clauses) == r * (4*n - 2)
            assert len(residu) == 9*n - 8
            sortie = compiler(residu, ports, indice=nbloc)
            assert sortie.statut == "affine"
            admis = 0
            for mot in product((False, True), repeat=len(ports)):
                brut_vrais = dict(zip(ports, mot))
                original = [bit ^ polarite(v) for v, bit in brut_vrais.items()]
                ok = original[-1] or sum(original[:-1]) % 2 == 0
                assert sat(brut, brut_vrais.copy()) == ok
                assert sortie.accepte({v for v in ports if brut_vrais[v]}) == ok
                admis += ok
            mesures.append(dict(n=n, r=r, disperse=disperse, presentation_signee=renomme,
                                candidats=nb, ancre=ancre, domaine=cert.domaine, vrais=cert.vrais,
                                effacees=len(cert.clauses), residu=len(residu), branches=sortie.branches,
                                mots=2**len(ports), admis=admis))
    return mesures


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
