"""Reconstruire donnees.js depuis le registre et les deux recueils de notices."""

import argparse
import json
import os
import re
import sqlite3
import tempfile
import textwrap
from contextlib import closing
from datetime import date
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit


if os.name == "nt":
    import msvcrt
else:
    import fcntl

CARTE = Path(__file__).resolve().parent
RACINE = CARTE.parent.parent
REGISTRE = RACINE / "laboratoire/08_DECISIONS/labo.sqlite3"
URL_CARTE = "/laboratoire/carte/"
ASSETS = {"index.html": "text/html", "style.css": "text/css", "carte.js": "text/javascript"}


def lire_registre(chemin):
    """Lire les données publiques dans un seul instantané du registre."""
    with closing(sqlite3.connect(chemin.as_uri() + "?mode=ro", uri=True)) as base:
        base.row_factory = sqlite3.Row
        base.execute("BEGIN")
        cycles = base.execute(
            """SELECT c.id, c.titre, c.phase, c.clos, c.niveau, c.decision, s.contenu AS spec
               FROM cycles c LEFT JOIN depots s ON s.cycle=c.id AND s.type='spec'
               ORDER BY c.id"""
        ).fetchall()
        depots = {cycle["id"]: [] for cycle in cycles}
        for cycle, nature in base.execute("SELECT cycle, type FROM depots ORDER BY rowid"):
            depots[cycle].append(nature)
        evenements = {cycle["id"]: {} for cycle in cycles}
        for cycle, nature, contenu in base.execute(
            """SELECT cycle, nature, contenu FROM evenements
               WHERE nature IN ('ouverture-piste', 'bilan-scientifique', 'decision') ORDER BY id"""
        ):
            evenements[cycle][nature] = json.loads(contenu)
    return cycles, depots, evenements


def lire_notices(dossier):
    notices = {}
    for nom in ("recits-a.json", "recits-b.json"):
        fichier = dossier / nom
        if fichier.is_file():
            for notice in json.loads(fichier.read_text(encoding="utf-8")):
                numero = notice["id"]
                if numero in notices:
                    raise ValueError(f"Deux notices pour le cycle {numero} dans {dossier}")
                notices[numero] = notice
    return notices


def axe_du_cycle(titre, notice=None):
    if notice and "axe" in notice:
        axe = notice["axe"]
        if axe not in {"glace", "lampes", "circuits", "sat", "socle"}:
            raise ValueError(f"Axe inconnu pour « {titre} » : {axe}")
        return axe
    sujet = titre.casefold()
    if "glace" in sujet:
        return "glace"
    if "lampe" in sujet or "cercle" in sujet:
        return "lampes"
    if "mcsp" in sujet or "circuit" in sujet:
        return "circuits"
    if any(mot in sujet for mot in ("p = np", "sat", "clause", "parité", "tore")):
        return "sat"
    return "socle"


def direction_du_cycle(titre, notice, declaration=None):
    # Le thème SAT peut servir les deux directions. Seul le mandat détermine le classement.
    prefixe = titre.partition("·")[0].replace(" ", "").casefold()
    explicite = {"p=np": "egalite", "p≠np": "separation"}.get(prefixe)
    direction = (declaration or {}).get("direction") or notice.get("direction") or explicite or "non-renseignee"
    if direction not in {"egalite", "separation", "transversal", "non-renseignee"}:
        raise ValueError(f"Direction inconnue pour « {titre} » : {direction}")
    if explicite and direction != explicite:
        raise ValueError(f"Direction incompatible avec le titre « {titre} »")
    return direction


def liens_du_cycle(numero, notice, cycles_connus):
    parents = notice.get("parents", [])
    liens = notice.get("liens", {})
    if len(set(parents)) != len(parents) or set(liens) != {str(p) for p in parents}:
        raise ValueError(f"Les parents et leurs explications divergent pour le cycle {numero}")
    for parent in parents:
        if parent not in cycles_connus or parent >= numero:
            raise ValueError(f"Filiation invalide pour le cycle {numero} : {parent}")
        lien = liens[str(parent)]
        if lien.get("type") not in {"suite", "methode"} or not lien.get("libelle", "").strip():
            raise ValueError(f"Lien incomplet du cycle {parent} au cycle {numero}")
    return liens


