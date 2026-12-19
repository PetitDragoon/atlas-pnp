#!/usr/bin/env python3
"""Fabrique le coffre Obsidian du second cerveau PNP à partir des fiches et des deux index.

La source reste `fiches/` et `memoire/` : ce programme les lit sans les modifier. Le coffre est une
vue dérivée, régénérée à chaque appel. Les notes qu'il a écrites lors d'un appel précédent et qui
n'ont plus de fiche sont retirées. Le dossier `.obsidian/` et tout fichier ajouté à la main dans le
coffre sont laissés en place.

    python3 -B second_cerveau_obsidian/generer_coffre.py            # régénère le coffre
    python3 -B second_cerveau_obsidian/generer_coffre.py --simuler  # compte sans rien écrire
"""
import argparse
import os
import hashlib
import json
import re
import sys
import urllib.parse
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(RACINE))
import memoire  # noqa: E402  (les règles de lecture des fiches font foi dans memoire.py)

NOM_COFFRE = "Second cerveau PNP"
COFFRE = ICI / NOM_COFFRE
MANIFESTE = ICI / "manifeste.json"
TABLE_TYPES = ICI / "types-liaisons.json"
FICHES = RACINE / "fiches"

FOND = "1 - Fiches de fond"
LABO = "2 - Constatations du laboratoire"
VEILLE = "3 - Veille OpenAI Math"
DEPOTS = "4 - Dépôts extérieurs"
CONCEPTS = "Concepts"
CARTE = "00 - Carte du coffre"
SANS_TYPE = "lien non typé"

LIEN_MD = re.compile(r"(?<!!)\[([^\]\n]*)\]\(([^)\s]+)\)")
CROCHETS = re.compile(r"\[\[([^\[\]\n]*)\]\]")
INTERDITS = re.compile(r'[\\/:*?"<>|#^\[\]]')


def nom_de_note(texte: str) -> str:
    """Nom de fichier accepté par Obsidian : apostrophe droite, aucun caractère réservé aux liens."""
    return re.sub(r"\s+", " ", INTERDITS.sub(" ", texte.replace("’", "'"))).strip().rstrip(".")


def texte_lien(texte: str) -> str:
    """Texte affiché d'un lien : le titre, sans barre ni crochet (ils couperaient le lien)."""
    return re.sub(r"\s+", " ", re.sub(r"[\[\]|]", " ", texte)).strip()


def emplacement(identifiant: str) -> str:
    """Chemin de la note dans le coffre, sans extension, écrit depuis la racine du coffre."""
    if memoire.origine_fiche(identifiant) == "veille":
        return f"{VEILLE}/{identifiant.split('/')[0]}"
    if "/" in identifiant:
        return f"{DEPOTS}/{identifiant.split('/')[0]}"
    if re.match(r"\d{4}-\d{2}-\d{2}-", identifiant):
        return f"{LABO}/{identifiant}"
    return f"{FOND}/{identifiant}"


