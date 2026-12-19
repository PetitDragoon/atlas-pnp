"""Contrôler en lecture seule le registre, ses pièces et les renvois des deux mémoires d'une copie restaurée."""

import argparse
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

import affirmations
import labo

# Charger le lecteur de la copie de travail, même si le dossier à vérifier est ailleurs.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import memoire as carnet


def base_en_lecture(chemin):
    return sqlite3.connect(chemin.as_uri() + "?mode=ro", uri=True)


def verifier_fichier(projet, relatif):
    chemin = (projet / relatif).resolve()
    labo.exiger(chemin.is_relative_to(projet) and chemin.is_file(),
                f"Fichier absent ou extérieur à la copie : {relatif}")


def verifier(projet):
    projet = projet.resolve()
    laboratoire = projet / "laboratoire"
    memoire = projet / "memoire"
    with closing(base_en_lecture(laboratoire / "08_DECISIONS/labo.sqlite3")) as base:
        base.row_factory = sqlite3.Row
        base.execute("BEGIN")
        cycles = [ligne[0] for ligne in base.execute("SELECT id FROM cycles ORDER BY id")]
        for cycle in cycles:
            labo.verifier(base, laboratoire, cycle)
        registre = affirmations.verifier(base, laboratoire)
        chemins = {piece["source"] for (pieces,) in base.execute("SELECT pieces FROM qualifications")
                   for piece in json.loads(pieces) if not piece["source"].startswith("depot:")}
        for (contenu,) in base.execute("SELECT contenu FROM evenements WHERE nature='relecture'"):
            source = json.loads(contenu)["piece"]["source"]
            if not source.startswith("depot:"):
                chemins.add(source)
        for chemin in chemins:
            verifier_fichier(projet, chemin)

    graphe = json.loads((memoire / "sens.json").read_text(encoding="utf-8"))
    relations = json.loads((memoire / "relations.json").read_text(encoding="utf-8"))
    with closing(base_en_lecture(memoire / "mots.sqlite3")) as base:
        base.execute("BEGIN")
        labo.exiger(base.execute("PRAGMA integrity_check").fetchone()[0] == "ok",
                    "Index de mots endommagé.")
        mots = base.execute("SELECT identifiant,titre,mots,corps FROM fiches").fetchall()
    fiches = set(graphe["fiches"])
    labo.exiger(len(mots) == len(fiches) and {ligne[0] for ligne in mots} == fiches,
                "Les deux index ne couvrent pas les mêmes fiches.")
    for ident in fiches:
        verifier_fichier(projet, f"fiches/{ident}.md")
    dossier = projet / "fiches"
    concepts = json.loads((memoire / "concepts.json").read_text(encoding="utf-8"))
    labo.exiger(concepts == graphe["concepts"], "Le graphe et le catalogue de concepts diffèrent.")
    notes = carnet.fiches(concepts, dossier=dossier, chemins=(dossier / f"{ident}.md" for ident in fiches))
    for ident, titre, termes, corps in mots:
        note = notes.get(ident)
        labo.exiger(note and (note["titre"], " ".join(note["mots"]), note["texte"]) == (titre, termes, corps),
                    f"Texte de fiche différent de l’index par mots : {ident}")
        labo.exiger(graphe["fiches"][ident] == carnet.fiche_par_sens(note),
                    f"Fiche différente de l’index par sens : {ident}")
    labo.exiger(relations == graphe["relations"],
                "Le graphe indexé diffère du registre des relations.")
    for depart, _, arrivee in relations:
        labo.exiger(depart in fiches and arrivee in fiches,
                    f"Relation sans fiche : {depart} → {arrivee}")
    dernier = f"CYC-{cycles[-1]:04d}" if cycles else "aucun"
    return (f"{len(cycles)} cycles et leurs dépôts contrôlés (dernier cycle : {dernier}). {registre}\n"
            f"{len(chemins)} chemins de pièces présents, {len(fiches)} fiches dans les deux index "
            f"et {len(relations)} relations contrôlées.")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("projet", type=Path, help="Dossier PNP issu de la restauration.")
    try:
        print(verifier(cli.parse_args().projet))
    except (OSError, sqlite3.Error, ValueError, KeyError) as erreur:
        cli.exit(1, f"Échec de vérification : {erreur}\n")
