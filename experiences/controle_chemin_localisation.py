"""Comparer les deux diagnostics DIMACS de la fiche 47 avec et sans chemin disjoint."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from essai_localisation_parite import lire_dimacs


ICI = Path(__file__).resolve().parent
RESULTATS = ICI.parent / "laboratoire" / "07_EXPERIMENTS" / "RESULTS"
TEMOIN = RESULTATS / "compteur-recable-graine-0.cnf"


def ajouter_chemin(destination: Path, longueur: int) -> None:
    clauses = lire_dimacs(TEMOIN)
    premier = max(abs(lit) for clause in clauses for lit in clause) + 1
    clauses.extend((y, y + 1) for y in range(premier, premier + longueur))
    with destination.open("w", encoding="utf-8") as fichier:
        fichier.write(f"p cnf {premier + longueur} {len(clauses)}\n")
        for clause in clauses:
            fichier.write(" ".join(map(str, (*clause, 0))) + "\n")


def diagnostic(commande: str, formule: Path) -> dict:
    resultat = subprocess.run(
        [sys.executable, "-B", str(ICI / commande), "--cnf", str(formule)],
        check=True, stdout=subprocess.PIPE, text=True,
    )
    return json.loads(resultat.stdout)


def main() -> None:
    archive = RESULTATS / "localisation-parite-temoin.json"
    quatre_ports = json.loads(archive.read_text(encoding="utf-8"))
    attendus = {
        "essai_localisation_parite.py": quatre_ports,
        "localiser_parite_avec_derivation.py": {
            "blocs_isoles": quatre_ports["blocs"],
            "blocs_avec_derivation": [],
        },
    }
    with TemporaryDirectory() as dossier:
        augmente = Path(dossier) / "graine-0-avec-chemin.cnf"
        ajouter_chemin(augmente, 1200)
        for commande, attendu in attendus.items():
            for formule in (TEMOIN, augmente):
                obtenu = diagnostic(commande, formule)
                assert obtenu == attendu, (commande, formule.name, obtenu, attendu)
            print(f"{commande} : diagnostic archivé retrouvé avec et sans le chemin.")


if __name__ == "__main__":
    main()