def reecrire_liens(texte: str, identifiant: str, places: dict, compte: Counter) -> str:
    """Liens entre fiches → wikiliens depuis la racine du coffre. Liens vers le reste du dépôt → chemins relatifs."""
    dossier = (FICHES / f"{identifiant}.md").parent

    def remplacer(m: re.Match, dans_tableau: bool) -> str:
        libelle, adresse = m[1], m[2]
        if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", adresse) or adresse.startswith("#"):
            return m[0]
        chemin, _, ancre = urllib.parse.unquote(adresse).partition("#")
        cible = (dossier / chemin).resolve()
        try:
            relatif = cible.relative_to(FICHES)
        except ValueError:
            relatif = None
        if relatif is not None and relatif.suffix == ".md" and relatif.with_suffix("").as_posix() in places:
            compte["liens entre fiches"] += 1
            barre = "\\|" if dans_tableau else "|"
            return f"[[{places[relatif.with_suffix('').as_posix()]}{barre}{libelle}]]"
        if cible.exists():
            compte["liens vers le dépôt"] += 1
            url = urllib.parse.quote(Path(os.path.relpath(cible, (COFFRE / places[identifiant]).parent)).as_posix()) + (f"#{urllib.parse.quote(ancre)}" if ancre else "")
            return f"[{libelle}]({url})"
        compte["crochets laissés tels quels (aucune cible dans le dépôt)"] += 1
        return m[0]

    lignes, dans_code = [], False
    for ligne in texte.split("\n"):
        if ligne.lstrip().startswith("```"):
            dans_code = not dans_code
        if not dans_code and "[[" in ligne:
            # Les fiches n'emploient pas de wikiliens : un double crochet y est une notation
            # (anneau de séries formelles). On l'empêche de devenir un lien fantôme dans Obsidian.
            ligne, n = CROCHETS.subn(r"[{}[\1]{}]", ligne)  # groupe vide : même rendu en LaTeX
            compte["doubles crochets de la source neutralisés"] += n
        if not dans_code:
            tableau = ligne.lstrip().startswith("|")
            ligne = LIEN_MD.sub(lambda m: remplacer(m, tableau), ligne)
        lignes.append(ligne)
    return "\n".join(lignes)


def entete(champs: dict) -> str:
    """Propriétés Obsidian. Les chaînes passent par JSON, qui est aussi du YAML valide."""
    lignes = ["---"]
    for cle, valeur in champs.items():
        if isinstance(valeur, list):
            lignes.append(f"{cle}:")
            lignes.extend(f"  - {json.dumps(v, ensure_ascii=False)}" for v in valeur)
        else:
            lignes.append(f"{cle}: {json.dumps(valeur, ensure_ascii=False)}")
    return "\n".join(lignes + ["---", ""])


