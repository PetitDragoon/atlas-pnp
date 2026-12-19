"""Deux index locaux des fiches P contre NP. Bibliothèque standard Python."""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import re
import sqlite3
import tempfile
import unicodedata
from collections import Counter, defaultdict
from collections.abc import Iterable
from contextlib import closing
from fnmatch import fnmatchcase
from pathlib import Path


RACINE = Path(__file__).resolve().parent
MEMOIRE = RACINE / "memoire"
PROCHES = 10
ORIGINES = ("laboratoire", "veille", "ensemble")
FICHES_VEILLE = "openai-math-*/README"
SANS_TYPE = "sans type"
INCONNU = "non renseigné"
ADRESSE = "Chemin local ou URL"
COLONNES = ["ID", "Référence normalisée", "Auteurs", "Année(s)", "Titre", "Éditeur / édition",
            "Type", "Thème principal", "Accès", ADRESSE, "Licence", "Statut de vérification",
            "Fichiers qui la citent", "Remarques et incohérences", "Fiche"]
LIEN_EXTERNE = re.compile(r"\[([^\]]+)\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)")
DEFINITION_URL = re.compile(r"^ {0,3}\[([^\]\n]+)\]:[ \t]*<?(https?://[^\s>]+)>?", re.M)
RENVOI = re.compile(r"\[([^\]\n]+)\]\[([^\]\n]*)\]")


def liens_externes(texte: str) -> list[tuple[str, str]]:
    liens = LIEN_EXTERNE.findall(texte)
    adresses = {}
    for cle, adresse in DEFINITION_URL.findall(texte):
        adresses.setdefault(cle.casefold(), adresse)
    for libelle, cle in RENVOI.findall(texte):
        adresse = adresses.get((cle or libelle).casefold())
        if adresse:
            liens.append((libelle, adresse))
    return liens


def normaliser(texte: str) -> str:
    sans_accents = "".join(c for c in unicodedata.normalize("NFKD", texte.casefold())
                           if not unicodedata.combining(c))
    return " ".join(re.findall(r"[^\W_]+", sans_accents))


MOTS_DE_LIAISON = frozenset("""
    a ai ainsi au aucun aucune aux avait avec avoir c ca car ce ceci cela ces cette chez
    chaque comme comment d dans de des doit doivent du elle elles en entre est et etre
    eux fait faire faut il ils j je l la le les leur leurs lui m ma meme memes mes mon n ne
    ni nos notre on ont ou par pas peut peuvent plus pour pourquoi qu quand que quel quelle
    quelles quels qui s sa se ses si soit son sont sous sur t telle toutes tous tout toute
    tu un une y
""".split())
FORMULATIONS = (
    "direction sens orientation orienter", "cache cachee dissimule dissimulee",
    "fleche fleches", "lecture lire observation observe observer",
    "deduction deduire", "propagation propager", "reglage affectation configuration",
    "trouver retrouver", "compter comptage denombrer denombrement",
    "nombre effectif combien", "minimum minimal minimale", "force forcee impose imposee",
    "cercle anneau circulaire", "liaison arete", "allumer allume allumee allument",
    "commun commune partage partagee", "lampe voyant", "garder conserver",
    "remplacer remplacement remplace", "incompatible impossible incompatibilite",
    "deux 2", "trois 3 trio", "quatre 4",
    "cinq 5 cinquieme", "six 6", "huit 8", "seize 16", "vingt 20",
)
VARIANTES_QUESTIONS = {variante: groupe.split()[0] for groupe in FORMULATIONS
                       for variante in groupe.split()}


def termes_question(texte: str) -> set[str]:
    termes = set()
    libelles = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", texte)
    for mot in normaliser(libelles).split():
        if mot in MOTS_DE_LIAISON:
            continue
        singulier = mot[:-1] if len(mot) > 3 and mot.endswith("s") else mot
        termes.add(VARIANTES_QUESTIONS.get(mot, VARIANTES_QUESTIONS.get(singulier, singulier)))
    return termes


