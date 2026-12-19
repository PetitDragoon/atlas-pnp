"""Transplanter sur le tore les deux parités cachées proposées par l'équipe C."""

import argparse
from hashlib import sha256
import importlib.util
from itertools import combinations, product
import json
from pathlib import Path

from sonde import Sonde, analyser, certifier, lire_dimacs, normaliser_formule, sous_clauses

ICI = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("campagne_cycle25", ICI.parent / "CYC-0025/campagne.py")
historique = importlib.util.module_from_spec(spec)
spec.loader.exec_module(historique)
P, Q, X, Y, U, V, T = range(72, 79)
H = historique.H
PONT = (P, Q, H[0])


def parite(i, j, t):
    return ((i, j, -t), (i, -j, t), (-i, j, t), (-i, -j, -t))


def gardes():
    return ((P, -X, Y), (P, X, -Y), (Q, U, V), (Q, -U, -V),
            *parite(X, Y, T), *parite(U, V, T))


def satisfait(clauses, valeurs):
    return all(any(valeurs[abs(lit)] == (lit > 0) for lit in c) for c in clauses)


def petit_temoin():
    brutes = ((H[0], 1, 2), *gardes(), PONT)
    noms = sorted({abs(lit) for c in brutes for lit in c})
    modeles = [valeurs for bits in product((False, True), repeat=len(noms))
               if satisfait(brutes, valeurs := dict(zip(noms, bits)))]
    distribution = [sum((v[P], v[Q]) == paire for v in modeles)
                    for paire in product((False, True), repeat=2)]
    propres = {d for c in normaliser_formule(brutes) for k in range(len(c))
               for d in combinations(c, k)}
    impliquees = sorted(d for d in propres if all(satisfait((d,), v) for v in modeles))
    assert distribution == [0, 28, 28, 56] and impliquees == [(P, Q)]
    assert not Sonde(brutes).conflit((-P, -Q))
    return dict(affectations=2 ** len(noms), modeles=len(modeles), gardes_00_01_10_11=distribution,
                sous_clauses=len(propres), impliquees=impliquees)


def experience(ecrire):
    ancien = tuple(lire_dimacs(historique.SOURCE))
    assert all(historique.sat(ancien, {H[0]: b}) for b in (False, True))
    ajout = (*gardes(), PONT)
    limite = historique.BLOC + len(ajout)
    brutes = ancien[:historique.BLOC] + ajout + ancien[historique.BLOC:]
    contenu = historique.encoder(brutes)
    dimacs = ICI / "tore-1605.cnf"
    if ecrire:
        dimacs.write_bytes(contenu)
    assert dimacs.read_bytes() == contenu and tuple(lire_dimacs(dimacs)) == brutes
    assert not historique.sat(gardes(), {P: False, Q: False})
    assert not Sonde(gardes()).conflit((-P, -Q))
    presentations = []
    for graine in historique.GRAINES:
        clauses, image, ordre = historique.presenter(brutes, graine)
        rep = analyser(clauses)
        h = tuple(sorted(abs(image[i]) for i in H))
        paire = tuple(sorted((image[P], image[Q])))
        pont = tuple(sorted((image[P], image[Q], image[H[0]])))
        final = (*clauses, *((v,) for v in rep.unites), *rep.paires)
        assert not Sonde(clauses).conflit(tuple(-v for v in paire))
        assert not Sonde(final).conflit(tuple(-v for v in paire))
        assert paire not in rep.paires and sous_clauses(pont, rep.unites, rep.paires) == (pont,)
        assert h not in rep.candidats and all(c.domaine != h for c in rep.certificats)
        # H est fourni uniquement après exécution du détecteur.
        fourni = certifier(clauses, h)
        assert fourni is not None
        indices = historique.certificat_brut(clauses, fourni)
        indices_canoniques = sorted(ordre[i - 1] + 1 for i in indices)
        assert indices_canoniques == [*range(47, 297), limite]
        tables = historique.projections(clauses, ordre, image, limite, indices)
        presentations.append(dict(graine=graine, rang=rep.rang, dimension=rep.dimension,
                                  tours=rep.tours, essais=rep.essais, candidats=rep.candidats,
                                  certificats_decouverts=[c.domaine for c in rep.certificats],
                                  pont_minimal=pont, paire_apprise=False, domaine_fourni=h,
                                  vrais=fourni.vrais, indices_bruts=indices, **tables))
    return dict(source="exploration indépendante C", petit_temoin=petit_temoin(),
                sha256_dimacs=sha256(contenu).hexdigest(), nombre_clauses=len(brutes),
                noms=max(map(abs, (lit for c in brutes for lit in c))),
                presentations=presentations)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true")
    ecrire = parser.parse_args().ecrire
    contenu = json.dumps(experience(ecrire), indent=2, ensure_ascii=False) + "\n"
    fichier = ICI / "adverse.json"
    if ecrire:
        fichier.write_text(contenu, encoding="utf-8")
    else:
        assert fichier.read_text(encoding="utf-8") == contenu
    print(sha256(contenu.encode()).hexdigest(), fichier.name)
