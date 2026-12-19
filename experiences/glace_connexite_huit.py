"""Rejoue la couverture partielle de la fibre de période quatre (CYC-0056)."""

import json
import re
import subprocess
import sys
import tempfile
from math import prod
from pathlib import Path

from essai_glace import verifier_orientation
from glace_cycles_reference import retourner
from reseau_glace import reseau


DOSSIER = Path(__file__).resolve().parents[1] / "laboratoire/07_EXPERIMENTS/CYC-0056"


def recouper():
    from importlib.util import module_from_spec, spec_from_file_location

    spec = spec_from_file_location("defaut_cyc56", DOSSIER / "defaut.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    effectifs = []
    for lecture in (1, 0):
        intersection = 0
        for position in range(16):
            tailles = [
                sum(module.horizontal_classes(k, position, position, lecture if k == 0 else 1)[1])
                for k in range(4)
            ]
            intersection += prod(tailles)
        effectifs.append(intersection)
    return effectifs


def extraire(texte, motif):
    ligne = re.search(motif, texte, re.MULTILINE)
    if ligne is None:
        raise ValueError(f"Mesure absente de la sortie du vérificateur : {motif}")
    return int(ligne.group(1))


def temoin_mixte(aretes):
    cycles = [
        [4, 71, 68, 135, 132, 199, 196, 7],
        [8, 75, 72, 139, 136, 203, 200, 11],
        [18, 16, 83, 81, 70, 71, 4, 5],
    ]
    bits = [int(e % 4 in (0, 1)) for e in range(len(aretes))]
    for cycle in cycles:
        retourner(aretes, bits, cycle)
        verifier_orientation(128, aretes, {0: 1}, bits)
    masques = [sum(bits[64 * k + 4 * i + 3] << i for i in range(16)) for k in range(4)]
    assert masques == [6, 20, 6, 6]
    return {"chemin_depuis_P": cycles, "masques_verticaux": masques}


def verifier():
    _, aretes = reseau(4)
    entree = "".join(f"{a} {b}\n" for a, b in aretes)
    with tempfile.TemporaryDirectory() as dossier:
        executable = Path(dossier) / "colonnes"
        subprocess.run(["c++", "-O3", "-std=c++17", str(DOSSIER / "colonnes.cpp"),
                        "-o", str(executable)], check=True)
        colonnes = subprocess.run([str(executable)], input=entree, text=True,
                                  capture_output=True, check=True).stdout
    bandes = subprocess.run([sys.executable, "-B", str(DOSSIER / "defaut.py")],
                            text=True, capture_output=True, check=True).stdout
    uniformes = extraire(colonnes, r"^États uniformes : (\d+)$")
    restants = extraire(colonnes, r"^États uniformes restant hors certificat : (\d+)$")
    if restants:
        raise ValueError("Le certificat ne couvre pas toutes les colonnes uniformes.")
    secteurs = [extraire(bandes, rf"^lecture {lecture} orientations (\d+)$") for lecture in (1, 0)]
    recoupements = recouper()
    cycles = re.search(r"^Cycles cachés de longueurs 6 et 8 : (\d+) et (\d+)$", colonnes, re.MULTILINE)
    if cycles is None:
        raise ValueError("Le catalogue des cycles cachés est absent.")
    return {
        "periode": 4,
        "lecture": {"liaison": 0, "bit_A_vers_B": 1},
        "plafond": 8,
        "cycles_simples_caches": dict(zip(("6", "8"), map(int, cycles.groups()))),
        "orientations_a_colonnes_uniformes": uniformes,
        "orientations_par_poids": dict(zip(("1", "15"), secteurs)),
        "recoupements_avec_colonnes_uniformes": dict(zip(("1", "15"), recoupements)),
        "orientations_distinctes_de_l_union_relies_a_P": uniformes + sum(secteurs) - sum(recoupements),
        "etat_accessible_hors_union": temoin_mixte(aretes),
        "connexite_de_toute_la_fibre": "ouverte",
    }


if __name__ == "__main__":
    print(json.dumps(verifier(), ensure_ascii=False, indent=2))
