"""Rejouer les questions gelées sur des copies temporaires. Seul Ollama local est interrogé."""
import argparse
import hashlib
import importlib.util
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
ARCHIVE = RACINE / "_sauvegardes/second-cerveau 28-11-2026"
MOTEUR = RACINE / "_sauvegardes/memoire.py 28-11-2026/memoire.py"
ATELIER = RACINE / "second_cerveau_obsidian/atelier_3d"
PY_ATELIER = ATELIER / ".venv/bin/python"
GEL = ICI / "2026-11-28-pequalnp-questions-gelees.json"
CORDE = ICI / "2026-11-28-pequalnp-precision-corde-gelee.json"


def digest(octets):
    return hashlib.sha256(octets).hexdigest()


def ecrire_json(path, objet):
    path.write_text(json.dumps(objet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def selection(gel):
    limite = datetime.fromisoformat(gel["instant_paris"])
    retenus = {}
    preuves = {}
    dates = {}

    def retenir(chemin, octets, instant, source):
        if chemin not in dates or instant > dates[chemin]:
            retenus[chemin] = octets
            preuves[chemin] = {"source": source, "instant": instant.isoformat(), "sha256": digest(octets)}
            dates[chemin] = instant

    fiches = ARCHIVE / "fiches"
    for p in sorted([*fiches.glob("*.md"), *fiches.glob("*/README.md")]):
        instant = datetime.fromtimestamp(p.stat().st_mtime, tz=limite.tzinfo)
        if instant <= limite:
            retenir(p.relative_to(ARCHIVE).as_posix(), p.read_bytes(), instant, "copie de sauvegarde, mtime conservé")

    uri = (RACINE / "laboratoire/08_DECISIONS/labo.sqlite3").as_uri() + "?mode=ro"
    db = sqlite3.connect(uri, uri=True)
    try:
        for ident, instant, pieces in db.execute("SELECT affirmation,instant,pieces FROM qualifications ORDER BY instant"):
            date = datetime.fromisoformat(instant)
            if date > limite:
                continue
            for piece in json.loads(pieces):
                chemin = piece["source"]
                if not re.fullmatch(r"fiches/(?:[^/]+\.md|[^/]+/README\.md)", chemin):
                    continue
                octets = db.execute("SELECT contenu FROM pieces_affirmations WHERE sha256=?", (piece["sha256"],)).fetchone()[0].encode()
                assert digest(octets) == piece["sha256"]
                retenir(chemin, octets, date, ident)
    finally:
        db.close()
    assert all(b"## Questions et r" not in v for v in retenus.values())
    assert all("transferts-entre-cycles" not in k and "veille-pequalnp" not in k for k in retenus)
    return retenus, preuves


def importer_moteur(dossier):
    spec = importlib.util.spec_from_file_location("memoire_archivee", MOTEUR)
    moteur = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(moteur)
    moteur.RACINE, moteur.MEMOIRE = dossier, dossier / "memoire"
    return moteur


def cle(chemin):
    return chemin.removeprefix("fiches/").removesuffix(".md")


def place(ident):
    if "/" in ident:
        return "4 - Dépôts extérieurs/" + ident.split("/")[0] + ".md"
    if re.match(r"\d{4}-\d{2}-\d{2}-", ident):
        return "2 - Constatations du laboratoire/" + ident + ".md"
    return "1 - Fiches de fond/" + ident + ".md"


def classements_textuels(base, corpus, gel, questions):
    moteur = importer_moteur(base)
    dictionnaire = json.loads((ARCHIVE / "memoire/concepts.json").read_text())
    etiquettes = set()
    for p, data in corpus.items():
        dest = base / p
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        mots = re.search(r"(?m)^Concepts — (.+)$", data.decode())[1]
        etiquettes.update(x.strip() for x in mots.split(","))
    mem = base / "memoire"
    mem.mkdir()
    # Le dictionnaire conservé date de 02 h 57. Avant cette date, ses synonymes
    # ne sont pas attestés. Donner seulement les identifiants présents dans les textes.
    if datetime.fromisoformat(gel["instant_paris"]).timestamp() < (ARCHIVE / "memoire/concepts.json").stat().st_mtime:
        dictionnaire = {k: {"nom": k, "expressions": []} for k in sorted(etiquettes)}
    ecrire_json(mem / "concepts.json", dictionnaire)
    ecrire_json(mem / "relations.json", [])
    moteur.indexer()
    resultats = {}
    for cas, q in questions.items():
        def ids(lignes):
            return [l.split(" · ")[0] for l in lignes if not l.startswith("  ")]
        resultats[cas] = {"sens": ids(moteur.par_sens(q)), "mots": ids(moteur.par_mots(q))}
    return resultats


def classer_vecteurs(base, questions):
    import numpy as np
    # Même fonction de plongement de requête et même produit scalaire que /api/sens.
    sys.argv = [__file__]
    sys.path.insert(0, str(base / "pipeline"))
    import serveur
    meta = json.loads((base / "donnees/vecteurs_notes.json").read_text())
    ordre = meta["notes"]
    vecteurs = np.load(base / "donnees/vecteurs.npy")
    ids = json.loads((base / "identifiants.json").read_text())
    scores = {}
    for cas, q in questions.items():
        s = vecteurs @ serveur.plonger(q)
        scores[cas] = [[ids[ordre[i]], round(float(s[i]), 6)] for i in np.argsort(-s)]
    ecrire_json(base / "classements.json", scores)


def preparer_atelier(base, corpus, questions, cache_precedent):
    pipeline = base / "pipeline"
    pipeline.mkdir(parents=True)
    for nom in ("plonger.py", "reglages.py", "texte.py", "serveur.py", "corpus.py"):
        shutil.copyfile(ATELIER / "pipeline" / nom, pipeline / nom)
    donnees = base / "donnees"
    donnees.mkdir()
    if cache_precedent:
        shutil.copyfile(cache_precedent, donnees / "cache_plongements.sqlite")
    coffre = base / "coffre"
    parcours = {}
    for nom, data in corpus.items():
        ident = cle(nom)
        relatif = place(ident)
        dest = coffre / relatif
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        parcours[relatif] = ident
    ecrire_json(base / "atelier.json", {"coffre": str(coffre), "dossiers_ouvrages": [], "hote": "http://127.0.0.1:11434", "modele": "bge-m3"})
    ecrire_json(base / "identifiants.json", parcours)
    ecrire_json(base / "questions.json", questions)
    for programme in ("corpus.py", "plonger.py"):
        subprocess.run([PY_ATELIER, "-I", "-B", pipeline / programme], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([PY_ATELIER, "-I", "-B", __file__, "--classer", base], check=True)
    return json.loads((base / "classements.json").read_text())


def rejouer(sortie):
    assert digest(GEL.read_bytes()) == "20fef924476a1aabdb96a8e71263e6c3f1534ee931ecf803eff6c85a70e8f634"
    assert digest(CORDE.read_bytes()) == "548a59944c857a713ac29d805b88dc30f75749552eda9c468ac21c69d1e73721"
    gels = json.loads(GEL.read_text())["questions"]
    corde = json.loads(CORDE.read_text())
    lot = {"moteur_archive_sha256": digest(MOTEUR.read_bytes()), "vues": []}
    with tempfile.TemporaryDirectory(prefix="veille-pequalnp-") as rep:
        cache = None
        for gel in gels:
            cas = gel["cas"]
            questions = {cas: gel["question"]}
            if gel["coupure_evenement_inclus"] == 778:
                questions["corde"] = corde["question"]
            corpus, preuves = selection(gel)
            base = Path(rep) / cas
            resultats = classements_textuels(base, corpus, gel, questions)
            atelier = base / "atelier"
            vectoriels = preparer_atelier(atelier, corpus, questions, cache)
            cache = atelier / "donnees/cache_plongements.sqlite"
            for ident, liste in vectoriels.items():
                assert len(liste) == len(corpus)
                resultats[ident]["vecteurs"] = liste
            lot["vues"].append({"coupure": gel["instant_paris"], "effectif": len(corpus), "pieces": dict(sorted(preuves.items())), "questions": questions, "classements": resultats})
    ecrire_json(sortie, lot)


def contrelecture(releve):
    """Comparer les logiciels sur les mêmes octets, après conservation du premier essai."""
    sys.path.insert(0, str(RACINE))
    import memoire
    lot = json.loads(releve.read_text())
    for vue, gel in zip(lot["vues"], json.loads(GEL.read_text())["questions"], strict=True):
        corpus, preuves = selection(gel)
        assert preuves == vue["pieces"]
        with tempfile.TemporaryDirectory(prefix="veille-pequalnp-texte-") as rep:
            base = Path(rep)
            originales = classements_textuels(base, corpus, gel, vue["questions"])
            memoire.MEMOIRE = base / "memoire"
            for cas, q in vue["questions"].items():
                assert all(vue["classements"][cas][k] == v for k, v in originales[cas].items())
                for nom, lignes in (("sens courant", memoire.par_sens(q)), ("mots courant", memoire.par_mots(q))):
                    ids = [x.split(" · ")[0] for x in lignes if not x.startswith("  ")]
                    print(json.dumps([cas, nom, ids], ensure_ascii=False))
            if gel["coupure_evenement_inclus"] == 778:
                # Sensibilité explicitement postérieure au refus du cercle.
                original = importer_moteur(base)
                dictionnaire = json.loads((ARCHIVE / "memoire/concepts.json").read_text())
                cles = json.loads((base / "memoire/concepts.json").read_text())
                ecrire_json(base / "memoire/concepts.json", {cle: dictionnaire[cle] for cle in cles})
                original.indexer()
                for cas, q in vue["questions"].items():
                    ids = [x.split(" · ")[0] for x in original.par_sens(q) if not x.startswith("  ")]
                    print(json.dumps([cas, "sens, lexique postérieur de 02 h 57", ids], ensure_ascii=False))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--classer", type=Path, help=argparse.SUPPRESS)
    p.add_argument("--sortie", type=Path)
    p.add_argument("--contrelecture", type=Path, help="compare les versions sur le relevé JSON déjà figé")
    args = p.parse_args()
    if args.classer:
        classer_vecteurs(args.classer, json.loads((args.classer / "questions.json").read_text()))
    elif args.contrelecture:
        contrelecture(args.contrelecture)
    elif args.sortie:
        rejouer(args.sortie)
    else:
        p.error("indiquer le chemin du relevé JSON avec --sortie")