def construire() -> tuple[dict, dict]:
    concepts = memoire.charger_json("concepts.json")
    notes = memoire.fiches(concepts)
    relations = memoire.charger_json("relations.json")
    table = memoire.charger_json("types-relations.json")
    places = {i: emplacement(i) for i in notes}
    if len(set(places.values())) != len(places):
        doublons = [p for p, n in Counter(places.values()).items() if n > 1]
        raise ValueError(f"Deux fiches visent la même note : {doublons}")
    noms_concepts = {cle: f"{CONCEPTS}/{nom_de_note(c['nom'])}" for cle, c in concepts.items()}
    compte = Counter()

    sortantes, entrantes, types = defaultdict(list), Counter(), Counter()
    for depart, libelle, arrivee in relations:
        if depart not in notes or arrivee not in notes:
            compte["relations ignorées (fiche absente)"] += 1
            continue
        genre = memoire.type_relation(libelle, table)
        genre = SANS_TYPE if genre == memoire.SANS_TYPE else genre
        types[genre] += 1
        sortantes[depart].append((genre, arrivee, libelle))
        entrantes[arrivee] += 1
        compte["liaisons typées" if genre != SANS_TYPE else "liaisons sans type"] += 1

    fichiers = {}
    for ident, note in notes.items():
        source = f"fiches/{ident}.md"
        brut = (RACINE / source).read_text(encoding="utf-8")
        corps = reecrire_liens(brut, ident, places, compte).rstrip()
        parties = [entete({
            "aliases": [note["titre"]],
            "origine": memoire.origine_fiche(ident),
            "releve": note["date"],
            "source": source,
        }), corps]
        if sortantes[ident]:
            parties.extend(["", "## Liaisons", ""])
            parties.extend(f"- {genre} : [[{places[cible]}|{texte_lien(notes[cible]['titre'])}]] ({justification})"
                           for genre, cible, justification in sortantes[ident])
        # Section de fin au nom convenu par la skill : l'atelier 3D suit ses liens mais ne la
        # compte pas dans le texte comparé par le sens, sinon deux fiches se ressembleraient
        # par leurs seules étiquettes de concepts.
        parties.extend(["", "## Liens Obsidian", ""])
        parties.extend(f"- Concept : [[{noms_concepts[c]}|{texte_lien(concepts[c]['nom'])}]]" for c in note["concepts"])
        parties.extend([f"- Fiche d'origine, qui fait foi : [`{source}`]({urllib.parse.quote(Path(os.path.relpath(RACINE / source, (COFFRE / places[ident]).parent)).as_posix())})", ""])
        fichiers[f"{places[ident]}.md"] = "\n".join(parties)

    for cle, concept in concepts.items():
        porteuses = [i for i, n in notes.items() if cle in n["concepts"]]
        parties = [f"Concept `{cle}` du registre `memoire/concepts.json`. "
                   f"Il étiquette {len(porteuses)} fiches sur {len(notes)}.", ""]
        if concept.get("expressions"):
            parties.extend(["**Expressions qui le signalent** : " + ", ".join(concept["expressions"]) + ".", ""])
        for titre, origine in (("Fiches du laboratoire", "laboratoire"), ("Veille", "veille")):
            lot = [i for i in porteuses if memoire.origine_fiche(i) == origine]
            if lot:
                parties.extend([f"## {titre} ({len(lot)})", ""])
                parties.extend(f"- [[{places[i]}|{texte_lien(notes[i]['titre'])}]]" for i in lot)
                parties.append("")
        fichiers[f"{noms_concepts[cle]}.md"] = "\n".join(parties)

    degres = Counter({i: len(sortantes[i]) + entrantes[i] for i in notes})
    familles = Counter(places[i].split("/")[0] for i in notes)
    carte = [f"# Carte du coffre PNP", "",
             f"Coffre fabriqué le {date.today().isoformat()} à partir de {len(notes)} fiches, "
             f"{len(concepts)} concepts et {sum(types.values())} relations. Voir [[Lisez-moi]].", "",
             "## Familles", "", "| Famille | Notes | Contenu |", "|---|---:|---|",
             f"| {FOND} | {familles[FOND]} | Fiches numérotées : état de l'art et résultats consolidés |",
             f"| {LABO} | {familles[LABO]} | Fiches datées : constatations des cycles du laboratoire |",
             f"| {VEILLE} | {familles[VEILLE]} | Une note par famille de la veille OpenAI Math |",
             f"| {DEPOTS} | {familles[DEPOTS]} | Dépôts extérieurs examinés |",
             f"| {CONCEPTS} | {len(concepts)} | Une note par concept du registre |", "",
             "## Concepts", ""]
    usage = Counter(c for n in notes.values() for c in n["concepts"])
    carte.extend(f"- [[{noms_concepts[c]}|{texte_lien(concepts[c]['nom'])}]] — {usage[c]} fiches" for c, _ in usage.most_common())
    carte.extend(["", "## Fiches les plus reliées", ""])
    carte.extend(f"- [[{places[i]}|{texte_lien(notes[i]['titre'])}]] — {n} relations" for i, n in degres.most_common(15) if n)
    carte.extend(["", "## Types de liaisons", "", "| Type | Nombre | Sens |", "|---|---:|---|"])
    for genre, n in types.most_common():
        sens = table.get(genre, {}).get("sens", "Libellé qui ne commence par aucun verbe de la table")
        carte.append(f"| {genre} | {n} | {sens} |")
    fichiers[f"{CARTE}.md"] = "\n".join(carte) + "\n"

    fichiers["Lisez-moi.md"] = "\n".join([
        "# Lisez-moi", "",
        "Ce coffre est une **vue fabriquée** du second cerveau du projet PNP. Il se régénère depuis la racine du projet :", "",
        "```sh", "python3 -B second_cerveau_obsidian/generer_coffre.py", "```", "",
        "- La source fait foi : `fiches/` pour le texte, `memoire/relations.json` pour les liaisons, "
        "`memoire/concepts.json` pour les concepts. Une correction se fait là-bas, pas ici.",
        "- Une note modifiée dans Obsidian est écrasée à la régénération suivante. "
        "Un fichier ajouté à la main et le dossier `.obsidian/` sont conservés.",
        "- Les liens entre fiches sont des liens du coffre. Les liens vers le laboratoire ouvrent le fichier du dépôt.",
        "- La section « Liaisons » de chaque note reprend le type et le libellé rédigé de la relation.", "",
        f"Point d'entrée : [[{CARTE}]].", ""])

    table_graphe = {genre: [genre, False] for genre in [*table, SANS_TYPE]}
    registre = RACINE / "memoire" / "sources.csv"
    annexes = {"table_types": json.dumps(table_graphe, ensure_ascii=False, indent=2) + "\n",
               "registre": registre.read_bytes() if registre.exists() else None}
    compte.update({"notes de fiches": len(notes), "notes de concepts": len(concepts), "notes de navigation": 2})
    return fichiers, {"annexes": annexes, "compte": compte, "familles": familles}


