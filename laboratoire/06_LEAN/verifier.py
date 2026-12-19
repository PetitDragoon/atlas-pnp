"""Rejoue le théorème, son énoncé indépendant et un témoin négatif."""

import hashlib
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory


PROJET = Path(__file__).resolve().parent
OUTILS = PROJET.parents[1] / ".outils" / "lean-4.24.0-darwin_aarch64" / "bin"
VERSION = (PROJET / "lean-toolchain").read_text().strip().split(":v")[1]
AXIOMES_USUELS = {"propext", "Classical.choice", "Quot.sound"}


def executer(args, environnement, echec_permis=False):
    resultat = subprocess.run(
        args, cwd=PROJET, env=environnement, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False,
    )
    if not echec_permis and resultat.returncode:
        raise RuntimeError(resultat.stdout or f"Échec de {args[0]}")
    return resultat


def verifier():
    env = os.environ.copy()
    if "PNP_LEAN_BIN" in env:
        outils = Path(env["PNP_LEAN_BIN"]).resolve()
    elif (OUTILS / "lean").is_file():
        outils = OUTILS
    elif chemin := shutil.which("lean"):
        outils = Path(chemin).parent
    else:
        raise RuntimeError(f"Lean {VERSION} est requis. Préciser son dossier bin avec PNP_LEAN_BIN.")
    env["PATH"] = os.pathsep.join((str(outils), env.get("PATH", "")))
    lean, lake = str(outils / "lean"), str(outils / "lake")
    version = executer([lean, "--version"], env).stdout.strip()
    if not re.search(rf"version {re.escape(VERSION)}(?=[, )])", version):
        raise RuntimeError(f"Version attendue {VERSION}. Version trouvée : {version}")
    print(version)
    executer([lake, "build"], env)
    # Recompiler aussi la source, même lorsqu'un build Lake est déjà en cache.
    executer([lean, "-DwarningAsError=true", "Labo.lean"], env)
    audit = executer([lake, "env", "lean", "-DwarningAsError=true", "Controle.lean"], env).stdout
    liste = re.search(r"'Labo\.inclusionExclusion' depends on axioms:\s*\[([^\]]*)\]", audit)
    if liste:
        axiomes = {s.strip() for s in liste.group(1).split(",") if s.strip()}
    elif "'Labo.inclusionExclusion' does not depend on any axioms" in audit:
        axiomes = set()
    else:
        raise RuntimeError(f"Lecture des axiomes impossible : {audit}")
    if extras := axiomes - AXIOMES_USUELS:
        raise RuntimeError(f"Axiomes hors périmètre : {sorted(extras)}")
    print(audit.strip())

    with TemporaryDirectory() as temporaire:
        temoin = Path(temporaire) / "Temoin.lean"
        source = """import Labo

def p (_ : Nat) : Prop := True
instance : DecidablePred p := fun _ => isTrue True.intro

example : Labo.compte p [0, 0] + Labo.compte p [0, 0] =
    Labo.compte (fun a => p a ∨ p a) [0, 0] + Labo.compte (fun a => p a ∧ p a) [0, 0] := by decide
"""
        temoin.write_text(source)
        executer([lake, "env", "lean", str(temoin)], env)
        omise = " + Labo.compte (fun a => p a ∧ p a) [0, 0]"
        temoin.write_text(source.replace(omise, ""))
        resultat = executer([lake, "env", "lean", str(temoin)], env, echec_permis=True)
        if resultat.returncode == 0 or "is false" not in resultat.stdout or "decide" not in resultat.stdout:
            raise RuntimeError(f"Le contrôle négatif n’a pas produit le rejet attendu : {resultat.stdout}")
    empreinte = hashlib.sha256((PROJET / "Labo.lean").read_bytes()).hexdigest()
    print(f"Énoncé cible contrôlé. Exemple valide accepté. Intersection omise : rejet confirmé.")
    print(f"SHA-256 de Labo.lean : {empreinte}")


if __name__ == "__main__":
    try:
        verifier()
    except (OSError, RuntimeError) as erreur:
        sys.exit(str(erreur))
