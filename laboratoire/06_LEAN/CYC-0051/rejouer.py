"""Recompile les sources du cycle dans un répertoire vide et écrit le reçu JSON sur stdout."""

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from time import monotonic

DOSSIER = Path(__file__).resolve().parent
LABORATOIRE = DOSSIER.parents[1]
sys.path.insert(0, str(LABORATOIRE))
import labo

FINAL = "Circle51.deuxMinima"
CIBLE_FIGEE = "f638626960d4688b14d071ac4bcbe8a7d35ffb3fa1053526242738d6333cce08"
DECLARATIONS = (
    FINAL, "Circle51.coeurs_partages", "Circle51.pivot_neutre",
    "Circle51.shared_lower", "Circle51.neutral_lower",
    "Circle51.Construction.shared_upper", "Circle51.Construction.neutral_upper",
    "Circle51.LocalG.axiom_mem", "Circle51.LocalG.closed",
    "Circle51.LocalG.empty_not_mem", "Circle51.LocalG.needs_four",
    "Circle51.free_quaternary", "Circle51.guard_covered",
)


def executable():
    if dossier := os.environ.get("PNP_LEAN_BIN"):
        return str((Path(dossier) / "lean").resolve())
    local = LABORATOIRE.parent / ".outils" / "lean-4.24.0-darwin_aarch64" / "bin" / "lean"
    if local.is_file():
        return str(local)
    if chemin := shutil.which("lean"):
        return chemin
    raise RuntimeError("Lean 4.24.0 est requis. Indiquer son répertoire bin avec PNP_LEAN_BIN.")


def lancer(commande, dossier, env):
    resultat = subprocess.run(commande, cwd=dossier, env=env, text=True,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if resultat.returncode:
        raise RuntimeError(f"Échec de {Path(commande[-1]).name}.\n{resultat.stdout}")
    return resultat.stdout


def compiler_sources(lean, sources, dossier, env):
    dependances = {}
    for nom, contenu in sources.items():
        (dossier / f"{nom}.lean").write_bytes(contenu)
        imports = re.findall(r"^import\s+([^\n]+)", contenu.decode("utf-8"), re.MULTILINE)
        dependances[nom] = {module for ligne in imports for module in ligne.split()
                            if module in sources}

    termines = set()
    etapes = []
    while len(termines) < len(sources):
        prets = sorted(n for n in sources if n not in termines and dependances[n] <= termines)
        if not prets:
            raise RuntimeError(f"Imports cycliques entre {sorted(sources.keys() - termines)}")
        for nom in prets:
            debut = monotonic()
            lancer([lean, "-DwarningAsError=true", "-o", f"{nom}.olean", f"{nom}.lean"], dossier, env)
            etapes.append({"module": nom, "sha256": hashlib.sha256(sources[nom]).hexdigest(),
                           "secondes": round(monotonic() - debut, 3)})
            termines.add(nom)
    return etapes


def verifier():
    debut = monotonic()
    lean = executable()
    cible = (DOSSIER / "Cible.terme").read_bytes()
    if hashlib.sha256(cible).hexdigest() != CIBLE_FIGEE:
        raise RuntimeError("L'empreinte du terme diffère de celle du gel de CYC-0051.")
    sources = {p.stem: p.read_bytes() for p in sorted(DOSSIER.glob("*.lean"))}
    if "Minima51" not in sources:
        raise RuntimeError("Le module final Minima51.lean est absent.")

    with TemporaryDirectory(prefix="pnp-cyc-0051-") as racine:
        dossier = Path(racine)
        env = dict(os.environ, LEAN_PATH=racine)
        version = lancer([lean, "--version"], dossier, env).strip()
        attendue = (DOSSIER.parent / "lean-toolchain").read_text().strip().split(":v")[-1]
        labo.verifier_version(version, attendue)
        etapes = compiler_sources(lean, sources, dossier, env)
        controle = "import Minima51\nimport Isolation51\n" + "\n".join(
            f"#print axioms {nom}" for nom in DECLARATIONS
        )
        (dossier / "LectureAxiomes.lean").write_text(controle + "\n", encoding="utf-8")
        sortie = lancer([lean, "-DwarningAsError=true", "LectureAxiomes.lean"], dossier, env)
        axiomes = {nom: sorted(labo.axiomes_declares(sortie, nom)) for nom in DECLARATIONS}
        controle_cible = dossier / "cible"
        controle_cible.mkdir()
        # L'outil du registre recompile la cible sans importer de module du paquet.
        precedent = os.environ.pop("LEAN_PATH", None)
        try:
            correspondance = labo.correspondance_lean(
                lean, controle_cible, "import Minima51\n", FINAL, cible.decode("utf-8"), dossier
            )
        finally:
            if precedent is not None:
                os.environ["LEAN_PATH"] = precedent
        axiomes["PnpCorrespondance"] = sorted(labo.axiomes_declares(correspondance, "PnpCorrespondance"))

    return {"cycle": "CYC-0051", "version": version, "sha256_binaire": labo.empreinte_fichier(lean),
            "sha256_cible": CIBLE_FIGEE, "declaration": FINAL, "modules": etapes, "axiomes": axiomes,
            "secondes": round(monotonic() - debut, 3)}


if __name__ == "__main__":
    try:
        print(json.dumps(verifier(), indent=2, ensure_ascii=False))
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as erreur:
        sys.exit(str(erreur))