def ecrire(chemin: Path, contenu) -> bool:
    """Écrit seulement si le contenu a changé, pour ne pas réveiller Obsidian sans raison."""
    donnees = contenu if isinstance(contenu, bytes) else contenu.encode("utf-8")
    if chemin.exists() and chemin.read_bytes() == donnees:
        return False
    chemin.parent.mkdir(parents=True, exist_ok=True)
    provisoire = chemin.with_name(chemin.name + ".tmp")
    provisoire.write_bytes(donnees)
    provisoire.replace(chemin)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--simuler", action="store_true", help="compter sans rien écrire")
    args = parser.parse_args()
    fichiers, bilan = construire()
    if bilan["annexes"]["registre"] is not None:
        fichiers["Registre des sources.csv"] = bilan["annexes"]["registre"]

    ancien = json.loads(MANIFESTE.read_text(encoding="utf-8"))["fichiers"] if MANIFESTE.exists() else []
    perimes = sorted(set(ancien) - set(fichiers))
    for cle, n in sorted(bilan["compte"].items()):
        print(f"{n:6}  {cle}")
    if args.simuler:
        print(f"Simulation : {len(fichiers)} fichiers seraient écrits, {len(perimes)} retirés. Rien n'a été écrit.")
        return

    modifies = sum(ecrire(COFFRE / rel, contenu) for rel, contenu in fichiers.items())
    for rel in perimes:
        cible = COFFRE / rel
        if cible.is_file():
            cible.unlink()
    for dossier in sorted((d for d in COFFRE.rglob("*") if d.is_dir() and ".obsidian" not in d.parts), reverse=True):
        if not any(dossier.iterdir()):
            dossier.rmdir()
    ecrire(TABLE_TYPES, bilan["annexes"]["table_types"])
    empreinte = hashlib.sha256("\n".join(sorted(fichiers)).encode()).hexdigest()[:12]
    ecrire(MANIFESTE, json.dumps({"coffre": NOM_COFFRE, "date": date.today().isoformat(),
                                  "empreinte_des_noms": empreinte, "fichiers": sorted(fichiers)},
                                 ensure_ascii=False, indent=1) + "\n")
    etrangers = [p.relative_to(COFFRE).as_posix() for p in COFFRE.rglob("*")
                 if p.is_file() and ".obsidian" not in p.parts and p.relative_to(COFFRE).as_posix() not in fichiers]
    print(f"Coffre « {NOM_COFFRE} » : {len(fichiers)} fichiers, {modifies} écrits ou modifiés, {len(perimes)} retirés.")
    if etrangers:
        print(f"{len(etrangers)} fichiers ajoutés à la main sont conservés : {etrangers[:5]}")


if __name__ == "__main__":
    main()
