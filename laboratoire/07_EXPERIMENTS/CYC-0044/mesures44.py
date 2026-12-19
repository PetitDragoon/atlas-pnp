"""Comparer les trois décisions, depuis les mêmes octets, sous tous les mots annoncés."""
import argparse
from dataclasses import asdict
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns
from unittest.mock import patch

import assemblage
from assemblage import VOIES, preparer, repondre
from instances44 import cercle, chemin, dimacs, presenter

ICI = Path(__file__).resolve().parent
GRAINE = 44017
TAILLES = ((3, 1), (4, 1), (6, 1), (3, 7), (4, 9), (6, 13))


def empreinte(contenu):
    return sha256(contenu).hexdigest()


def presentation(dossier, nom, source, ports, graine):
    clauses, image, _ = presenter(source, graine)
    octets = dimacs(clauses)
    if graine is None and nom == "chemin-40":
        fichier = ICI.parent / "CYC-0040" / "chemin-deux-liaisons.cnf"
    elif graine is None and nom == "cercle-r6-d13":
        fichier = ICI / "cercle-r6-d13.cnf"
    else:
        fichier = dossier / f"{nom}-{graine}.cnf"
        fichier.write_bytes(octets)
    assert fichier.read_bytes() == octets
    # Un bit désigne toujours la vérité du littéral public transporté, y compris négatif.
    publics = tuple(image[p] for p in ports)
    return fichier, publics, empreinte(octets)


def preparer_lots(nom, arite, d):
    mots = tuple(product((0, 1), repeat=arite))
    if nom == "chemin-40":
        # Les deux premiers états sont reliés à u, donc x1=0. La clause x2 OU x3 demeure.
        attendus = bytes(not m[1] and (m[2] or m[3]) for m in mots)
        oui, non = (0, 0, 0, 1), (0, 1, 0, 1)
    else:
        # Oracle du banc : dérouler les transitions depuis zéro et vérifier le retour.
        # Chaque période contient tous les bits du mot dans l'ordre du générateur.
        reponses = []
        for mot in mots:
            etat = 0
            for _ in range(d):
                for bit in mot:
                    etat ^= bit
            reponses.append(etat == 0)
        attendus = bytes(reponses)
        oui, non = mots[0], (1,) + (0,) * (arite - 1)
    assert attendus[mots.index(oui)] == 1 and attendus[mots.index(non)] == 0
    return {"oui": ((oui,), bytes([1])), "non": ((non,), bytes([0])), "lot": (mots, attendus)}


def valider(obtenus, attendus):
    if obtenus != attendus:
        indice = next(i for i, (a, b) in enumerate(zip(obtenus, attendus)) if a != b)
        raise AssertionError(f"Désaccord sur le mot d’indice {indice}.")
    return empreinte(obtenus)


def compteurs_2sat(plan, ports, mot, voie):
    origine = assemblage.decider
    trace = []

    def observer(*args):
        resultat = origine(*args)
        mesures = asdict(resultat)
        mesures.pop("vrais_prives")
        trace.append(mesures)
        return resultat

    # Observer le solveur réellement appelé ; ce passage est extérieur aux chronos.
    with patch.object(assemblage, "decider", observer):
        obtenu = repondre(plan, ports, mot, voie)
    assert len(trace) == 1 and trace[0]["oui"] == obtenu
    return trace[0]


def controles(fichier, ports, lots):
    mots, attendus = lots["lot"]
    plans = {v: preparer(fichier, ports, v) for v in VOIES}
    empreintes = {}
    for voie, plan in plans.items():
        obtenus = bytes(repondre(plan, ports, m, voie) for m in mots)
        empreintes[voie] = valider(obtenus, attendus)
    brut, interfaces, compilee = (plans[v] for v in VOIES)
    compteurs = {}
    for nature in ("oui", "non"):
        mot = lots[nature][0][0]
        compteurs[nature] = {v: compteurs_2sat(plans[v], ports, mot, v)
                             for v in ("direct", "interfaces")}
    return dict(octets=fichier.stat().st_size, occurrences=len(brut),
                litteraux=sum(map(len, brut)), coeurs=interfaces.coeurs,
                blocs_residuels=interfaces.blocs_residuels,
                equations_interface=len(interfaces.equations),
                clauses_interface=len(interfaces.clauses), aretes=compilee.aretes,
                circuits=compilee.circuits, visites_aretes_circuits=compilee.aretes_parcourues_aux_circuits,
                clauses_publiques_compilees=len(compilee.publiques),
                longueurs_tests_compiles=sorted(len(noms) for noms, _ in compilee.tests),
                mots_distincts=len(mots), oui=sum(attendus), non=len(mots)-sum(attendus),
                mot_oui=lots["oui"][0][0], mot_non=lots["non"][0][0],
                sha256_verdicts=empreintes, compteurs_2sat=compteurs)


