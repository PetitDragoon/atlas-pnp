"""Vérifier la découverte brute, les transports signés et les quatre projections."""

import argparse
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from time import perf_counter


ICI = Path(__file__).resolve().parent
CYCLE_25 = ICI.parent / "CYC-0025"
sys.path.insert(0, str(CYCLE_25))
spec = spec_from_file_location("campagne_historique_25", CYCLE_25 / "campagne.py")
historique = module_from_spec(spec)
spec.loader.exec_module(historique)

from sonde import analyser


def egalite(x, y):
    return ((-x, y), (x, -y))


def familles():
    """Noms DIMACS de construction réservés à la fabrication et au contrôle."""
    yield "unites_repetees", ((74,), (74,), (74, 74)), ((-74,), (-74,)), 19
    for taille, h in ((5, 23), (24, 35)):
        w = tuple(range(74, 74 + taille))
        a = tuple(c for x, y in zip(w, w[1:]) for c in egalite(x, y))
        yield f"chaine_{taille}", a, egalite(w[0], -w[-1]), h

    w = tuple(range(74, 86))
    aretes = [(w[(i - 1) // 2], w[i]) for i in range(1, len(w))]
    aretes += [(w[7], w[11]), (w[10], w[4]), (w[7], w[11])]
    a = tuple(c for x, y in aretes for c in egalite(x, y))
    b = egalite(w[7], -w[11]) + egalite(w[0], w[2])
    yield "branches_cycle_12", a, b, 30


def entrees():
    source = tuple(historique.lire_dimacs(historique.SOURCE))
    bloc = historique.BLOC
    assert len(source) == 1592 and max(historique.variables(source)) == 71
    anciens = {}
    for taille in (1594, 1597):
        fichier = CYCLE_25 / f"tore-{taille}.cnf"
        clauses = tuple(historique.lire_dimacs(fichier))
        assert len(clauses) == taille and fichier.read_bytes() == historique.encoder(clauses)
        anciens[taille] = clauses
    assert anciens[1594] == source[:bloc] + historique.familles()["historique_2"] + source[bloc:]
    assert anciens[1597] == source[:bloc] + historique.GARDE + ((72, 73, 11),) + source[bloc:]
    yield "historique_1594", anciens[1594], bloc + 2, None, "CYC-0025/tore-1594.cnf"

    # Le dépôt historique archive le fichier complet avec raccord. Restaurer le
    # prédécesseur de 1 596 occurrences par le retrait exact de la cinquième.
    raccord = bloc + len(historique.GARDE)
    sans_raccord = anciens[1597][:raccord] + anciens[1597][raccord + 1:]
    with TemporaryDirectory() as travail:
        fichier = Path(travail) / "tore-1596.cnf"
        fichier.write_bytes(historique.encoder(sans_raccord))
        relues = tuple(historique.lire_dimacs(fichier))
    assert relues == source[:bloc] + historique.GARDE + source[bloc:]
    yield "historique_1596", relues, bloc + 4, None, "tore-1597.cnf sans l’occurrence 301"
    gardes = tuple(tuple(c[1:]) for c in historique.GARDE)
    yield ("historique_1597", anciens[1597], bloc + 5,
           (gardes[:2], gardes[2:], 11), "CYC-0025/tore-1597.cnf")
    for nom, a, b, h in familles():
        ajouts = tuple((72, *c) for c in a) + tuple((73, *c) for c in b) + ((72, 73, h),)
        yield nom, source[:bloc] + ajouts + source[bloc:], bloc + len(ajouts), (a, b, h), None


def transport_certificats(originales, clauses, image, ordre, resultat, reference):
    inverse = {abs(w): v if w > 0 else -v for v, w in image.items()}
    domaine_h = tuple(sorted(abs(image[v]) for v in historique.H))
    assert domaine_h in resultat.candidats
    indices_h = None
    certificats = []
    for cert in resultat.certificats:
        indices = historique.certificat_brut(clauses, cert)
        signes = {v if v in cert.vrais else -v for v in cert.domaine}
        signes_source = {historique.signe(inverse, v) for v in signes}
        domaine_source = tuple(sorted(map(abs, signes_source)))
        indices_source = tuple(sorted(ordre[i - 1] + 1 for i in indices))
        attendus = tuple(i for i, c in enumerate(originales, 1)
                         if any(abs(v) in domaine_source for v in c))
        assert indices_source == attendus
        assert all(signes_source.intersection(originales[i - 1]) for i in indices_source)
        if domaine_source not in reference:
            reference[domaine_source] = signes_source
        signes_transportes = {historique.signe(image, v) for v in reference[domaine_source]}
        assert all(signes_transportes.intersection(clauses[i - 1]) for i in indices)
        certificats.append(dict(domaine=cert.domaine, vrais=cert.vrais,
                                indices_bruts_base_un=indices, nombre_retraits=len(indices),
                                signes_valides_apres_transport=True,
                                indices_exacts_apres_transport=True))
        if cert.domaine == domaine_h:
            assert indices_h is None
            indices_h = indices
    assert indices_h is not None
    return indices_h, certificats, inverse


def campagne():
    rapport = dict(graines=historique.GRAINES,
                   ordre_mots=["".join(str(int(bit)) for bit in mot) for mot in historique.MOTS],
                   cas={})
    for nom, originales, taille_bloc, gardees, provenance in entrees():
        debut = perf_counter()
        detail = dict(provenance=provenance, presentations=[])
        if gardees:
            a, b, h = gardees
            w = historique.variables(a + b)
            assert historique.sat(a, {}) and historique.sat(b, {}) and not historique.sat(a + b, {})
            assert not (w & set(range(1, 74))) and h in historique.H
            detail["gardes"] = dict(A=a, B=b, h=h, taille_W=len(w), A_SAT=True, B_SAT=True,
                                    conjonction_SAT=False)
        temoins = {}
        for graine in historique.GRAINES:
            clauses, image, ordre = historique.presenter(originales, graine)
            # L'analyse reçoit exclusivement les clauses dans l'ordre de cette présentation.
            resultat = analyser(clauses)
            indices, certificats, inverse = transport_certificats(
                originales, clauses, image, ordre, resultat, temoins)
            signature = historique.signature(resultat, inverse)
            if graine is None:
                signature_source = signature
            else:
                assert signature == signature_source
            paire = tuple(sorted((image[72], image[73]))) if 72 in image else None
            couple_acquis = paire in resultat.paires if paire else None
            if gardees:
                assert couple_acquis
            projections = historique.projections(clauses, ordre, image, taille_bloc, indices)
            detail["presentations"].append(dict(
                graine=graine, occurrences=len(clauses), variables=len(image),
                sha256_dimacs=sha256(historique.encoder(clauses)).hexdigest(),
                essais=resultat.essais, tours=resultat.tours, rang=resultat.rang,
                dimension=resultat.dimension, unites=sorted(resultat.unites),
                nombre_paires=len(resultat.paires), couple_des_gardes_acquis=couple_acquis,
                candidats=resultat.candidats, certificats=certificats, H_certifie=True,
                retraits_sur_H=len(indices), **projections))
            print(f"{nom} graine {graine} — {perf_counter() - debut:.2f} s cumulées",
                  file=sys.stderr, flush=True)
        rapport["cas"][nom] = detail
    return rapport


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="écrire la campagne positive vérifiée")
    args = parser.parse_args()
    contenu = (json.dumps(campagne(), ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    sortie = ICI / "campagne.json"
    if args.ecrire:
        sortie.write_bytes(contenu)
    else:
        assert sortie.read_bytes() == contenu, "campagne.json diffère du rejeu"
    print(f"{sha256(contenu).hexdigest()}  {sortie.name}")
