"""Chronométrer trois fois chaque voie sur tous les mots du même DIMACS à douze ports."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
from platform import machine, python_version, system
from tempfile import TemporaryDirectory
from time import perf_counter_ns, process_time_ns

from comparaison import VOIES, preparer
from comptage import lire_dimacs
from cycle_xor import construire, dimacs
from decision import decider

ICI = Path(__file__).resolve().parent


def horloges():
    return perf_counter_ns(), process_time_ns()


def passage(fichier, ports, mots, voie):
    depart, dep_cpu = horloges()
    clauses = tuple(lire_dimacs(fichier))
    residu, _ = preparer(clauses, ports, voie)
    pret, pret_cpu = horloges()
    reponses = bytearray()
    visites = 0
    for mot in mots:
        res = decider(residu, ports, mot)
        reponses.append(int(res.oui))
        visites += res.visites_aller + res.visites_retour
    fin, fin_cpu = horloges()
    assert reponses == bytes(sum(mot) % 2 == 0 for mot in mots)
    return dict(voie=voie, oui=sum(reponses), non=len(reponses)-sum(reponses), visites=visites,
                sha256_reponses=sha256(reponses).hexdigest(),
                preparation_ns=pret-depart, decisions_ns=fin-pret, total_ns=fin-depart,
                preparation_cpu_ns=pret_cpu-dep_cpu, decisions_cpu_ns=fin_cpu-pret_cpu,
                total_cpu_ns=fin_cpu-dep_cpu)


def mesurer():
    n = 12
    k = 2 * n * n + 1
    f, ports, _ = construire(n, k)
    brutes = dimacs(f)
    mots = tuple(product((0, 1), repeat=n))
    passages = []
    with TemporaryDirectory() as tmp:
        fichier = Path(tmp) / "commun.cnf"
        fichier.write_bytes(brutes)
        for rang in range(3):
            for voie in VOIES[rang:] + VOIES[:rang]:
                mesure = passage(fichier, ports, mots, voie)
                mesure["rotation"] = rang
                passages.append(mesure)
                print(voie, rang, "total CPU s", round(mesure["total_cpu_ns"] / 1e9, 3), flush=True)
    return dict(n=n, k=k, mots=len(mots), sha256_dimacs=sha256(brutes).hexdigest(),
                plateforme=[system(), machine(), python_version()], passages=passages)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true")
    args = parser.parse_args()
    actuel = mesurer()
    archive = ICI / "amortissement.json"
    if args.ecrire:
        archive.write_text(json.dumps(actuel, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    else:
        ancien = json.loads(archive.read_text(encoding="utf-8"))
        assert ancien["sha256_dimacs"] == actuel["sha256_dimacs"]
        assert len(ancien["passages"]) == len(actuel["passages"])
        for a, b in zip(ancien["passages"], actuel["passages"]):
            for champ in ("voie", "rotation", "oui", "non", "visites", "sha256_reponses"):
                assert a[champ] == b[champ]
