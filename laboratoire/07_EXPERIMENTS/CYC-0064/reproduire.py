"""Compile le certificat CYC-0064 et lui fournit les liaisons dans l’ordre étiqueté."""

import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile
from b_comptage import inventaire

DOSSIER = Path(__file__).resolve().parent
RACINE = DOSSIER.parents[2]
sys.path.insert(0, str(RACINE))
from experiences.reseau_glace import reseau

SHA_COLONNES = "0458128fb513d3770d4097b58b4295ba62895f3e50c970e2e2a3a0b02df105a9"


def verifier_comptes(sortie: str) -> None:
    """Rapproche, masque par masque, les quatre effectifs de couche avec les matrices de lignes."""
    attendus = {m: facteurs for m, facteurs, _ in inventaire()}
    for ligne in sortie.splitlines():
        if ligne.startswith("masque "):
            m, *facteurs = map(int, ligne.split()[1:])
            if tuple(facteurs) != attendus.pop(m):
                raise ValueError(f"Comptes de couches différents pour {m:04x}")
        else:
            print(ligne)
    if attendus:
        raise ValueError("Masques absents du quotient")
    print("Accord entre les deux dénombrements sur les 6 864 quadruplets de facteurs.")


def main() -> None:
    ancien = (DOSSIER.parent / "CYC-0056" / "colonnes.cpp").read_bytes()
    if hashlib.sha256(ancien).hexdigest() != SHA_COLONNES:
        raise ValueError("Empreinte du vérificateur de CYC-0056 différente de la version relue")
    # Conserver les définitions Graph, Partition, transfers et Components du certificat publié.
    noyau, separateur, _ = ancien.partition(b"\nstruct Stack {")
    if not separateur:
        raise ValueError("Fin des routines horizontales introuvable")
    _, aretes = reseau(4)
    entree = "".join(f"{a} {b}\n" for a, b in aretes)
    with tempfile.TemporaryDirectory() as temporaire:
        dossier = Path(temporaire)
        (dossier / "couches_cyc0056.hpp").write_bytes(noyau)
        programme = dossier / "profil"
        subprocess.run(
            ["c++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic", "-I", temporaire,
             str(DOSSIER / "profil.cpp"), "-o", str(programme)],
            check=True,
        )
        resultat = subprocess.run([str(programme), "--par-masque"], input=entree,
                                  text=True, check=True, stdout=subprocess.PIPE)
        verifier_comptes(resultat.stdout)


if __name__ == "__main__":
    main()
