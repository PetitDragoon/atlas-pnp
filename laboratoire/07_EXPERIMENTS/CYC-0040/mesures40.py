"""Campagne reproductible de substitutions, coûts symboliques et temps CPU séparés."""
import argparse
from hashlib import sha256
from itertools import accumulate, product
import json
from operator import xor
from pathlib import Path
from random import Random
from statistics import median
from tempfile import TemporaryDirectory
from time import process_time_ns

from partage import decider, decouvrir, lire_dimacs, projection, remplacer
from instances40 import anneau, chemin, dimacs, presenter

ICI = Path(__file__).resolve().parent
GRAINES = (None, 40017)
LIAISONS = ((), (1,), (2,), (1, 2))


def acquisition(fichier, source, graine):
    brutes, publics, etats, indices = source
    presentees, image, ordre = presenter(brutes, graine)
    octets = dimacs(presentees)
    fichier.write_bytes(octets)
    clauses = tuple(lire_dimacs(fichier))
    assert clauses == presentees
    ports = (tuple(image[p] for p in publics) if graine is None
             else tuple(-abs(image[p]) for p in reversed(publics)))
    d = decouvrir(clauses, ports)
    return d, ports, image, ordre, sha256(octets).hexdigest()


def controler_bloc(d, ordre, source, image, sites, redondant=None):
    _, publics, etats, indices = source
    attendus = set(indices)
    bloc, = d.blocs
    assert {ordre[i] for i in bloc.indices} == attendus
    noms = {abs(image[etats[j - 1]]) for j in sites}
    frontiere = noms.copy()
    if redondant is not None:
        frontiere.add(abs(image[etats[redondant - 1]]))
    assert set(bloc.etats) == frontiere
    assert set(bloc.interieurs) == {
        abs(l) for i in bloc.indices for l in d.clauses[i]
    } - frontiere - {abs(image[p]) for p in publics}
    r = projection(d, 0)
    assert r.etats_essentiels == noms
    return bloc, r


def bilan_bloc(d, bloc, r):
    return dict(occurrences=len(d.clauses), litteraux=sum(map(len, d.clauses)),
                ancres=len(d.ancres), occurrences_bloc=len(bloc.indices),
                interieurs=len(bloc.interieurs), etats_incidents=len(bloc.etats),
                etats_essentiels=len(r.etats_essentiels), gardes=int(bloc.garde is not None),
                clauses_par_tranche=r.tailles_tranches, clauses_relation=len(r.relation),
                paires_resolution=r.paires_resolution, appels_influence=r.appels_influence,
                lignes_etats_par_mot=2 ** len(bloc.etats))


def oracle_logique(famille, mot, sites, fixes):
    if famille == "chemin":
        u, *xs = mot
        if not (xs[-2] or xs[-1]):
            return False
        cibles = {j: u for j in sites}
    else:
        xs = mot
        if sum(xs) % 2 or not (xs[0] or xs[1] == xs[2]):
            return False
        cibles = {j: xs[j] for j in sites}  # Dans ce banc j=1,2 et a_j=x_(j+1).
    for depart in (0, 1):
        etats = tuple(accumulate(xs, xor, initial=depart))
        if (all(etats[j - 1] == bit for j, bit in cibles.items())
                and all(etats[j - 1] == bit for j, bit in fixes.items())):
            return True
    return False


def mots_publics(n):
    if n <= 8:
        return list(product((0, 1), repeat=n))
    rng = Random(40019)
    valeurs = {i << (n - 4) for i in range(16)}
    while len(valeurs) < 64:
        valeurs.add(rng.randrange(1 << n))
    return [tuple(map(int, format(v, f"0{n}b"))) for v in sorted(valeurs)]


