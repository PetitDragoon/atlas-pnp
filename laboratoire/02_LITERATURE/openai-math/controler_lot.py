"""Contrôler hors réseau les notices du catalogue, les deux index internes et leur vue Obsidian."""

import argparse
import json
import re
import sqlite3
import sys
from collections import Counter
from contextlib import closing
from pathlib import Path

# Un contrôle lancé sans -B doit lui aussi laisser le dépôt intact.
sys.dont_write_bytecode = True
from analyser import RACINE, valider_publique
from preparer import CATALOGUE, revision_de, verifier_pdf

sys.path.insert(0, str(RACINE))
from memoire import MEMOIRE, extraire_questions
from second_cerveau_obsidian.generer_coffre import COFFRE, VEILLE, emplacement, reecrire_liens


def memes_identifiants(nom, attendus, observes):
    effectifs = Counter(observes)
    ecarts = []
    for libelle, valeurs in (
        ("absents", attendus - effectifs.keys()),
        ("en trop", effectifs.keys() - attendus),
        ("en double", [cle for cle, nombre in effectifs.items() if nombre > 1]),
    ):
        if valeurs:
            ecarts.append(f"{libelle} ({len(valeurs)}) : {', '.join(sorted(valeurs))}")
    if ecarts:
        raise ValueError(f"{nom} — " + " ; ".join(ecarts))


def lire_coffre(cles, garder=lambda nom: True):
    dossier = COFFRE / VEILLE
    notes = {}
    sources = []
    for chemin in COFFRE.rglob("*.md"):
        texte = chemin.read_text(encoding="utf-8")
        entete = re.match(r"\A---\n(.*?)\n---(?:\n|$)", texte, re.S)
        source = re.search(r"^source: (.+)$", entete[1], re.M) if entete else None
        valeur = source[1].strip().strip('"\'') if source else None
        if valeur and valeur.startswith("fiches/openai-math-") and garder(valeur):
            sources.append(valeur)
        if chemin.parent == dossier and garder(chemin.stem):
            cle = chemin.stem + "/README"
            if valeur != f"fiches/{cle}.md":
                raise ValueError(f"{chemin} — source attendue : fiches/{cle}.md")
            notes[cle] = extraire_questions(texte)
    memes_identifiants("Notes du coffre", cles, notes.keys())
    memes_identifiants("Sources du coffre", {f"fiches/{cle}.md" for cle in cles}, sources)
    return notes


