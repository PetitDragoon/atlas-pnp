"""Reconstitue la vue hors ligne depuis les fichiers de cette édition."""
import csv
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from urllib.parse import urlsplit

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.path.insert(0, str(RACINE))
import memoire
from laboratoire.carte.actualiser import actualiser_si_presente


def script(nom, variable, objet):
    source = json.dumps(objet, ensure_ascii=False, separators=(",", ":"))
    fichier = ICI / "donnees" / (nom + ".js")
    fichier.parent.mkdir(exist_ok=True)
    fichier.write_text(f"window.{variable} = {source};\n", encoding="utf-8")


def references():
    with (RACINE / "memoire/bibliographie.csv").open(encoding="utf-8", newline="") as f:
        for ligne in csv.DictReader(f, delimiter=";"):
            url = ligne["URL légale"].strip()
            adresse = urlsplit(url)
            if adresse.scheme not in ("http", "https") or not adresse.hostname or adresse.username:
                url = ""
            yield [ligne[c] for c in ("ID", "Titre", "Auteurs", "Année", "Accès",
                                      "Identifiants", "Publication", "Clés")] + [url]


def construire():
    concepts = memoire.charger_json("concepts.json")
    notes = memoire.fiches(concepts)
    relations = memoire.charger_json("relations.json")
    fiches = [[i, n["titre"], n["statut"], n["date"], n["concepts"],
               ", ".join(n["mots"]), n["texte"]] for i, n in notes.items()]
    script("fiches", "FICHES", fiches)
    script("liens", "LIENS", relations)
    script("concepts", "CONCEPTS", {k: v["nom"] for k, v in concepts.items()})
    sources = list(references())
    script("references", "REFERENCES", sources)
    labo = RACINE / "laboratoire"
    actualiser_si_presente(labo)
    uri = (labo / "08_DECISIONS/labo.sqlite3").as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as db:
        db.execute("BEGIN")
        depots = {}
        for n, genre, corps in db.execute(
            "SELECT d.cycle,d.type,d.contenu FROM depots d JOIN cycles c ON d.cycle=c.id "
            "WHERE c.clos=1 OR d.type IN ('spec','litterature') ORDER BY d.rowid"
        ):
            depots.setdefault(n, {})[genre] = corps
    script("cycles", "DEPOTS", depots)
    print(f"{len(notes)} fiches, {len(relations)} relations, {len(depots)} cycles et "
          f"{len(sources)} références dans l’accueil.")


if __name__ == "__main__":
    construire()