def verifier_fibres(famille, d, source, image, sites, observes, residu, table=False):
    _, publics, etats, _ = source
    bord = tuple(image[p] for p in publics) + tuple(image[etats[j - 1]] for j in observes)
    verdicts, lignes = [], []
    for mot in mots_publics(len(publics)):
        ligne = []
        for bits in product((0, 1), repeat=len(observes)):
            attendu = oracle_logique(famille, mot, sites, dict(zip(observes, bits)))
            brut = decider(d.clauses, bord, mot + bits).oui
            apres = decider(residu, bord, mot + bits).oui
            assert brut == apres == attendu, (famille, sites, mot, bits, brut, apres, attendu)
            ligne.append(int(brut))
        verdicts.extend(ligne)
        lignes.append("".join(map(str, ligne)))
    bilan = dict(sites_observes=observes, oui=sum(verdicts), non=verdicts.count(0),
                 publics_oui=sum("1" in ligne for ligne in lignes),
                 publics_non=sum("1" not in ligne for ligne in lignes),
                 sha256_verdicts=sha256(bytes(verdicts)).hexdigest())
    if table:
        # Mot public en ordre lexicographique ; colonnes 00, 01, 10, 11 sur y1,y2.
        bilan["fibres_y1_y2"] = lignes
    return bilan


def substitutions(fichier):
    lignes = []
    for famille, taille, k in (("chemin", 3, None), ("anneau", 4, 3), ("anneau", 12, 289)):
        for sites in LIAISONS:
            source = chemin(taille, sites) if k is None else anneau(taille, k, sites)
            for graine in GRAINES:
                d, _, image, ordre, empreinte = acquisition(fichier, source, graine)
                bloc, r = controler_bloc(d, ordre, source, image, sites)
                if famille == "chemin" and sites == (1, 2) and graine is None:
                    assert fichier.read_bytes() == (ICI / "chemin-deux-liaisons.cnf").read_bytes()
                if k == 289:
                    assert len(d.clauses) == 919 + 2 * len(sites)
                    if not sites and graine is None:
                        ref = ICI.parent / "CYC-0036" / "cycle-12-deux-egalites.cnf"
                        assert fichier.read_bytes() == ref.read_bytes()
                residu = remplacer(d, 0)
                conditionnels = verifier_fibres(famille, d, source, image, sites, sites, residu)
                controle = dict(famille=famille, taille=taille, k=k, sites=sites, graine=graine,
                                sha256_dimacs=empreinte, **bilan_bloc(d, bloc, r),
                                occurrences_apres=len(residu), conditionnels=conditionnels)
                if famille == "chemin":
                    controle["observable_commun"] = verifier_fibres(
                        famille, d, source, image, sites, (1, 2), residu, table=True)
                lignes.append(controle)
    return lignes


def chronometrer(fichier, ports, d, repetitions):
    fonctions = (
        ("decouverte_depuis_dimacs_ns", lambda: decouvrir(lire_dimacs(fichier), ports)),
        ("projection_bloc_deja_localise_ns", lambda: projection(d, 0)),
    )
    references = [calcul() for _, calcul in fonctions]
    assert references[0] == d
    passages = {nom: [] for nom, _ in fonctions}
    for i in range(repetitions):
        for j in (range(2) if i % 2 == 0 else (1, 0)):
            nom, calcul = fonctions[j]
            debut = process_time_ns()
            resultat = calcul()
            duree = process_time_ns() - debut
            assert resultat == references[j]
            passages[nom].append(duree)
    return dict(passages=passages, medianes={nom: median(v) for nom, v in passages.items()})