def extraire_questions(texte: str) -> list[dict[str, str]]:
    rubrique = re.search(r"^## Questions et réponses[ \t]*\n(.*?)(?=^#{1,2} |\Z)", texte, re.M | re.S)
    if not rubrique:
        return []
    questions = []
    for bloc in re.split(r"\n\s*\n", rubrique[1].strip()):
        paire = re.fullmatch(r"\*\*(.+?\?)\*\*\s+(.+)", " ".join(bloc.split()))
        if paire:
            questions.append({"question": paire[1], "reponse": paire[2]})
    return questions


def fiche_par_sens(note: dict) -> dict:
    compacte = {k: note[k] for k in ("titre", "statut", "concepts")}
    if note.get("questions_reponses"):
        compacte["questions_reponses"] = note["questions_reponses"]
    return compacte


def charger_json(nom: str):
    return json.loads((MEMOIRE / nom).read_text(encoding="utf-8"))


def ecrire(chemin: Path, contenu: str) -> None:
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8",
                                     dir=chemin.parent, delete=False) as fichier:
        fichier.write(contenu)
    Path(fichier.name).chmod(0o644)
    Path(fichier.name).replace(chemin)


def fiches(concepts: dict, *, dossier: Path | None = None, chemins: Iterable[Path] | None = None) -> dict:
    resultat = {}
    if dossier is None:
        dossier = RACINE / "fiches"
    if chemins is None:
        chemins = [*dossier.glob("*.md"), *dossier.glob("*/README.md")]
    for chemin in sorted(chemins):
        brut = chemin.read_text(encoding="utf-8")
        lignes = brut.splitlines()
        if chemin.parent != dossier and not any(ligne.startswith("Statut — ") for ligne in lignes):
            continue
        if not lignes or not lignes[0].startswith("# "):
            raise ValueError(f"Titre absent dans {chemin.name}")
        champs = {}
        contenu = []
        for ligne in lignes[1:]:
            cle, _, valeur = ligne.partition(" — ")
            if cle in {"Statut", "Relevé", "Mots-clés", "Concepts"}:
                champs[cle] = valeur.strip()
            else:
                contenu.append(ligne)
        tags = [tag.strip() for tag in champs["Concepts"].split(",")]
        if set(tags) - concepts.keys():
            raise ValueError(f"Concept inconnu dans {chemin.name} : {tags}")
        identifiant = chemin.relative_to(dossier).with_suffix("").as_posix()
        resultat[identifiant] = dict(titre=lignes[0][2:].strip(), statut=champs["Statut"],
                                     date=champs["Relevé"], concepts=tags,
                                     mots=[m.strip() for m in champs["Mots-clés"].split(",")],
                                     texte="\n".join(contenu).strip(),
                                     questions_reponses=extraire_questions(brut),
                                     liens=liens_externes(brut))
    return resultat


def lien(identifiant: str, notes: dict) -> str:
    return f"[{notes[identifiant]['titre']}](../fiches/{identifiant}.md)"


def type_relation(relation: str, table: dict) -> str:
    """Type proposé d'après les verbes du libellé. Le libellé reste la justification."""
    termes = normaliser(relation).split()
    for nom, regle in table.items():
        debuts = (normaliser(verbe).split() for verbe in regle.get("debut", []))
        if any(debut and termes[:len(debut)] == debut for debut in debuts):
            return nom
    for nom, regle in table.items():
        if any(normaliser(verbe) in termes for verbe in regle.get("partout", [])):
            return nom
    return SANS_TYPE


