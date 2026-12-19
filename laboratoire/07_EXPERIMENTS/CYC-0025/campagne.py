"""Rejouer les sondes, les certificats bruts et les projections du cycle 25."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from random import Random
import sys
from time import perf_counter

from propagation import analyser, certifier, lire_dimacs
from minimales import analyser_minimales

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0004"))
from encodage_hwb import sat, variables

SOURCE = ICI.parent / "CYC-0021" / "tore-ternaire.cnf"
BLOC = 296
H = tuple(range(11, 36))
PORTS = (1, 2, 3, 4)
GRAINES = (None, 25, 1594)
MOTS = tuple(product((False, True), repeat=4))
PAIRES_GARDES = ((-1, 7), (1, -8), (7, -8), (72, 73))
GARDE = ((72, -74, 75), (72, 74, -75), (73, 74, 75), (73, -74, -75))
FICHIERS = {"historique_2": "tore-1594.cnf", "adverse_5": "tore-1597.cnf"}


def familles():
    deux = PAIRES_GARDES[:2]
    trois = PAIRES_GARDES[:3]
    return {
        "base": (),
        "historique_2": ((-1, 7, 11), (-1, 7, 12)),
        "rampe_50": tuple((*paire, h) for h in H for paire in deux),
        "transitive_1": ((7, -8, 11),),
        "rampe_75": tuple((*paire, h) for h in H for paire in trois),
        "adverse_5": (*GARDE, (72, 73, 11)),
    }


def encoder(clauses):
    lignes = [f"p cnf {max(variables(clauses))} {len(clauses)}"]
    lignes.extend(" ".join(map(str, (*c, 0))) for c in clauses)
    return ("\n".join(lignes) + "\n").encode("ascii")


def signe(image, lit):
    return image[abs(lit)] if lit > 0 else -image[abs(lit)]


def presenter(originales, graine):
    noms = sorted(variables(originales))
    ordre = list(range(len(originales)))
    if graine is None:
        return originales, {v: v for v in noms}, ordre
    rng = Random(graine)
    permutation = noms.copy()
    rng.shuffle(permutation)
    inverses = set(rng.sample(noms, len(noms) // 2))
    image = {v: -w if v in inverses else w for v, w in zip(noms, permutation)}
    rng.shuffle(ordre)
    clauses = []
    for j in ordre:
        lits = [signe(image, v) for v in originales[j]]
        rng.shuffle(lits)
        clauses.append(tuple(lits))
    assert {image[v] > 0 for v in H} == {False, True}
    return tuple(clauses), image, ordre


def certificat_brut(clauses, certificat):
    domaine, vrais = set(certificat.domaine), set(certificat.vrais)
    assert vrais <= domaine
    litteraux = vrais | {-v for v in domaine - vrais}
    indices = tuple(i for i, c in enumerate(clauses, 1) if domaine.intersection(map(abs, c)))
    assert indices == certificat.indices
    assert tuple(clauses[i - 1] for i in indices) == certificat.clauses
    assert all(litteraux.intersection(clauses[i - 1]) for i in indices)
    return indices


def signature(resultat, inverse):
    """Ramener tous les retours structurels aux coordonnées de la présentation initiale."""
    def domaine(d):
        return tuple(sorted(abs(inverse[v]) for v in d))

    return (frozenset(signe(inverse, v) for v in getattr(resultat, "unites", ())),
            frozenset(tuple(sorted(signe(inverse, v) for v in paire))
                      for paire in resultat.paires),
            resultat.tours, resultat.essais, resultat.rang, resultat.dimension,
            tuple(sorted(domaine(d) for d in resultat.candidats)),
            tuple(sorted(domaine(c.domaine) for c in resultat.certificats)))


def verifier_methodes(clauses, image, mode, resultat, cert_fourni, cas):
    domaine = set(cert_fourni.domaine)
    est_transitif = cas in ("transitive_1", "rampe_75")
    attendu = (mode == "minimales" and cas != "adverse_5"
               or mode == "premier_tour" and not est_transitif and cas != "adverse_5")
    exacts = [c for c in resultat.certificats if set(c.domaine) == domaine]
    assert len(exacts) == int(attendu) and len(resultat.certificats) == len(exacts)
    assert any(set(d) == domaine for d in resultat.candidats) == attendu
    for cert in resultat.certificats:
        assert certificat_brut(clauses, cert) == cert_fourni.indices
    gardes = {str(p): tuple(sorted(signe(image, v) for v in p)) in resultat.paires
              for p in PAIRES_GARDES if all(abs(v) in image for v in p)}
    return dict(rang=resultat.rang, dimension=resultat.dimension, tours=resultat.tours,
                essais=resultat.essais, paires=len(resultat.paires), gardes_acquises=gardes,
                unites=sorted(getattr(resultat, "unites", ())), candidats=resultat.candidats,
                certificats=[dict(domaine=c.domaine, vrais=c.vrais, retraits=len(c.indices))
                             for c in resultat.certificats], domaine_retrouve=bool(exacts))


def projections(clauses, ordre, image, taille_bloc, indices):
    locales = [c for c, j in zip(clauses, ordre) if j < taille_bloc]
    dehors = [c for c, j in zip(clauses, ordre) if j >= taille_bloc]
    ports = [image[v] for v in PORTS]
    assert variables(locales) & variables(dehors) == set(map(abs, ports))
    retires = set(indices)
    residu = [c for i, c in enumerate(clauses, 1) if i not in retires]
    residu_local = [c for i, (c, j) in enumerate(zip(clauses, ordre), 1)
                    if j < taille_bloc and i not in retires]
    formules = dict(local_avant=locales, local_apres=residu_local,
                    global_avant=clauses, global_apres=residu)
    tables = {cle: [] for cle in formules}
    for bits in MOTS:
        hypothese = {abs(v): b == (v > 0) for v, b in zip(ports, bits)}
        local = bits[-1] or sum(bits[:3]) % 2 == 0
        entier = local and sum(bits) >= 3
        for cle, formule in formules.items():
            admis = sat(formule, hypothese)
            assert admis == (local if cle.startswith("local_") else entier)
            tables[cle].append(str(int(admis)))
    return dict(ports_signes=ports, tailles={k: len(f) for k, f in formules.items()},
                tables={k: "".join(v) for k, v in tables.items()})


def verifier_ajouts(bloc, ajouts, cas):
    if cas == "adverse_5":
        # Les quatre clauses sur noms frais ajoutent une extension uniforme p=q=1.
        # Seule la cinquième est une conséquence de la formule ainsi étendue.
        assert len(variables(GARDE) & variables(bloc)) == 0
        for p, q, a, b in MOTS:
            vals = dict(zip(range(72, 76), (p, q, a, b)))
            ok = all(any(vals[abs(v)] == (v > 0) for v in c) for c in GARDE)
            assert ok == ((p or a == b) and (q or a != b))
            if ok:
                assert p or q
        hypotheses = {abs(v): v < 0 for v in ajouts[-1]}
        assert not sat((*bloc, *GARDE), hypotheses)
        return dict(clauses_impliquees_verifiees=1, gardes_ajoutees=4, valuations_garde=16)
    for c in ajouts:
        assert not sat(bloc, {abs(v): v < 0 for v in c})
    return dict(clauses_impliquees_verifiees=len(ajouts), gardes_ajoutees=0)


def controle_signe(bloc):
    """Une extension globale peut satisfaire deux clauses que H ne peut couvrir."""
    contraires = ((-1, 7, 11), (-1, 7, -11))
    brutes = (*bloc, *contraires)
    assert sat(brutes, {}) and certifier(brutes, H) is None
    assert [tuple(v for v in c if abs(v) in H) for c in contraires] == [(11,), (-11,)]
    assert all(not sat(bloc, {abs(v): v < 0 for v in c}) for c in contraires)
    return dict(clauses=contraires, restrictions=[[11], [-11]], bloc_satisfiable=True,
                autarcie_sur_H=False)


def campagne(ecrire):
    source = tuple(lire_dimacs(SOURCE))
    assert len(source) == 1592 and max(variables(source)) == 71
    outils = ("CYC-0025/propagation.py", "CYC-0025/minimales.py", "CYC-0021/incidence.py",
              "CYC-0019/reduction.py", "CYC-0004/encodage_hwb.py")
    versions = {outil: sha256((ICI.parent / outil).read_bytes()).hexdigest() for outil in outils}
    bilan = dict(source=SOURCE.name, sha256_source=sha256(SOURCE.read_bytes()).hexdigest(),
                 versions_code_sha256=versions,
                 graines=GRAINES, ordre_mots=["".join(str(int(b)) for b in mot) for mot in MOTS],
                 oracle_sat="CYC-0004/encodage_hwb.py:sat", controle_signe=controle_signe(source[:BLOC]),
                 procedures=["premier_tour", "saturation_gelee", "minimales"], cas={})
    for cas, ajouts in familles().items():
        debut = perf_counter()
        originales = source[:BLOC] + ajouts + source[BLOC:]
        taille = BLOC + len(ajouts)
        assert all(len(c) == len(set(map(abs, c))) == 3 for c in originales)
        if cas in FICHIERS:
            fichier = ICI / FICHIERS[cas]
            contenu = encoder(originales)
            if ecrire:
                fichier.write_bytes(contenu)
            assert fichier.read_bytes() == contenu
            assert tuple(lire_dimacs(fichier)) == originales
        rapport = dict(ajouts=len(ajouts), supports_ajoutes=len({frozenset(map(abs, c)) for c in ajouts}),
                       **verifier_ajouts(source[:BLOC], ajouts, cas), presentations=[])
        reference = {}
        for graine in GRAINES:
            clauses, image, ordre = presenter(originales, graine)
            # Les trois détecteurs ne reçoivent que les clauses entières.
            resultats = dict(premier_tour=analyser(clauses, premier_tour=True),
                             saturation_gelee=analyser(clauses),
                             minimales=analyser_minimales(clauses))
            domaine = tuple(sorted(abs(image[v]) for v in H))
            fourni = certifier(clauses, domaine)
            assert fourni is not None and fourni.domaine == domaine
            indices = certificat_brut(clauses, fourni)
            indices_historiques = {ordre[i - 1] + 1 for i in indices}
            attendus = set(range(47, BLOC + 1))
            attendus.update(BLOC + i for i, c in enumerate(ajouts, 1)
                            if any(abs(v) in H for v in c))
            assert indices_historiques == attendus
            inverse = {abs(w): v if w > 0 else -v for v, w in image.items()}
            modes = {}
            for mode, resultat in resultats.items():
                modes[mode] = verifier_methodes(clauses, image, mode, resultat, fourni, cas)
                invariant = signature(resultat, inverse)
                if graine is None:
                    reference[mode] = invariant
                else:
                    assert invariant == reference[mode]
            rapport["presentations"].append(dict(
                graine=graine, clauses=len(clauses), variables=len(image),
                sha256_dimacs=sha256(encoder(clauses)).hexdigest(), methodes=modes,
                domaine_fourni=dict(domaine=domaine, vrais=fourni.vrais,
                                    indices_bruts_base_un=indices, retraits=len(indices)),
                **projections(clauses, ordre, image, taille, indices)))
        bilan["cas"][cas] = rapport
        print(f"{cas} — {perf_counter()-debut:.3f} s", file=sys.stderr, flush=True)
    return bilan


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="écrire les deux DIMACS et campagne.json")
    args = parser.parse_args()
    print(sys.version, file=sys.stderr)
    mesure = campagne(args.ecrire)
    contenu = (json.dumps(mesure, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
    sortie = ICI / "campagne.json"
    if args.ecrire:
        sortie.write_bytes(contenu)
    else:
        assert sortie.read_bytes() == contenu, "campagne.json diffère du rejeu"
    print(f"{sha256(contenu).hexdigest()}  {sortie.name}")
