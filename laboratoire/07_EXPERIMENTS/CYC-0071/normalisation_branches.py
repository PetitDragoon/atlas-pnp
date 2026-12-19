"""Rejouer la réfutation de la CNF pour chaque plus grand bit différent de P."""

import argparse
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from normalisation import ICI, RACINE, REFERENCE, catalogue, ecrire_cnf


def verifier_branche(e, corps, nombre, temp, solveur, controleur):
    unites = []
    for j in range(255, e - 1, -1):
        valeur = ((REFERENCE >> j) & 1) ^ int(j == e)
        unites.append(f"{j + 1 if valeur else -j - 1} 0\n")
    cnf = temp / "branche.cnf"
    trace = temp / "branche.lrat"
    with cnf.open("wb") as fichier:
        fichier.write(f"p cnf 256 {nombre + len(unites)}\n".encode("ascii"))
        fichier.write(corps)
        fichier.write("".join(unites).encode("ascii"))

    # La sortie standard inclut la ligne de verdict dans le comptage des octets.
    with trace.open("wb") as fichier:
        verdict = subprocess.run(
            [solveur, "-q", "--lrat", "--no-binary", cnf, "-"], stdout=fichier
        )
    if verdict.returncode != 20:
        raise RuntimeError(f"Branche {e}, code CaDiCaL inattendu {verdict.returncode}")
    resultat = subprocess.run([controleur, cnf, trace], check=True, capture_output=True)
    ajouts = int(resultat.stdout.split()[0])
    suppressions = 0
    with trace.open("rb") as fichier:
        for ligne in fichier:
            parties = ligne.split(maxsplit=2)
            if len(parties) == 3 and parties[1] == b"d":
                suppressions += len(parties[2].split()) - 1
    return ajouts, suppressions, trace.stat().st_size


def rejouer(indices):
    lignes = (ICI / "normalisation-branches.txt").read_text(encoding="ascii").splitlines()
    releve = [tuple(map(int, ligne.split())) for ligne in lignes]
    assert len(releve) == 256 and all(ligne[0] == e for e, ligne in enumerate(releve))
    solveur = RACINE / ".outils/lean-4.24.0-darwin_aarch64/bin/cadical"
    with TemporaryDirectory() as dossier:
        temp = Path(dossier)
        base = temp / "base.cnf"
        ecrire_cnf(catalogue(), base)
        entete, corps = base.read_bytes().split(b"\n", 1)
        nombre = int(entete.split()[-1])
        controleur = temp / "verifier-rup"
        subprocess.run(["c++", "-std=c++17", "-O2", ICI / "verifier_rup.cpp",
                        "-o", controleur], check=True)
        for e in indices:
            comptes = verifier_branche(e, corps, nombre, temp, solveur, controleur)
            if (e, *comptes) != releve[e]:
                raise RuntimeError(f"Branche {e} réfutée, compteurs différents du relevé {comptes}")
            print(e, *comptes, flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Le contrôle des règles demande une exécution sans -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("indices", nargs="*", type=int,
                        help="indices de 0 à 255 ; sans argument, traiter toutes les branches")
    args = parser.parse_args()
    if any(e < 0 or e > 255 for e in args.indices):
        parser.error("Les indices doivent être compris entre 0 et 255.")
    rejouer(args.indices or range(256))