def registre(notes: dict) -> int:
    """Une ligne par adresse citée. Les colonnes remplies à la main sont conservées."""
    chemin = MEMOIRE / "sources.csv"
    lignes = {}
    if chemin.exists():
        with chemin.open(encoding="utf-8", newline="") as fichier:
            for ligne in csv.DictReader(fichier, delimiter=";"):
                if not ligne.get(ADRESSE) or not re.fullmatch(r"S\d+", ligne.get("ID") or ""):
                    raise ValueError(f"ligne sans identifiant ou sans adresse : {ligne}")
                lignes[ligne[ADRESSE]] = {colonne: ligne.get(colonne) or "" for colonne in COLONNES}
    citations = defaultdict(list)
    libelles = {}
    for identifiant, note in notes.items():
        for texte, adresse in note["liens"]:
            libelles.setdefault(adresse, texte)
            if identifiant not in citations[adresse]:
                citations[adresse].append(identifiant)
    suivant = max((int(ligne["ID"][1:]) for ligne in lignes.values()), default=0)
    for adresse in citations:
        if adresse not in lignes:
            suivant += 1
            lignes[adresse] = {colonne: "" for colonne in COLONNES} | {
                "ID": f"S{suivant:03d}", "Référence normalisée": libelles[adresse],
                "Accès": "en ligne", ADRESSE: adresse, "Licence": INCONNU,
                "Statut de vérification": INCONNU, "Fiche": citations[adresse][0]}
    for adresse, ligne in lignes.items():
        ligne["Fichiers qui la citent"] = ", ".join(citations.get(adresse, []))
    sortie = io.StringIO(newline="")
    tableau = csv.DictWriter(sortie, COLONNES, delimiter=";", lineterminator="\n")
    tableau.writeheader()
    tableau.writerows(sorted(lignes.values(), key=lambda ligne: int(ligne["ID"][1:])))
    ecrire(chemin, sortie.getvalue())
    return len(lignes)


def indexer() -> None:
    concepts = charger_json("concepts.json")
    notes = fiches(concepts)
    relations = charger_json("relations.json")
    for depart, relation, arrivee in relations:
        if depart not in notes or arrivee not in notes or not relation:
            raise ValueError(f"Relation invalide : {depart}, {relation}, {arrivee}")
    termes = defaultdict(list)
    with closing(sqlite3.connect(MEMOIRE / "mots.sqlite3")) as base, base:
        base.execute("BEGIN")
        base.execute("DROP TABLE IF EXISTS fiches")
        base.execute("CREATE VIRTUAL TABLE fiches USING fts5(identifiant UNINDEXED, "
                     "titre, mots, corps, tokenize='unicode61 remove_diacritics 2')")
        for ident, note in notes.items():
            base.execute("INSERT INTO fiches VALUES (?, ?, ?, ?)",
                         (ident, note["titre"], " ".join(note["mots"]), note["texte"]))
            for mot in note["mots"]:
                termes[mot].append(ident)
    lexique = ["# Index par mots", "", "Les entrées renvoient aux fiches correspondantes. "
               "La commande `mots` explore aussi leur texte intégral.", ""]
    for mot in sorted(termes, key=normaliser):
        lexique.append(f"- **{mot}** · " + " · ".join(lien(i, notes) for i in termes[mot]))
    ecrire(MEMOIRE / "par-mots.md", "\n".join(lexique) + "\n")

    table = charger_json("types-relations.json") if (MEMOIRE / "types-relations.json").exists() else {}
    types = [type_relation(relation, table) for _, relation, _ in relations]
    compactes = {i: fiche_par_sens(n) for i, n in notes.items()}
    graphe = {"concepts": concepts, "fiches": compactes, "relations": relations, "types": types}
    ecrire(MEMOIRE / "sens.json", json.dumps(graphe, ensure_ascii=False, indent=2) + "\n")
    carte = ["# Index par sens", "",
             "Choisir une question pour retrouver les travaux associés. "
             "Chaque lien de la première section précise comment deux résultats se répondent.",
             "", "## Liens entre résultats", ""]
    for depart, relation, arrivee in relations:
        carte.append(f"- {lien(depart, notes)} **{relation}** {lien(arrivee, notes)}.")
    questions = [(i, qr["question"]) for i, note in notes.items() for qr in note["questions_reponses"]]
    if questions:
        carte.extend(["", "## Questions des fiches", ""])
        carte.extend(f"- [{q}](../fiches/{i}.md#questions-et-réponses)" for i, q in questions)
    for cle, concept in concepts.items():
        carte.extend(["", f"## {concept['nom']}", ""])
        carte.extend(f"- {lien(i, notes)}" for i, n in notes.items() if cle in n["concepts"])
    ecrire(MEMOIRE / "par-sens.md", "\n".join(carte) + "\n")
    print(f"{len(notes)} fiches, {len(termes)} mots-clés, {len(concepts)} concepts, "
          f"{len(relations)} relations.")
    print(f"{types.count(SANS_TYPE)} relations sans type sur {len(types)}.")
    try:
        print(f"{registre(notes)} sources au registre memoire/sources.csv.")
    except (OSError, ValueError, csv.Error) as erreur:
        print(f"Registre des sources laissé tel quel : {erreur}")


