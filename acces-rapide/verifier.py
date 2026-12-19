"""Contrôle local de la copie et des vues distribuées. Aucune écriture."""
import json
import re
import sqlite3
import subprocess
import sys
import unicodedata
from contextlib import closing
from pathlib import Path

ICI = Path(__file__).resolve().parent
BASE = ICI.parent


def lire(nom):
    texte = (BASE / nom).read_text(encoding="utf-8")
    return json.loads(texte.split(" = ", 1)[1].rstrip(";\n"))


def verifier():
    chemins = set()
    for path in BASE.rglob("*"):
        rel = path.relative_to(BASE)
        if any(s in (".git", ".venv", ".lake", "__pycache__", ".obsidian") for s in rel.parts):
            continue
        cle = unicodedata.normalize("NFC", rel.as_posix()).casefold()
        if path.is_symlink() or cle in chemins or re.search(
            r'[?<>:*|"\\]|(?:^|/)(?:con|nul|prn|aux|com\d|lpt\d)(?:\.|/|$)|[. ](?:/|$)', cle
        ):
            raise ValueError(f"Chemin à vérifier sous Windows {rel}")
        chemins.add(cle)
    print(f"Chemin relatif maximal de {max(map(len, chemins))} caractères.", flush=True)
    subprocess.run([sys.executable, "-B", "-X", "utf8", "laboratoire/verifier_restauration.py", "."],
                   cwd=BASE, check=True)
    notes = lire("acces-rapide/donnees/fiches.js")
    liens = lire("acces-rapide/donnees/liens.js")
    carte = lire("laboratoire/carte/donnees.js")["cycles"]
    docs = lire("acces-rapide/donnees/cycles.js")
    refs = lire("acces-rapide/donnees/references.js")
    graphe = json.loads((BASE / "memoire/sens.json").read_text(encoding="utf-8"))
    if liens != graphe["relations"] or {n[0] for n in notes} != set(graphe["fiches"]):
        raise ValueError("Accueil à reconstruire depuis les fiches.")
    uri = (BASE / "laboratoire/08_DECISIONS/labo.sqlite3").as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        attendus = {}
        for n, genre, corps in db.execute(
            "SELECT d.cycle,d.type,d.contenu FROM depots d JOIN cycles c ON d.cycle=c.id "
            "WHERE c.clos=1 OR d.type IN ('spec','litterature')"
        ):
            attendus.setdefault(str(n), {})[genre] = corps
    if attendus != docs or {str(c["id"]) for c in carte} != set(docs):
        raise ValueError("Dépôts ou cycles différents du registre.")
    if not all((BASE / c["source"]).is_file() for c in carte):
        raise ValueError("Source de cycle manquante.")
    if len({r[0] for r in refs}) != len(refs):
        raise ValueError("Identifiant bibliographique en double.")
    print(f"Accueil contrôlé, {len(refs)} références, {sum(bool(r[8]) for r in refs)} avec URL.")


if __name__ == "__main__":
    verifier()
