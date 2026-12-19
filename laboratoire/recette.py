"""Rejouer la réception du laboratoire dans le projet présent."""

import json
from pathlib import Path
import subprocess
import sys


LABO = Path(__file__).resolve().parent


def python(script, *arguments):
    return subprocess.run([sys.executable, "-B", str(LABO / script), *arguments],
                          cwd=LABO, check=True, capture_output=True, text=True).stdout


def main():
    for dossier in (LABO, LABO.parent):
        subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", str(dossier),
                        "-p", "test_*.py"], cwd=LABO, check=True)
    for nom, resultat in (("recette_comptage", "recette_comptage"),
                          ("relecture_positions", "relecture_positions")):
        obtenu = json.loads(python(f"07_EXPERIMENTS/{nom}.py"))
        fichier = LABO / "07_EXPERIMENTS" / "RESULTS" / f"{resultat}.json"
        if obtenu != json.loads(fichier.read_text()):
            raise ValueError(f"Écart avec le résultat conservé dans {fichier.name}.")
        print(f"{nom} : résultat reproduit.", flush=True)
    print(python("06_LEAN/verifier.py").strip(), flush=True)
    print(python("07_EXPERIMENTS/benchmark/verifier.py").strip(), flush=True)
    print(python("affirmations.py", "verifier").strip(), flush=True)
    for cycle in ("CYC-0001", "CYC-0002"):
        print(python("labo.py", "verifier", cycle).strip(), flush=True)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as erreur:
        sys.exit(erreur.stderr or erreur.stdout or str(erreur))