def origine_fiche(identifiant: str) -> str:
    """La collection de veille OpenAI Math possède un dossier par famille."""
    return "veille" if fnmatchcase(identifiant, FICHES_VEILLE) else "laboratoire"


def chercher_mots(requete: str, origine: str = "ensemble") -> tuple[list[str], bool]:
    """Fiches contenant tous les termes. À défaut, les plus proches par leurs termes rares.

    Le booléen vaut vrai quand chaque fiche rendue contient tous les termes.
    """
    if origine not in ORIGINES:
        raise ValueError(f"Origine inconnue : {origine}")
    termes = list(dict.fromkeys(normaliser(requete).split()))
    if not termes:
        return [], True
    uri = (MEMOIRE / "mots.sqlite3").as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as base:
        filtre = ""
        params = ()
        if origine != "ensemble":
            operateur = "GLOB" if origine == "veille" else "NOT GLOB"
            filtre = f" AND identifiant {operateur} ?"
            params = (FICHES_VEILLE,)

        def lire(recherche: str, suite: str = "") -> list[str]:
            lignes = base.execute("SELECT identifiant, titre FROM fiches WHERE fiches MATCH ?" + filtre
                                  + " ORDER BY bm25(fiches, 0, 6, 4, 1), identifiant" + suite,
                                  (recherche, *params))
            return [f"{i} · {titre}" for i, titre in lignes]

        exactes = lire(" AND ".join(f'"{terme}"' for terme in termes))
        if exactes:
            return exactes, True
        # Une question en phrase contient des mots que presque toutes les fiches partagent.
        # Seuls les termes présents dans au plus la moitié des fiches servent au classement.
        total = base.execute("SELECT count(*) FROM fiches WHERE 1" + filtre, params).fetchone()[0]
        compter = "SELECT count(*) FROM fiches WHERE fiches MATCH ?" + filtre
        rares = []
        for terme in termes:
            frequence = base.execute(compter, (f'"{terme}"', *params)).fetchone()[0]
            if 0 < frequence <= total / 2:
                rares.append(terme)
        if not rares:
            return [], False
        return lire(" OR ".join(f'"{terme}"' for terme in rares), f" LIMIT {PROCHES}"), False


def par_mots(requete: str, origine: str = "ensemble") -> list[str]:
    return chercher_mots(requete, origine)[0]