def passage(fichier, ports, mots, voie):
    debut = perf_counter_ns()
    plan = preparer(fichier, ports, voie)
    prepare = perf_counter_ns()
    verdicts = bytes(repondre(plan, ports, mot, voie) for mot in mots)
    fin = perf_counter_ns()
    return verdicts, dict(lecture_preparation_ns=prepare-debut,
                          decisions_ns=fin-prepare, total_ns=fin-debut)


def chronometrer(fichier, ports, lots):
    scenarios = {}
    for nature, (mots, attendus) in lots.items():
        bruts = {v: [] for v in VOIES}
        repetitions = 3 if nature == "lot" else 6
        for i in range(repetitions):
            ordre = VOIES[i % 3:] + VOIES[:i % 3]
            for voie in ordre:
                obtenus, mesures = passage(fichier, ports, mots, voie)
                assert valider(obtenus, attendus) == empreinte(attendus)
                bruts[voie].append(mesures)
        stats = {}
        for voie, passages in bruts.items():
            stats[voie] = {cle: median(m[cle] for m in passages) for cle in passages[0]}
            stats[voie]["min_total_ns"] = min(m["total_ns"] for m in passages)
            stats[voie]["max_total_ns"] = max(m["total_ns"] for m in passages)
        scenarios[nature] = dict(mots=len(mots), sha256_verdicts=empreinte(attendus),
                                 passages=bruts, medianes_et_etendue=stats)
    return scenarios


def serialiser(donnees):
    return json.dumps(donnees, ensure_ascii=False, indent=2) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="archiver les contrôles déterministes")
    parser.add_argument("--chronos", action="store_true", help="chronométrer les présentations originales")
    args = parser.parse_args()
    controles_cas, temps = [], []
    historique, p, _, _ = chemin(3, (1, 2))
    instances = [("chemin-40", None, None, historique, p)]
    instances.extend((f"cercle-r{r}-d{d}", r, d, *cercle(r, d)) for r, d in TAILLES)
    with TemporaryDirectory() as tmp:
        dossier = Path(tmp)
        for nom, r, d, clauses, ports in instances:
            lots = preparer_lots(nom, len(ports), d)
            for graine in (None, GRAINE):
                fichier, publics, identifiant = presentation(dossier, nom, clauses, ports, graine)
                entree = dict(cas=nom, r=r, d=d, graine=graine, ports=publics, sha256_dimacs=identifiant)
                controles_cas.append(dict(**entree, **controles(fichier, publics, lots)))
                if args.chronos and graine is None:
                    temps.append(dict(**entree, scenarios=chronometrer(fichier, publics, lots)))
            print(f"{nom} : {len(lots['lot'][0])} mots, deux présentations vérifiées.", flush=True)
    rapport = serialiser(dict(presentations=controles_cas))
    fichier_couts = ICI / "couts.json"
    if args.ecrire:
        fichier_couts.write_text(rapport, encoding="utf-8")
    assert fichier_couts.read_text(encoding="utf-8") == rapport
    if args.chronos:
        protocole = dict(horloge="perf_counter_ns (temps écoulé local)", python=platform.python_version(),
                         machine=platform.machine(), systeme=platform.system(),
                         ordre="Rotation directe, interfaces, compilée ; départ décalé à chaque répétition.",
                         perimetre="Lecture du DIMACS et préparation neuves par passage, puis toutes les "
                                   "décisions. Génération des mots et contrôle exact des verdicts hors mesure.",
                         cache="Fichiers locaux déjà lus ; aucun cache de plans ou de verdicts entre passages.",
                         mesures=temps)
        (ICI / "chronos.json").write_text(serialiser(protocole), encoding="utf-8")


if __name__ == "__main__":
    main()