def controler(cache, exclues=()):
    exclues = set(exclues)
    inconnues = exclues - {f["id"] for f in CATALOGUE["familles"]}
    if inconnues:
        raise ValueError(f"familles à exclure absentes du catalogue : {', '.join(sorted(inconnues))}")
    # Une famille exclue (fiches pas encore déposées) sort des attendus comme des observés.
    ecartees = {f"openai-math-{n}" for n in exclues}

    def garder(nom):
        return not ecartees.intersection(nom.split("/"))

    familles = [f for f in CATALOGUE["familles"] if f["id"] not in exclues]
    noms = [f"openai-math-{f['id']}" for f in familles]
    attendus = set(noms)
    memes_identifiants("Catalogue", attendus, noms)
    cles = {nom + "/README" for nom in attendus}
    dossier = RACINE / "fiches"
    for fichier in ("README.md", "PUBLICABLE.md"):
        observes = (p.parent.name for p in dossier.glob(f"openai-math-*/{fichier}") if p.is_file() and garder(p.parent.name))
        memes_identifiants(fichier, attendus, observes)
    for vue in ("par-mots.md", "par-sens.md"):
        texte = (MEMOIRE / vue).read_text(encoding="utf-8")
        liens = re.findall(r"\]\(\.\./fiches/(openai-math-[^#()\s]+)\.md(?:#[^)\s]*)?\)", texte)
        memes_identifiants(vue, cles, {lien for lien in liens if garder(lien)})

    graphe = json.loads((MEMOIRE / "sens.json").read_text(encoding="utf-8"))["fiches"]
    memes_identifiants("sens.json", cles, (cle for cle in graphe if cle.startswith("openai-math-") and garder(cle)))
    uri = (MEMOIRE / "mots.sqlite3").as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as base:
        lignes = base.execute(
            "SELECT identifiant, corps FROM fiches WHERE identifiant GLOB 'openai-math-*'"
        ).fetchall()
    memes_identifiants("SQLite", cles, (cle for cle, _ in lignes if garder(cle)))
    mots = {cle: extraire_questions(corps) for cle, corps in lignes}
    coffre = lire_coffre(cles, garder)
    places = {cle: emplacement(cle) for cle in graphe}

    nb_questions = nb_manuscrits = 0
    for famille, nom in zip(familles, noms):
        cle = nom + "/README"
        interne = (dossier / nom / "README.md").read_text(encoding="utf-8")
        questions = extraire_questions(interne)
        if len(questions) < 2:
            raise ValueError(f"{cle} — au moins deux questions avec réponse sont attendues")
        for index, contenu in (("SQLite", mots[cle]), ("sens.json", graphe[cle].get("questions_reponses"))):
            if contenu != questions:
                raise ValueError(f"{cle} — les questions et réponses de {index} diffèrent de la source")
        # Obsidian réécrit les liens locaux, y compris ceux d'une réponse.
        rubrique = "## Questions et réponses\n\n" + "\n\n".join(
            f"**{qr['question']}** {qr['reponse']}" for qr in questions
        )
        if coffre[cle] != extraire_questions(reecrire_liens(rubrique, cle, places, Counter())):
            raise ValueError(f"{cle} — les questions et réponses du coffre diffèrent de la source")
        notice = (dossier / nom / "PUBLICABLE.md").read_text(encoding="utf-8")
        famille_cache = cache / famille["id"] if cache is not None else None
        try:
            valider_publique(notice, famille, famille_cache)
        except ValueError as erreur:
            raise ValueError(f"{nom}/PUBLICABLE — {erreur}") from erreur
        if famille_cache is not None:
            for i, article in enumerate(famille["manuscrits"], 1):
                pdf = famille_cache / f"M{i}.pdf"
                if not verifier_pdf(pdf, article):
                    raise ValueError(f"{pdf} — PDF absent, taille ou empreinte Git différente du catalogue")
        nb_questions += len(questions)
        nb_manuscrits += len(famille["manuscrits"])
    print(f"{len(attendus)} familles, {len(cles)} README et {len(cles)} notices publiques.")
    print(f"{len(cles)} fiches internes référencées dans chacune des vues par-mots.md et par-sens.md.")
    print(f"{nb_questions} questions avec réponse identiques aux sources dans SQLite, sens.json et le coffre.")
    revisions = sorted({revision_de(f) for f in familles})
    libelle = "à la révision" if len(revisions) == 1 else "aux révisions de leur famille,"
    print(f"{nb_manuscrits} manuscrits référencés par des liens paginés {libelle} {', '.join(revisions)}.")
    if cache is not None:
        print(f"{nb_manuscrits} PDF vérifiés par taille et empreinte Git, pages citées présentes dans les textes paginés.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cache", type=Path, help="répertoire contenant les sous-dossiers NNN avec M*.pdf et M*.txt")
    parser.add_argument("--exclure", nargs="+", default=[], metavar="NNN",
                        help="familles du catalogue écartées du contrôle, par exemple avant le dépôt de leurs fiches")
    args = parser.parse_args()
    try:
        if args.exclure:
            print(f"Familles exclues du contrôle : {', '.join(sorted(set(args.exclure)))}.", file=sys.stderr)
        controler(args.cache, args.exclure)
    except (ValueError, OSError, KeyError, sqlite3.Error) as erreur:
        parser.exit(1, f"Échec du contrôle : {erreur}\n")


if __name__ == "__main__":
    main()