def question_proche(termes: set[str], note: dict, poids: dict[str, float]) -> tuple[float, str]:
    """La question fournit le signal principal, la réponse et le titre le contexte."""
    meilleur, libelle = 0.0, ""
    if len(termes) < 2 or not note.get("questions_reponses"):
        return meilleur, libelle
    titre = termes_question(note["titre"])
    for qr in note["questions_reponses"]:
        question = termes_question(qr["question"])
        directs = termes & question
        communs = termes & (question | termes_question(qr["reponse"]) | titre)
        if not directs or len(communs) < 2:
            continue
        # Les mots propres à quelques fiches pèsent davantage que les mots génériques.
        # Un mot extérieur au vocabulaire compte toujours dans la longueur de la demande.
        numerateur = math.fsum(poids[t] for t in directs) + math.fsum(poids[t] for t in communs)
        denominateur = math.fsum(poids[t] for t in question) + math.fsum(poids.get(t, 1.0) for t in termes)
        score = numerateur / denominateur
        if score >= 0.30 and score > meilleur:
            meilleur, libelle = score, qr["question"]
    return meilleur, libelle


def chercher_sens(requete: str, origine: str = "ensemble", *,
                  renvois_croises: bool = False) -> tuple[list[str], str]:
    """Classe les questions proches et les concepts reconnus, puis suit les trois premières fiches."""
    if origine not in ORIGINES:
        raise ValueError(f"Origine inconnue : {origine}")
    graphe = charger_json("sens.json")
    notes = {i: note for i, note in graphe["fiches"].items()
             if origine == "ensemble" or origine_fiche(i) == origine}
    question = f" {normaliser(requete)} "
    actifs = {}
    for cle, concept in graphe["concepts"].items():
        variantes = [normaliser(s) for s in [cle, concept["nom"], *concept["expressions"]]]
        poids = max((len(s.split()) for s in variantes if f" {s} " in question), default=0)
        if poids:
            actifs[cle] = poids
    classees = []
    termes = termes_question(requete)
    annotees = [note for note in notes.values() if note.get("questions_reponses")]
    frequences = Counter()
    for note in annotees:
        texte = " ".join(qr["question"] + " " + qr["reponse"] for qr in note["questions_reponses"])
        frequences.update(termes_question(texte + " " + note["titre"]))
    poids = {t: 1 + math.log((1 + len(annotees)) / (1 + f)) for t, f in frequences.items()}
    for ident, note in notes.items():
        raisons = [c for c in note["concepts"] if c in actifs]
        proximite, proche = question_proche(termes, note, poids)
        if not raisons and not proche:
            continue
        ligne = f"{ident} · {note['titre']}"
        if raisons:
            ligne += " (" + ", ".join(graphe["concepts"][c]["nom"] for c in raisons) + ")"
        if proche:
            ligne += f" — {proche}"
        classees.append((-(sum(actifs[c] for c in raisons) + 4 * proximite), ident, ligne))
    classees.sort()
    resultats = [ligne for _, _, ligne in classees]
    premieres = [ident for _, ident, _ in classees[:3]]
    types = graphe.get("types") or [SANS_TYPE] * len(graphe["relations"])
    for (depart, relation, arrivee), nature in zip(graphe["relations"], types):
        if not renvois_croises and (depart not in notes or arrivee not in notes):
            continue
        if depart in premieres or arrivee in premieres:
            resultats.append(f"  {depart} → {relation} → {arrivee}  [{nature}]")
    effectifs = Counter(c for note in notes.values() for c in note["concepts"])
    larges = [graphe["concepts"][c]["nom"] for c in actifs if effectifs[c] > len(notes) / 2]
    avis = ""
    if larges and len(larges) == len(actifs):
        avis = (f"Concept très général ({', '.join(larges)}) : il couvre plus de la moitié des fiches. "
                "Préciser la question ou utiliser la commande mots.")
    return resultats, avis


def par_sens(requete: str, origine: str = "ensemble", *, renvois_croises: bool = False) -> list[str]:
    return chercher_sens(requete, origine, renvois_croises=renvois_croises)[0]


def par_statut(requete: str) -> list[str]:
    """Fiches dont la ligne Statut contient l'expression demandée, par exemple « niveau 3 »."""
    cherche = normaliser(requete)
    return [f"{ident} · {note['titre']} — {note['statut']}"
            for ident, note in charger_json("sens.json")["fiches"].items()
            if cherche and f" {cherche} " in f" {normaliser(note['statut'])} "]