def liens_publies(numero, notice, declaration, cycles_connus):
    editoriaux = liens_du_cycle(numero, notice, cycles_connus)
    if "parents" not in declaration:
        return {str(p): editoriaux[str(p)] for p in notice.get("parents", [])}

    suites = declaration["parents"]
    liens = {}
    for parent in suites:
        cle = str(parent)
        ancien = editoriaux.get(cle, {})
        liens[cle] = ancien if ancien.get("type") == "suite" else {
            "type": "suite", "libelle": f"La direction a déclaré la poursuite de CYC-{parent:04} à l’ouverture."
        }
    for cle, lien in editoriaux.items():
        if lien["type"] == "methode" and cle not in liens:
            liens[cle] = lien
    for cle, libelle in declaration.get("methodes", {}).items():
        if int(cle) not in suites:
            liens[cle] = {"type": "methode", "libelle": libelle}
    parents = [*suites, *(int(cle) for cle in liens if int(cle) not in suites)]
    return liens_du_cycle(numero, {"parents": parents, "liens": liens}, cycles_connus)


def question_de_spec(texte):
    """Choisir une phrase de l'énoncé figé, y compris pour un cycle sans notice."""
    lignes = []
    for ligne in (texte or "").splitlines():
        ligne = ligne.strip()
        if ligne.startswith("#") and ligne.endswith("?"):
            return ligne.lstrip("# ").strip()
        if ligne and not ligne.startswith("#"):
            lignes.append(ligne)
    phrases = re.split(r"(?<=[.?!])\s+", " ".join(lignes))
    for phrase in phrases:
        if phrase.endswith("?"):
            return textwrap.shorten(phrase, width=640, placeholder="…")
    objectifs = ("chercher ", "décider ", "établir ", "déterminer ", "étudier ", "montrer ", "prouver ",
                 "vérifier ")
    phrase = next((p for p in phrases if p.casefold().startswith(objectifs)), phrases[0])
    return textwrap.shorten(phrase, width=640, placeholder="…")


def source_du_cycle(racine, numero, notice, clos, nom_labo="laboratoire"):
    spec = f"{nom_labo}/01_PROBLEM/cycle-{numero:04}/spec.md"
    tableau = f"{nom_labo}/README.md"
    source = notice.get("source")
    sources = []
    if clos:
        sources.extend((f"{nom_labo}/08_DECISIONS/SESSION_REPORTS/CYC-{numero:04}.md",
                        f"{nom_labo}/05_PROOFS/CRITICISM/CYC-{numero:04}-audit.md",
                        f"{nom_labo}/08_DECISIONS/SESSION_REPORTS/CYC-{numero:04}-audit.md"))
    if source and source not in {spec, tableau}:
        if notice.get("resultat"):
            sources.insert(0, source)
        else:
            sources.append(source)
    sources.extend((spec, tableau))
    for source in sources:
        chemin = racine / source
        if chemin.suffix == ".md" and chemin.resolve().is_relative_to(racine) and chemin.is_file():
            return chemin.relative_to(racine).as_posix()
    return ""


def construire_carte(registre, dossier, racine, nom_labo="laboratoire"):
    cycles, depots, evenements = lire_registre(registre)
    notices = lire_notices(dossier)
    fiches = []
    for cycle in cycles:
        numero = cycle["id"]
        titre = cycle["titre"]
        clos = bool(cycle["clos"])
        notice = notices.get(numero, {})
        journal = evenements[numero]
        declaration = journal.get("ouverture-piste", {})
        bilan = journal.get("bilan-scientifique", {})
        motif_decision = journal.get("decision", {}).get("motif", "")
        liens = liens_publies(numero, notice, declaration, depots)
        if clos:
            resultat = (notice.get("resultat") or bilan.get("motif") or bilan.get("conserve")
                        or motif_decision or f"Décision du laboratoire : {cycle['decision']}.")
        elif bilan.get("motif"):
            resultat = "Bilan provisoire. " + bilan["motif"]
        else:
            resultat = "Le cycle est en cours. Le résultat attend la décision de clôture."
        fiches.append({
            "id": numero,
            "titre": notice.get("titre") or titre,
            "titreOfficiel": titre,
            "question": notice.get("question") or question_de_spec(cycle["spec"]) or titre,
            "resultat": resultat,
            "limite": notice.get("limite") or bilan.get("blocage") or bilan.get("ecarte") or "",
            "critereArret": declaration.get("critere_arret", ""),
            "parents": [int(cle) for cle in liens],
            "liens": liens,
            "filiationDocumentee": "parents" in declaration or "parents" in notice,
            "source": source_du_cycle(racine, numero, notice, clos, nom_labo),
            "axe": axe_du_cycle(titre, notice),
            "direction": direction_du_cycle(titre, notice, declaration),
            "niveau": cycle["niveau"],
            "phase": cycle["phase"],
            "clos": clos,
            "decision": cycle["decision"] or "",
            "motifDecision": motif_decision,
            "depots": depots[numero],
        })
    return {"cycles": fiches, "actualise": date.today().isoformat()}