def echelles(fichier, repetitions):
    croissance, chronos = [], []
    for m in (3, 8, 16, 32, 64):
        for s in sorted({0, 1, 2, m // 2, m}):
            sites = tuple(range(1, s + 1))
            source = chemin(m, sites)
            d, ports, image, ordre, empreinte = acquisition(fichier, source, None)
            bloc, r = controler_bloc(d, ordre, source, image, sites)
            assert len(r.relation) == s * (s + 1)
            assert r.paires_resolution == (s + 1) ** 2
            # Contre-représentation linéaire directe de la même relation d’égalité.
            assert len(bloc.ports) == 1
            croissance.append(dict(m=m, s=s, sha256_dimacs=empreinte,
                                   clauses_etoile_equivalente=2 * s, **bilan_bloc(d, bloc, r)))
            if repetitions:
                chronos.append(dict(famille="chemin", m=m, s=s, sha256_dimacs=empreinte,
                                    **chronometrer(fichier, ports, d, repetitions)))
    if repetitions:
        for sites in LIAISONS:
            d, ports, _, _, empreinte = acquisition(fichier, anneau(12, 289, sites), None)
            chronos.append(dict(famille="anneau", n=12, k=289, sites=sites, sha256_dimacs=empreinte,
                                **chronometrer(fichier, ports, d, repetitions)))
    return croissance, chronos


def limites(fichier):
    resultats = []
    for graine in GRAINES:
        for sites in ((), (1,)):
            source = chemin(3, sites, redondant=2)
            d, _, image, ordre, _ = acquisition(fichier, source, graine)
            bloc, r = controler_bloc(d, ordre, source, image, sites, redondant=2)
            semantique = verifier_fibres("chemin", d, source, image, sites,
                                        tuple(sorted((*sites, 2))), remplacer(d, 0))
            resultats.append(dict(cas="incidence_sans_influence", sites=sites, graine=graine,
                                  **bilan_bloc(d, bloc, r), conditionnels=semantique))
        # L’automorphisme échange les deux appareils avec leurs chemins, en fixant les ports.
        f, p, etats, idx = chemin(3, (1, 2))
        maximum = max(abs(l) for c in f for l in c)
        copie = tuple(tuple(l if abs(l) in p else l + (maximum if l > 0 else -maximum)
                            for l in c) for c in f)
        d, _, _, ordre, _ = acquisition(fichier, (f + copie, p, (), ()), graine)
        trouves = {frozenset(ordre[i] for i in b.indices) for b in d.blocs}
        assert trouves == {frozenset(idx), frozenset(len(f) + i for i in idx)}
        resultats.append(dict(cas="deux_copies_echangeables", graine=graine, candidats=len(trouves),
                              tailles_blocs=sorted(map(len, trouves))))
        # La première transition perd sa quatrième occurrence ; le résidu change de composante.
        source = (f[1:], p, etats, tuple(i - 1 for i in idx))
        d, _, _, ordre, _ = acquisition(fichier, source, graine)
        candidat, = d.blocs
        obtenus = {ordre[i] for i in candidat.indices}
        assert obtenus == set(source[-1]) | {0, 1, 2}
        resultats.append(dict(cas="quartet_incomplet", graine=graine,
                              attendues=len(idx), proposees=len(obtenus), ancres=len(d.ancres)))
    return resultats


def serialiser(valeur):
    return json.dumps(valeur, ensure_ascii=False, indent=2) + "\n"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ecrire", action="store_true", help="mettre à jour coûts et contrôles")
    p.add_argument("--chronos", action="store_true", help="mesurer et archiver les temps CPU")
    p.add_argument("--repetitions", type=int, default=4)
    args = p.parse_args()
    if args.repetitions < 2 or args.repetitions % 2:
        p.error("Choisir un nombre pair de répétitions, au moins deux.")
    with TemporaryDirectory() as rep:
        fichier = Path(rep) / "presentation.cnf"
        controles = substitutions(fichier)
        croissance, chronos = echelles(fichier, args.repetitions if args.chronos else 0)
        ruptures = limites(fichier)
    rapport = dict(controles=controles, croissance=croissance, limites=ruptures)
    couts = ICI / "couts.json"
    if args.ecrire:
        couts.write_text(serialiser(rapport), encoding="utf-8")
    assert couts.read_text(encoding="utf-8") == serialiser(rapport)
    if args.chronos:
        temps = dict(horloge="process_time_ns", repetitions=args.repetitions,
                     ordre="phases alternées, références et contrôles hors chronométrage", mesures=chronos)
        (ICI / "chronos.json").write_text(serialiser(temps), encoding="utf-8")
    print(f"{len(controles)} substitutions, {len(croissance)} tailles, {len(ruptures)} limites.")


if __name__ == "__main__":
    main()