def par_type(requete: str) -> list[str]:
    """Relations d'un type. Sans type demandé, les types et leurs effectifs."""
    graphe = charger_json("sens.json")
    if "types" not in graphe:
        return ["Types absents de l'index. Lancer la commande indexer."]
    if not requete:
        return [f"{nature} · {effectif}" for nature, effectif in Counter(graphe["types"]).most_common()]
    cherche = normaliser(requete)
    return [f"{depart} → {relation} → {arrivee}"
            for (depart, relation, arrivee), nature in zip(graphe["relations"], graphe["types"])
            if normaliser(nature) == cherche]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commandes = parser.add_subparsers(dest="action", required=True)
    commandes.add_parser("indexer", help="reconstruire les deux index et le registre des sources")
    for nom, aide in (("mots", "chercher dans le texte des fiches"),
                      ("sens", "chercher par question ou concept et suivre les relations"),
                      ("statut", "fiches dont le statut contient une expression")):
        commande = commandes.add_parser(nom, help=aide)
        commande.add_argument("question", nargs="+")
        if nom in {"mots", "sens"}:
            commande.add_argument("--origine", choices=ORIGINES, default="ensemble",
                                  help="limiter la recherche au fonds du laboratoire ou à la veille OpenAI Math")
        if nom in {"mots", "sens"}:
            commande.add_argument("--court", action="store_true",
                                  help="sans les avertissements sur la recherche par le sens (appels répétés d'un script)")
        if nom == "sens":
            commande.add_argument("--renvois-croises", action="store_true",
                                  help="avec une origine, afficher aussi ses relations avec l’autre fonds")
    commandes.add_parser("relations", help="relations d'un type, ou liste des types"
                         ).add_argument("question", nargs="*")
    args = parser.parse_args()
    if args.action == "indexer":
        indexer()
        return
    question = " ".join(args.question)
    court = getattr(args, "court", False)
    # Messages seulement : les listes rendues par chercher_mots et chercher_sens restent celles
    # que mesure l'évaluation (memoire/evaluation/2026-11-29-methodes-protocole.md).
    if args.action == "mots":
        lignes, exactes = chercher_mots(question, args.origine)
        if lignes and not exactes:
            print("Aucune fiche ne contient tous les mots. Fiches les plus proches par les mots "
                  "rares, à lire avant de conclure :")
        elif lignes and not court:
            print("Seules les fiches qui contiennent tous les mots sont listées ; d'autres fiches "
                  "pertinentes peuvent être masquées. " + RECHERCHE_PAR_LE_SENS)
    elif args.action == "sens":
        lignes, avis = chercher_sens(question, args.origine, renvois_croises=args.renvois_croises)
        if not court:
            print("Comparaison de mots avec les questions-réponses des fiches, à seuil fixe : ce n'est pas "
                  "une recherche par le sens et elle rate les questions posées dans d'autres mots. "
                  + RECHERCHE_PAR_LE_SENS)
        if avis:
            print(avis)
    elif args.action == "statut":
        lignes = par_statut(question)
    else:
        lignes = par_type(question)
    if lignes:
        print("\n".join(lignes))
    elif args.action in {"mots", "sens"}:
        # Pour « sens », l'avertissement d'en-tête donne déjà la commande par le sens.
        print("Aucune correspondance par les mots." + (" (vide ≠ absent)" if court else
              " Cela ne prouve pas que le carnet ignore le sujet."
              + (" " + RECHERCHE_PAR_LE_SENS if args.action == "mots" else "")))
    else:
        print("Aucune correspondance. Consulter memoire/par-sens.md ou memoire/par-mots.md.")


RECHERCHE_PAR_LE_SENS = "Voir acces-rapide/README.md pour la recherche locale."


if __name__ == "__main__":
    main()