def javascript(donnees):
    return "window.CARTE = " + json.dumps(donnees, ensure_ascii=False, indent=2) + ";\n"


def ecrire(donnees, destination):
    contenu = javascript(donnees)
    if destination.is_file() and destination.read_bytes() == contenu.encode("utf-8"):
        return
    fichier = tempfile.NamedTemporaryFile(
        mode="w", encoding="utf-8", dir=destination.parent, delete=False
    )
    temporaire = Path(fichier.name)
    try:
        with fichier:
            fichier.write(contenu)
        os.replace(temporaire, destination)
    finally:
        temporaire.unlink(missing_ok=True)


def actualiser_si_presente(racine_labo):
    """Publier l'instantané de cette racine après validation d'une transaction."""
    racine_labo = Path(racine_labo).resolve()
    carte = racine_labo / "carte"
    if not (carte / "index.html").is_file():
        return
    # Le répertoire reste le même pendant le remplacement atomique de donnees.js.
    # Deux publications concurrentes acquièrent le verrou AVANT de lire le registre.
    verrou = os.open(carte / ".carte.lock", os.O_RDWR | os.O_CREAT, 0o600) if os.name == "nt" else os.open(carte, os.O_RDONLY)
    try:
        if os.name == "nt":
            msvcrt.locking(verrou, msvcrt.LK_LOCK, 1)
        else:
            fcntl.flock(verrou, fcntl.LOCK_EX)
        registre = racine_labo / "08_DECISIONS/labo.sqlite3"
        donnees = construire_carte(registre, carte, racine_labo.parent, racine_labo.name)
        ecrire(donnees, carte / "donnees.js")
    finally:
        os.close(verrou)


class Apercu(BaseHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        super().end_headers()

    def contenu(self):
        chemin = unquote(urlsplit(self.path).path)
        if chemin.startswith(URL_CARTE):
            nom = chemin[len(URL_CARTE):]
            if nom in ASSETS:
                return ASSETS[nom], (CARTE / nom).read_bytes()
            if nom == "donnees.js":
                donnees = construire_carte(REGISTRE, CARTE, RACINE)
                return "text/javascript", javascript(donnees).encode("utf-8")
        if chemin.endswith(".md"):
            donnees = construire_carte(REGISTRE, CARTE, RACINE)
            for cycle in donnees["cycles"]:
                if chemin == "/" + cycle["source"]:
                    return "text/plain", (RACINE / cycle["source"]).read_bytes()
        raise FileNotFoundError

    def repondre(self, avec_corps):
        try:
            type_mime, corps = self.contenu()
        except FileNotFoundError:
            self.send_error(404)
            return
        except (sqlite3.Error, OSError, ValueError) as erreur:
            self.log_error("Lecture de la carte impossible : %s", erreur)
            self.send_error(503)
            return
        self.send_response(200)
        self.send_header("Content-Type", type_mime + "; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.end_headers()
        if avec_corps:
            self.wfile.write(corps)

    def do_GET(self):
        self.repondre(True)

    def do_HEAD(self):
        self.repondre(False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--servir", action="store_true", help="ouvrir l’aperçu HTTP local")
    parser.add_argument("--port", type=int, default=0, help="port local (0 pour un port libre)")
    args = parser.parse_args()
    if args.servir:
        if not 0 <= args.port <= 65535:
            parser.error("le port doit être compris entre 0 et 65535")
        with ThreadingHTTPServer(("127.0.0.1", args.port), Apercu) as serveur:
            print(f"http://127.0.0.1:{serveur.server_port}{URL_CARTE}index.html", flush=True)
            try:
                serveur.serve_forever()
            except KeyboardInterrupt:
                pass
    else:
        actualiser_si_presente(CARTE.parent)


if __name__ == "__main__":
    main()
