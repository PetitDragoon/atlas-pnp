"""Registre transactionnel des cycles de recherche. Python 3.10 et SQLite."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
from datetime import datetime, timezone


PHASES = {
    1: ("Définition", ("spec",)),
    2: ("Bibliographie", ("litterature",)),
    3: ("Décomposition", ("carte",)),
    4: ("Exploration indépendante", ("exploration-a", "exploration-b", "exploration-c")),
    5: ("Confrontation", ("confrontation",)),
    6: ("Démonstration et calcul", ("demonstration", "experience")),
    7: ("Critique et formalisation", ("critique", "formalisation")),
    8: ("Audit et décision", ("audit",)),
}
EXPLORATIONS = PHASES[4][1]
# Version du protocole, fixée à la création du cycle. Un cycle sans version suit le protocole 1.
# Protocole 2 (décision de l’auteur, 2 décembre 2026) : l’explorateur C part de l’énoncé seul dès la
# phase 2, en parallèle du bibliothécaire, et son rapport reste scellé jusqu’à la confrontation.
# La confrontation est précédée d’une seconde recherche faite avec les mots de C (« recherche-c »).
# Protocole 3 (décision de la direction, 11 décembre 2026) : tout le protocole 2, plus deux dépôts
# facultatifs. « propositions-N » (génération libre d’idées, un dépôt par générateur, phases 2 ou 3,
# jamais lu par C) et « recuperation » (lecture indépendante des arguments abandonnés, phase 5, avant
# la confrontation, exigée par celle-ci dès qu’un dépôt de propositions existe).
PROTOCOLE_COURANT = 3
PROTOCOLES = (1, 2, 3)
PHASES_PROTOCOLE = {2: {5: ("Confrontation", ("recherche-c", "confrontation"))}}
PHASES_PROTOCOLE[3] = dict(PHASES_PROTOCOLE[2])
ANTICIPABLES = {2: {"exploration-c": (2, 3)}}
ANTICIPABLES[3] = dict(ANTICIPABLES[2])
# Le registre fige un seul dépôt par cycle et par genre (clé primaire cycle, type) : un générateur
# reçoit donc un genre numéroté. Trois générateurs au plus par cycle.
GENERATEURS = 3
PROPOSITIONS = tuple(f"propositions-{n}" for n in range(1, GENERATEURS + 1))
# Dépôts facultatifs : genre → phases où il peut être déposé.
FACULTATIFS = {3: {**{p: (2, 3) for p in PROPOSITIONS}, "recuperation": (5,)}}
CHAMPS_PROPOSITION = ("Transformation", "Mécanisme", "Hypothèse décisive", "Conséquence vérifiable",
                      "Expérience d'invalidation")
NOMBRE_PROPOSITIONS = (10, 20)
RUBRIQUES_RECUPERATION = ("Lemme récupérable", "Transformation réutilisable", "Hypothèse inutilement restrictive",
                          "Contre-exemple généralisable", "Résultat secondaire autonome", "Combinaison de deux échecs")
CONSIGNE_PROPOSITIONS = (
    "Facultatif, après le gel de spec et avant la phase 4 : de 10 à 20 propositions, chacune sous un intertitre "
    "« ### P<n> », avec les cinq champs « " + " — », « ".join(CHAMPS_PROPOSITION) + " — ». Un dépôt par "
    "générateur (" + ", ".join(PROPOSITIONS) + "), d’un auteur distinct de C ; C ne lit jamais les propositions."
)
CONSIGNE_RECUPERATION = (
    "Lecture indépendante des arguments abandonnés, avant la confrontation, par un auteur distinct des trois "
    "explorations et des propositions. Six rubriques, chacune pouvant dire « aucun » : "
    + ", ".join("« ## " + r + " »" for r in RUBRIQUES_RECUPERATION) + "."
)
# Mobilisation exceptionnelle (décision du 11 décembre 2026) : une proposition motivée, décidée par
# l’auteur du carnet ; une seule mobilisation accordée et ouverte à la fois dans le laboratoire.
CRITERES_MOBILISATION = ("hypothèse centrale levée", "obstacle collectif réduit", "résultat inattendu résistant",
                         "théorème devenu applicable", "résultat autonome original",
                         "expérience départageant deux conjectures")
DECISIONS_MOBILISATION = {"accordee": "accordée", "refusee": "refusée"}
# Utilité de la mémoire (chantier 6) : chaque fois qu’un résultat retrouvé dans le second cerveau a servi.
NIVEAUX_MEMOIRE = ("proximité sémantique", "analogie plausible", "transfert démontré", "transfert décisif")
EFFETS_MEMOIRE = ("a modifié une démonstration", "a évité une exploration déjà menée", "a fourni un contre-exemple",
                  "a permis d'appliquer un théorème extérieur", "a ouvert une transformation entre disciplines",
                  "a changé une décision de recherche", "aucun effet")
VERDICT_IDEE_ABSENTE = "non retrouvée après la seconde recherche"
VERDICTS_RECHERCHE_C = ("déjà dans le carnet", "retrouvée par la bibliographie",
                        "non retrouvée après la seconde recherche")
# Ce que l’idée de C est devenue dans le résultat, noté par la direction après la confrontation
# (décision de l’auteur, 3 décembre 2026). Avec le verdict de la seconde recherche, cela mesure,
# cycle après cycle, ce que rapporte l’isolement de C.
USAGES_IDEE_C = ("retenue", "en partie", "écartée", "non évaluable")
CONSIGNE_RECHERCHE_C = (
    "Après ouverture des trois rapports, refaire une recherche dans le carnet et la littérature avec "
    "les mots de C si la bibliographie n’a pas retrouvé son idée. Le dépôt donne les requêtes tapées "
    "et ce qu’elles ont rendu, une ligne « Verdict — » parmi : " + ", ".join(VERDICTS_RECHERCHE_C)
    + ", et une ligne « Test — » qui dit comment juger la valeur de l’idée."
)
# Causes d’arrêt et de réfutation, liste fermée (reprise des motifs d’abandon de pequalnp.com, complétée).
CAUSES = {
    "barriere-relativisation": "barrière de relativisation",
    "barriere-preuves-naturelles": "barrière des preuves naturelles",
    "barriere-algebrisation": "barrière d’algébrisation",
    "contre-exemple": "contre-exemple",
    "enonce-semble-faux": "énoncé qui semble faux",
    "hypothese-trop-faible": "hypothèse trop faible",
    "lemme-manquant": "lemme manquant",
    "question-mal-posee": "question mal posée",
    "deja-connu": "déjà connu dans la littérature",
    "cout": "coût ou temps",
    "autre": "autre",
}
COMPARAISON_LITTERATURE = (
    "Compare l’objectif au théorème connu le plus général pertinent. Cite sa source précise, "
    "énonce ses hypothèses et traduis-les dans le modèle du cycle. Donne la dérivation de "
    "l’objectif ou la première implication qui manque. Si aucun antécédent pertinent n’est "
    "identifié, indique les sources examinées et la question restée sans réponse."
)
CRITIQUE_PORTEE = (
    "Pour un résultat local, relève les hypothèses du générateur ou de la famille que la "
    "preuve utilise réellement et indique à quelle étape. Si possible, retire une hypothèse "
    "et donne une preuve plus générale, un contre-exemple ou un cas extérieur à la famille. "
    "Précise quelles garanties se transfèrent, en examinant séparément la conclusion, le "
    "coût et la découverte de la structure lorsqu’ils interviennent. Distingue ce qui est "
    "prouvé, testé sur un cas ou encore ouvert. Une portée limitée à la famille est une "
    "conclusion recevable."
)
CONSIGNES_DEPOTS = {"litterature": COMPARAISON_LITTERATURE, "critique": CRITIQUE_PORTEE,
                    "recherche-c": CONSIGNE_RECHERCHE_C, "recuperation": CONSIGNE_RECUPERATION}
CONTROLES = ("Source", "Logique", "Hypothèses", "Contre-exemple", "Formalisation", "Correspondance")
AXIOMES = {"propext", "Classical.choice", "Quot.sound"}
NOYAUX = Path(__file__).resolve().parent / "06_LEAN" / "noyaux.json"
FICHIERS_VALIDES = {
    "spec": "enonce.md", "demonstration": "demonstration.md",
    "source-lean": "preuve.lean", "journal-lean": "verification.json",
    "critique": "critique.md", "formalisation": "formalisation.md", "audit": "audit.md",
}
SCHEMA = """
CREATE TABLE IF NOT EXISTS cycles(
 id INTEGER PRIMARY KEY, titre TEXT NOT NULL, phase INTEGER NOT NULL DEFAULT 1,
 clos INTEGER NOT NULL DEFAULT 0, niveau INTEGER, decision TEXT);
CREATE TABLE IF NOT EXISTS depots(
 cycle INTEGER NOT NULL REFERENCES cycles(id), type TEXT NOT NULL, auteur TEXT NOT NULL,
 contenu TEXT NOT NULL, empreinte TEXT NOT NULL, PRIMARY KEY(cycle,type));
CREATE TABLE IF NOT EXISTS evenements(
 id INTEGER PRIMARY KEY, cycle INTEGER NOT NULL REFERENCES cycles(id), instant TEXT NOT NULL,
 nature TEXT NOT NULL, auteur TEXT NOT NULL, contenu TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS hypotheses(
 id INTEGER PRIMARY KEY, cycle INTEGER NOT NULL REFERENCES cycles(id), titre TEXT NOT NULL,
 auteur TEXT NOT NULL, origine TEXT NOT NULL, etat TEXT NOT NULL DEFAULT 'non-verifiee');
CREATE TRIGGER IF NOT EXISTS journal_update BEFORE UPDATE ON evenements
 BEGIN SELECT RAISE(ABORT,'journal en ajout seul'); END;
CREATE TRIGGER IF NOT EXISTS journal_delete BEFORE DELETE ON evenements
 BEGIN SELECT RAISE(ABORT,'journal en ajout seul'); END;
CREATE TRIGGER IF NOT EXISTS depot_update BEFORE UPDATE ON depots
 BEGIN SELECT RAISE(ABORT,'dépôt figé'); END;
CREATE TRIGGER IF NOT EXISTS depot_delete BEFORE DELETE ON depots
 BEGIN SELECT RAISE(ABORT,'dépôt figé'); END;
"""
# Ajouts du 11 décembre 2026, additifs et idempotents : nouvelles tables seulement.
SCHEMA += """
CREATE TABLE IF NOT EXISTS mobilisations(
 id INTEGER PRIMARY KEY, cycle INTEGER NOT NULL REFERENCES cycles(id), auteur TEXT NOT NULL,
 critere TEXT NOT NULL, objectif TEXT NOT NULL, budget INTEGER NOT NULL CHECK(budget > 0),
 arret TEXT NOT NULL, proposee TEXT NOT NULL,
 statut TEXT NOT NULL DEFAULT 'proposée' CHECK(statut IN ('proposée','accordée','refusée','close')),
 decideur TEXT, motif_decision TEXT, decidee TEXT, cloture_par TEXT, bilan TEXT, cloturee TEXT);
CREATE UNIQUE INDEX IF NOT EXISTS mobilisation_ouverte_unique ON mobilisations(statut) WHERE statut='accordée';
CREATE TRIGGER IF NOT EXISTS mobilisation_delete BEFORE DELETE ON mobilisations
 BEGIN SELECT RAISE(ABORT,'mobilisation conservée'); END;
CREATE TRIGGER IF NOT EXISTS mobilisation_proposition_figee
 BEFORE UPDATE OF id, cycle, auteur, critere, objectif, budget, arret, proposee ON mobilisations
 BEGIN SELECT RAISE(ABORT,'proposition de mobilisation figée'); END;
CREATE TABLE IF NOT EXISTS memoire_utile(
 id INTEGER PRIMARY KEY, cycle INTEGER NOT NULL REFERENCES cycles(id), instant TEXT NOT NULL,
 auteur TEXT NOT NULL, fiche TEXT NOT NULL, requete TEXT NOT NULL, niveau TEXT NOT NULL,
 effet TEXT NOT NULL, piece TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS idees_c_absentes(
 id INTEGER PRIMARY KEY, cycle INTEGER NOT NULL REFERENCES cycles(id), instant TEXT NOT NULL,
 auteur TEXT NOT NULL, resume TEXT NOT NULL);
CREATE TRIGGER IF NOT EXISTS memoire_utile_update BEFORE UPDATE ON memoire_utile
 BEGIN SELECT RAISE(ABORT,'mesure en ajout seul'); END;
CREATE TRIGGER IF NOT EXISTS memoire_utile_delete BEFORE DELETE ON memoire_utile
 BEGIN SELECT RAISE(ABORT,'mesure en ajout seul'); END;
CREATE TRIGGER IF NOT EXISTS idees_c_absentes_update BEFORE UPDATE ON idees_c_absentes
 BEGIN SELECT RAISE(ABORT,'idée conservée en ajout seul'); END;
CREATE TRIGGER IF NOT EXISTS idees_c_absentes_delete BEFORE DELETE ON idees_c_absentes
 BEGIN SELECT RAISE(ABORT,'idée conservée en ajout seul'); END;
"""


def protocole(base, cycle):
    ligne = base.execute("SELECT contenu FROM evenements WHERE cycle=? AND nature='creation' ORDER BY id LIMIT 1",
                         (cycle,)).fetchone()
    return json.loads(ligne[0]).get("protocole", 1) if ligne else 1


def phases(version):
    return {**PHASES, **PHASES_PROTOCOLE.get(version, {})}


def anticipable(version, genre, phase):
    """Dépôt permis avant sa phase : C commence dès que l’énoncé est figé (protocole 2)."""
    return phase in ANTICIPABLES.get(version, {}).get(genre, ())


def facultatif(version, genre, phase):
    """Dépôt facultatif permis à cette phase (protocole 3 : propositions et récupération)."""
    return phase in FACULTATIFS.get(version, {}).get(genre, ())


def apostrophes(texte):
    return texte.replace("\u2019", "'")


def controler_propositions(texte):
    lignes = [apostrophes(l) for l in texte.splitlines()]
    debuts = [(i, m[1]) for i, l in enumerate(lignes) if (m := re.match(r"###\s+P(\d+)\b", l.strip()))]
    bas, haut = NOMBRE_PROPOSITIONS
    exiger(bas <= len(debuts) <= haut,
           f"propositions : de {bas} à {haut} propositions, chacune sous un intertitre « ### P<n> » "
           f"({len(debuts)} trouvées).")
    numeros = [n for _, n in debuts]
    exiger(len(set(numeros)) == len(numeros), "propositions : chaque intertitre « ### P<n> » porte un numéro distinct.")
    motifs = {c: re.compile(r"(?:[-*]\s+)?(?:\*\*)?" + re.escape(apostrophes(c)) + r"\s*(?:\*\*)?\s*—(.*)")
              for c in CHAMPS_PROPOSITION}
    for (debut, numero), (fin, _) in zip(debuts, [*debuts[1:], (len(lignes), None)]):
        bloc = [l.strip() for l in lignes[debut + 1:fin]]
        reperes = {}
        for j, ligne in enumerate(bloc):
            for champ, motif in motifs.items():
                if motif.fullmatch(ligne):
                    reperes.setdefault(champ, []).append(j)
        for champ in CHAMPS_PROPOSITION:
            exiger(len(reperes.get(champ, [])) == 1,
                   f"propositions : P{numero} doit contenir une seule ligne « {champ} — ».")
        positions = sorted(j for js in reperes.values() for j in js)
        for champ in CHAMPS_PROPOSITION:
            j = reperes[champ][0]
            suite = next((k for k in positions if k > j), len(bloc))
            contenu = motifs[champ].fullmatch(bloc[j])[1].strip() + "".join(bloc[j + 1:suite])
            exiger(contenu.strip(), f"propositions : le champ « {champ} — » de P{numero} est vide.")


def controler_recuperation(texte):
    lignes = texte.splitlines()
    titres = [(i, l.strip()[3:].strip()) for i, l in enumerate(lignes) if l.strip().startswith("## ")]
    for rubrique in RUBRIQUES_RECUPERATION:
        indices = [i for i, t in titres if t == rubrique]
        exiger(len(indices) == 1, f"recuperation : une seule rubrique « ## {rubrique} » (elle peut dire « aucun »).")
        fin = next((i for i, _ in titres if i > indices[0]), len(lignes))
        exiger(any(l.strip() for l in lignes[indices[0] + 1:fin]),
               f"recuperation : la rubrique « ## {rubrique} » est vide ; écrire « aucun » s’il n’y a rien.")


def controler_contenu(version, genre, texte, depots):
    if version < 2:
        return
    if version >= 3:
        if genre in PROPOSITIONS:
            controler_propositions(texte)
        if genre == "recuperation":
            exiger("confrontation" not in depots, "La récupération se dépose avant la confrontation.")
            controler_recuperation(texte)
        if genre == "confrontation" and any(p in depots for p in PROPOSITIONS):
            exiger("recuperation" in depots, "Des propositions ont été déposées : déposer d’abord recuperation, "
                   "la lecture indépendante des arguments abandonnés.")
    if genre == "recherche-c":
        verdicts = [l.split("—", 1)[1].strip().rstrip(".") for l in texte.splitlines()
                    if l.strip().startswith("Verdict —")]
        exiger(len(verdicts) == 1 and verdicts[0] in VERDICTS_RECHERCHE_C,
               "recherche-c : une ligne « Verdict — » parmi : " + ", ".join(VERDICTS_RECHERCHE_C) + ".")
        exiger(any(l.strip().startswith("Test —") and l.split("—", 1)[1].strip() for l in texte.splitlines()),
               "recherche-c : une ligne « Test — » qui dit comment juger la valeur de l’idée de C.")
    if genre == "confrontation":
        exiger("recherche-c" in depots, "Déposer d’abord recherche-c, la seconde recherche avec les mots de C.")
        exiger(any(l.strip() == "## Idée de C" for l in texte.splitlines()),
               "La confrontation reprend la seconde recherche dans une rubrique « ## Idée de C ».")


def exiger(condition, message):
    if not condition:
        raise ValueError(message)


def identifiant(texte, prefixe):
    motif = re.fullmatch(prefixe + r"-(\d{4,})", texte)
    exiger(motif, f"Identifiant attendu : {prefixe}-0001")
    return int(motif[1])


def empreinte(texte):
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def empreinte_fichier(chemin):
    h = hashlib.sha256()
    with Path(chemin).open("rb") as fichier:
        for bloc in iter(lambda: fichier.read(1024 * 1024), b""):
            h.update(bloc)
    return h.hexdigest()


def document(chemin):
    # Conserver également CRLF et dernier saut de ligne dans le reçu SHA-256.
    texte = Path(chemin).read_bytes().decode("utf-8")
    exiger(texte.strip(), f"Document vide : {chemin}")
    return texte


def journal(base, cycle, nature, auteur, **details):
    base.execute("INSERT INTO evenements(cycle,instant,nature,auteur,contenu) VALUES(?,?,?,?,?)",
                 (cycle, datetime.now(timezone.utc).isoformat(), nature, auteur,
                  json.dumps(details, ensure_ascii=False, sort_keys=True)))


def publier_carte(racine):
    from carte.actualiser import actualiser_si_presente

    try:
        actualiser_si_presente(racine)
    except (OSError, sqlite3.Error, ValueError, KeyError, TypeError, AttributeError) as erreur:
        # La mutation scientifique est déjà validée. Ne pas inciter à la rejouer.
        print(f"Registre enregistré. Copie de la carte à régénérer : {erreur}",
              file=sys.stderr)


def provenances_depots(base, cycle):
    traces = {}
    for (contenu,) in base.execute("SELECT contenu FROM evenements WHERE cycle=? AND nature='depot'",
                                   (cycle,)):
        recu = json.loads(contenu)
        traces[recu["type"]] = recu.get("provenance", {})
    return traces


def provenance_ancienne(base, cycle, genre, auteur, sha256):
    """Rapprocher en lecture un ancien reçu et la clôture de la même mission."""
    ligne = base.execute("""
        SELECT f.contenu
        FROM evenements d
        JOIN evenements f ON f.id=(SELECT min(id) FROM evenements WHERE id>d.id)
            AND f.cycle=d.cycle AND f.nature='appel-termine' AND f.auteur=d.auteur
            AND json_extract(f.contenu,'$.resultat')='depose' AND json_extract(f.contenu,'$.poste')=:genre
        JOIN evenements r ON r.id=json_extract(f.contenu,'$.reservation') AND r.id<d.id
            AND json_type(f.contenu,'$.reservation')='integer'
            AND r.cycle=d.cycle AND r.nature='appel-reserve' AND json_extract(r.contenu,'$.poste')=:genre
        WHERE d.cycle=:cycle AND d.nature='depot' AND d.auteur=:auteur
            AND json_type(d.contenu,'$.provenance') IS NULL
            AND json_extract(d.contenu,'$.type')=:genre AND json_extract(d.contenu,'$.sha256')=:sha256
            AND NOT EXISTS (
                SELECT 1 FROM evenements autre WHERE autre.cycle=d.cycle AND autre.id!=f.id
                    AND autre.nature='appel-termine' AND (json_extract(autre.contenu,'$.reservation')=r.id
                    OR (json_extract(autre.contenu,'$.poste')=:genre AND json_extract(autre.contenu,'$.resultat')='depose')))
    """, dict(cycle=cycle, genre=genre, auteur=auteur, sha256=sha256)).fetchone()
    if not ligne:
        return {}
    fin = json.loads(ligne[0])
    trace = {"reservation": fin["reservation"], "liaison": "journal-consecutif"}
    mesures = fin.get("mesures")
    if isinstance(mesures, dict):
        for cle in ("session", "modele_rapporte"):
            valeur = mesures.get(cle)
            if isinstance(valeur, str) and valeur.strip():
                trace[cle] = valeur.strip()
    return trace


def lire_provenance(base, cycle, genre):
    depot = base.execute("SELECT auteur,empreinte FROM depots WHERE cycle=? AND type=?", (cycle, genre)).fetchone()
    exiger(depot, "Dépôt absent.")
    auteur, sha256 = depot
    trace = provenances_depots(base, cycle).get(genre, {})
    if not trace:
        trace = provenance_ancienne(base, cycle, genre, auteur, sha256)
    reservation = trace.get("reservation")
    paquet = None
    if reservation is not None:
        ligne = base.execute("SELECT contenu FROM evenements WHERE id=? AND cycle=? AND nature='appel-reserve'",
                             (reservation, cycle)).fetchone()
        exiger(ligne, "Réservation du dépôt introuvable.")
        paquet = json.loads(ligne[0])
        exiger(paquet["poste"] == genre, "La réservation désigne un autre poste.")
    recu = dict(type=genre, sha256=sha256, auteur=auteur, session=trace.get("session"),
                modele_rapporte=trace.get("modele_rapporte"), reservation=reservation, paquet=paquet)
    if "liaison" in trace:
        recu["liaison"] = trace["liaison"]
    return json.dumps(recu, ensure_ascii=False, indent=2)


def depot(base, cycle, genre, auteur, texte, provenance=None):
    ancien = base.execute("SELECT auteur,empreinte FROM depots WHERE cycle=? AND type=?",
                          (cycle, genre)).fetchone()
    h = empreinte(texte)
    if ancien:
        exiger(tuple(ancien) == (auteur, h), f"Dépôt {genre} déjà figé avec un autre contenu ou auteur.")
        if provenance:
            exiger(provenances_depots(base, cycle).get(genre) == provenance,
                   f"Provenance du dépôt {genre} déjà figée avec d’autres indications.")
        return
    base.execute("INSERT INTO depots VALUES(?,?,?,?,?)", (cycle, genre, auteur, texte, h))
    details = {"type": genre, "sha256": h}
    if provenance:
        details["provenance"] = provenance
    journal(base, cycle, "depot", auteur, **details)


def provenance_saisie(args):
    provenance = {}
    for cle in ("session", "modele_rapporte"):
        valeur = getattr(args, cle, None)
        if valeur is not None:
            exiger(isinstance(valeur, str) and valeur.strip(), f"Valeur vide pour {cle}.")
            provenance[cle] = valeur.strip()
    reservation = getattr(args, "reservation", None)
    if reservation is not None:
        provenance["reservation"] = reservation
    return provenance


def liste_depots(base, cycle):
    return {d["type"]: d for d in base.execute("SELECT * FROM depots WHERE cycle=? ORDER BY rowid",
                                                (cycle,))}


def meme_auteur(nom, candidats):
    return nom.casefold() in {c.casefold() for c in candidats}


def interdits_protocole_3(genre):
    """Auteurs à écarter au protocole 3, en plus des règles du protocole 2."""
    if genre == "exploration-c":
        return PROPOSITIONS  # C ne voit jamais les propositions : il n’en écrit pas non plus.
    if genre in PROPOSITIONS:
        return ("exploration-c", *PROPOSITIONS)  # un dépôt par générateur
    if genre == "recuperation":
        return (*EXPLORATIONS, *PROPOSITIONS)
    return ()


def verifier_auteur(genre, auteur, depots, session=None, provenances=None, version=1):
    if version >= 3 and interdits_protocole_3(genre):
        verifier_auteur_parmi(genre, auteur, interdits_protocole_3(genre), depots, session, provenances)
    if genre in EXPLORATIONS:
        interdits = EXPLORATIONS
        if version >= 2 and genre == "exploration-c":
            # C part dans un contexte neuf : ni bibliothécaire, ni analyste, ni auteur de la seconde recherche.
            interdits += ("litterature", "carte", "recherche-c")
    elif version >= 2 and genre in ("litterature", "carte", "recherche-c"):
        interdits = ("exploration-c",)
    elif genre == "demonstration":
        interdits = ("confrontation", "cible-lean")
    elif genre in ("critique", "formalisation"):
        autre = "critique" if genre == "formalisation" else "formalisation"
        interdits = (*EXPLORATIONS, "confrontation", "demonstration", "experience", autre, "cible-lean")
        if genre == "critique":
            interdits += ("source-lean", "journal-lean")
    elif genre == "audit":
        interdits = tuple(depots)
    else:
        return
    verifier_auteur_parmi(genre, auteur, interdits, depots, session, provenances)


def verifier_auteur_parmi(genre, auteur, interdits, depots, session=None, provenances=None):
    presents = [t for t in interdits if t in depots and t != genre]
    auteurs = (depots[t]["auteur"] for t in presents)
    exiger(not meme_auteur(auteur, auteurs), f"Une contribution indépendante est requise pour {genre}.")
    if session and provenances:
        for t in presents:
            exiger(provenances.get(t, {}).get("session") != session,
                   f"La même session est indiquée pour {t} et {genre}, deux rôles qui doivent être distincts.")


def bilan_general_manquant(base, cycle):
    portee = base.execute("""
        SELECT json_extract(contenu,'$.portee') FROM evenements
        WHERE cycle=? AND nature='ouverture-piste' ORDER BY id DESC LIMIT 1
    """, (cycle,)).fetchone()
    if not portee or portee[0] != "generale":
        return False
    # L’audit est figé. Son dépôt doit précéder le bilan utilisé pour décider.
    bilan = base.execute("""
        SELECT 1 FROM evenements WHERE cycle=:cycle AND nature='bilan-scientifique'
        AND id > (SELECT max(id) FROM evenements WHERE cycle=:cycle AND nature='depot'
                  AND json_extract(contenu,'$.type')='audit') LIMIT 1
    """, {"cycle": cycle}).fetchone()
    return bilan is None


def etat(base, cycle):
    ligne = base.execute("SELECT * FROM cycles WHERE id=?", (cycle,)).fetchone()
    exiger(ligne, "Cycle inconnu.")
    phase = ligne["phase"]
    version = protocole(base, cycle)
    noms = list(liste_depots(base, cycle))
    libelle, attendus = phases(version)[phase]
    manquants = [t for t in attendus if t not in noms]
    anticipables = [t for t in ANTICIPABLES.get(version, {}) if anticipable(version, t, phase) and t not in noms]
    if phase == 5 and "cible-lean" not in noms:
        orientation = base.execute(
            "SELECT contenu FROM evenements WHERE cycle=? AND nature='orientation' ORDER BY id DESC LIMIT 1",
            (cycle,),
        ).fetchone()
        if orientation and json.loads(orientation[0])["plan"].get("niveau_vise") == 4:
            manquants.append("cible-lean")
    supplement = {}
    if version >= 3:
        # Récupération exigée par la confrontation dès qu’un dépôt de propositions existe.
        if (phase == 5 and any(p in noms for p in PROPOSITIONS) and "recuperation" not in noms
                and "confrontation" not in noms):
            manquants.insert(manquants.index("confrontation") if "confrontation" in manquants else len(manquants),
                             "recuperation")
        supplement["facultatifs"] = [t for t in FACULTATIFS[version] if facultatif(version, t, phase)
                                     and t not in noms and t not in manquants
                                     and not (t == "recuperation" and "confrontation" in noms)]
    return dict(cycle=f"CYC-{cycle:04d}", titre=ligne["titre"], phase=phase, protocole=version,
                libelle=libelle, depots=noms, manquants=manquants, anticipables=anticipables,
                consignes={t: CONSIGNES_DEPOTS[t] for t in manquants if t in CONSIGNES_DEPOTS},
                bilan_general_requis=not ligne["clos"] and phase == 8 and "audit" in noms
                and bilan_general_manquant(base, cycle),
                clos=bool(ligne["clos"]), niveau=ligne["niveau"], decision=ligne["decision"], **supplement)


def consigne_bilan_general(cycle):
    return (f"Après lecture de l’audit, consigner le bilan de l’obstacle général avec "
            f"pilotage.py bilan {cycle} VERDICT MOTIF --effet-reste EFFET --reste-apres TEXTE. "
            "Motiver la suite avec --reorientation si le reste est inchangé ou indéterminé.")


def lignes_facultatifs(info):
    """Protocole 3 : rappeler les dépôts facultatifs encore possibles à cette phase."""
    lignes = []
    propositions = [t for t in info.get("facultatifs", ()) if t in PROPOSITIONS]
    if propositions:
        lignes.append("Facultatif avant la phase 4, jamais lu par C : " + ", ".join(propositions) + ". "
                      + CONSIGNE_PROPOSITIONS)
    if "recuperation" in info.get("facultatifs", ()):
        lignes.append("Facultatif avant la confrontation : recuperation. " + CONSIGNE_RECUPERATION)
    return lignes


def sortie_statut(info, brut):
    if brut:
        return json.dumps(info, ensure_ascii=False)
    etape = f"{info['cycle']} · {info['titre']} · phase {info['phase']}/8 · {info['libelle']}"
    if info["clos"]:
        return etape + f"\nCycle clos · {info['decision']} · niveau {info['niveau']}."
    paralleles = ["À lancer en parallèle, scellé jusqu’à la confrontation : " + ", ".join(info["anticipables"])
                  ] if info.get("anticipables") else []
    facultatifs = lignes_facultatifs(info)
    if info["manquants"]:
        return "\n".join([etape, "À déposer : " + ", ".join(info["manquants"]), *paralleles,
                          *info["consignes"].values(), *facultatifs])
    if info["bilan_general_requis"]:
        return etape + "\n" + consigne_bilan_general(info["cycle"])
    commande = "decider" if info["phase"] == 8 else "avancer"
    return "\n".join([etape + f"\nDépôts requis présents. Prochaine commande : {commande}.", *facultatifs])


def version_autorisee(h):
    manifeste = json.loads(NOYAUX.read_text(encoding="utf-8"))
    exiger(h in manifeste, "Binaire Lean absent du manifeste approuvé.")
    return manifeste[h]


def verifier_version(version, attendue):
    officielle = re.search(r"\bversion ([^, ]+)", version)
    exiger(officielle and (attendue == version or attendue == officielle.group(1)),
           "Version Lean différente du manifeste approuvé.")


def correspondance_lean(executable, dossier, preuve, theoreme, cible, repertoire):
    # Compiler séparément la proposition afin que la preuve ne puisse modifier
    # la résolution de ses noms ou notations. Le parseur attend un terme entier.
    proposition = json.dumps(cible, ensure_ascii=False)
    source_cible = (
        'import Lean\nimport Std\nopen Lean Elab Term\n'
        'elab "pnpCible" : term => do\n'
        f'  match Parser.runParserCategory (← getEnv) `term {proposition} with\n'
        '  | .error msg => throwError msg\n'
        '  | .ok terme => elabTerm terme (some (mkSort .zero))\n'
        'set_option autoImplicit false\nuniverse u v w\n'
        'abbrev PnpPropositionFigee (_ : Type u) (_ : Type v) (_ : Type w) : Prop := pnpCible\n'
    )
    # Les trois témoins maintiennent les univers de la cible arbitraires,
    # même si la déclaration proposée ne traite que les types du niveau zéro.
    attendue = "PnpPropositionFigee PUnit.{u+1} PUnit.{v+1} PUnit.{w+1}"
    controle = (
        'import PnpCible\nimport PnpPreuve\nuniverse u v w\n'
        f'theorem PnpCorrespondance : {attendue} := @{theoreme}\n'
        'open Lean Elab Command in\n'
        'run_cmd\n'
        '  let some (.thmInfo info) := (← getEnv).find? `PnpCorrespondance\n'
        '    | throwError "Déclaration de correspondance absente"\n'
        f'  unless info.value.consumeMData.isConstOf `{theoreme} do\n'
        '    throwError "La preuve attendue est la déclaration seule, sans adaptation."\n'
        '#print axioms PnpCorrespondance\n'
    )
    environnement = os.environ.copy()
    chemins = [str(dossier), str(repertoire)]
    if environnement.get("LEAN_PATH"):
        chemins.append(environnement["LEAN_PATH"])
    environnement["LEAN_PATH"] = os.pathsep.join(chemins)
    for nom, contenu in (("PnpCible", source_cible), ("PnpPreuve", preuve),
                         ("PnpVerification", controle)):
        chemin = dossier / (nom + ".lean")
        chemin.write_text(contenu, encoding="utf-8")
        commande = [executable, "-DwarningAsError=true", "-o", str(chemin.with_suffix(".olean")),
                    str(chemin)]
        # La cible n’importe que les bibliothèques de la distribution homologuée.
        env_module = environnement if nom != "PnpCible" else dict(environnement, LEAN_PATH="")
        resultat = subprocess.run(commande, cwd=dossier, env=env_module, capture_output=True,
                                  text=True, timeout=300)
        exiger(resultat.returncode == 0, f"Lean a refusé {nom} pour la cible figée.\n" +
               (resultat.stdout + resultat.stderr)[-4000:])
    return resultat.stdout


def axiomes_declares(sortie, theoreme):
    motif = r"'" + re.escape(theoreme) + r"' (?:does not depend on any axioms|depends on axioms:\s*\[([^\]]*)\])"
    correspondances = list(re.finditer(motif, sortie))
    exiger(correspondances, "Rapport d’axiomes de la déclaration ciblée absent.")
    dependances = correspondances[-1].group(1) or ""
    axiomes = {a.strip() for a in dependances.split(",") if a.strip()}
    exiger(axiomes <= AXIOMES, "Axiomes non admis : " + ", ".join(sorted(axiomes - AXIOMES)))
    return axiomes


def controle_lean(binaire, source, theoreme, cible=None):
    exiger(re.fullmatch(r"[A-Za-z_][A-Za-z_0-9']*(\.[A-Za-z_][A-Za-z_0-9']*)*", theoreme),
           "Nom Lean qualifié attendu.")
    executable = shutil.which(binaire)
    exiger(executable, f"Binaire Lean introuvable : {binaire}")
    executable = str(Path(executable).resolve())
    h_binaire = empreinte_fichier(executable)
    version_attendue = version_autorisee(h_binaire)
    source = Path(source).resolve()
    texte = document(source)
    version = subprocess.run([executable, "--version"], capture_output=True, text=True,
                             check=True, timeout=30).stdout.strip()
    verifier_version(version, version_attendue)
    with tempfile.TemporaryDirectory(prefix="pnp-lean-") as tmp:
        essai = Path(tmp) / "Controle.lean"
        essai.write_bytes((texte + f"\n#print axioms {theoreme}\n").encode("utf-8"))
        retour = subprocess.run([executable, "-DwarningAsError=true", str(essai)],
                                cwd=source.parent, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True, timeout=300)
    exiger(retour.returncode == 0, "Lean a refusé la preuve.\n" + retour.stdout[-4000:])
    axiomes = axiomes_declares(retour.stdout, theoreme)
    recu = dict(version=version, declaration=theoreme, axiomes=sorted(axiomes),
                sha256=empreinte(texte), sha256_binaire=h_binaire,
                sortie=retour.stdout)
    if cible is not None:
        with tempfile.TemporaryDirectory(prefix="pnp-cible-") as tmp:
            sortie = correspondance_lean(executable, Path(tmp), texte, theoreme, cible, source.parent)
        recu.update(sha256_cible=empreinte(cible), correspondance=sortie)
        axiomes_declares(sortie, "PnpCorrespondance")
    return texte, json.dumps(recu, ensure_ascii=False, indent=2) + "\n"


def controles_audites(contenu):
    for nom in CONTROLES:
        prefixe = nom + " — OK."
        justifications = [ligne[len(prefixe):].strip() for ligne in contenu.splitlines()
                          if ligne.startswith(prefixe)]
        exiger(len(justifications) == 1 and justifications[0],
               f"Attestation motivée manquante ou ambiguë : {nom} — OK. …")


def repertoire_archive(racine, cycle):
    return racine / "05_PROOFS" / "VERIFIED" / f"CYC-{cycle:04d}"


def archive(racine, cycle, depots, creer):
    dossier = repertoire_archive(racine, cycle)
    if creer:
        dossier.mkdir(parents=True, exist_ok=True)
    fichiers = dict(FICHIERS_VALIDES)
    if "cible-lean" in depots:
        fichiers["cible-lean"] = "cible.lean.txt"
    for t, nom in fichiers.items():
        original = depots[t]
        cible = dossier / nom
        if creer and not cible.exists():
            with tempfile.NamedTemporaryFile(dir=dossier, delete=False) as tampon:
                chemin = Path(tampon.name)
                tampon.write(original["contenu"].encode("utf-8"))
            try:
                chemin.chmod(0o444)
                try:
                    os.link(chemin, cible)  # création atomique, sans écrasement
                except FileExistsError:
                    pass
            finally:
                chemin.unlink()
        exiger(cible.is_file() and not cible.is_symlink(), f"Archive absente ou lien : {cible}")
        exiger(empreinte(document(cible)) == original["empreinte"], f"Archive altérée : {cible}")


def verifier(base, racine, cycle):
    resultat = base.execute("PRAGMA integrity_check").fetchone()[0]
    exiger(resultat == "ok", f"Intégrité de la base : {resultat}")
    d = liste_depots(base, cycle)
    recus = {}
    for (j,) in base.execute("SELECT contenu FROM evenements WHERE cycle=? AND nature='depot'",
                             (cycle,)):
        evenement = json.loads(j)
        recus[evenement["type"]] = evenement["sha256"]
    exiger({t: empreinte(v["contenu"]) for t, v in d.items()} == recus ==
           {t: v["empreinte"] for t, v in d.items()}, "Un instantané diffère du journal.")
    info = etat(base, cycle)
    if info["clos"] and info["niveau"] == 4:
        archive(racine, cycle, d, False)
    return f"{len(d)} instantanés contrôlés · journal et archives conformes."


def usage_idee_c(base, cycle):
    ligne = base.execute("SELECT contenu FROM evenements WHERE cycle=? AND nature='usage-idee-c' "
                         "ORDER BY id DESC LIMIT 1", (cycle,)).fetchone()
    return json.loads(ligne[0]) if ligne else None


def bilan_idee_c(base):
    """Une ligne par cycle du protocole 2 : verdict de la seconde recherche et usage de l’idée de C."""
    lignes = ["Cycle | Verdict de la seconde recherche | Usage de l’idée de C | Motif"]
    for (i,) in base.execute("SELECT id FROM cycles ORDER BY id"):
        if etat(base, i)["protocole"] < 2:
            continue
        d = liste_depots(base, i)
        verdict = "—"
        if "recherche-c" in d:
            verdict = next((l.split("—", 1)[1].strip().rstrip(".") for l in d["recherche-c"]["contenu"].splitlines()
                            if l.strip().startswith("Verdict —")), "—")
        usage = usage_idee_c(base, i) or {}
        lignes.append(f"CYC-{i:04d} | {verdict} | {usage.get('usage', '—')} | {usage.get('motif', '—')}")
    return "\n".join(lignes)


def verdict_recherche_c(depots):
    if "recherche-c" not in depots:
        return None
    return next((l.split("—", 1)[1].strip().rstrip(".") for l in depots["recherche-c"]["contenu"].splitlines()
                 if l.strip().startswith("Verdict —")), None)


def texte_requis(valeur, nom):
    exiger(isinstance(valeur, str) and valeur.strip(), f"{nom} requis.")
    return valeur.strip()


def mobilisation_en_cours(base, cycle, statut):
    return base.execute("SELECT * FROM mobilisations WHERE cycle=? AND statut=? ORDER BY id DESC LIMIT 1",
                        (cycle, statut)).fetchone()


def proposer_mobilisation(base, cycle, auteur, args):
    critere = texte_requis(args.critere, "Critère")
    exiger(critere in CRITERES_MOBILISATION, "Critère parmi : " + ", ".join(CRITERES_MOBILISATION) + ".")
    exiger(type(args.budget) is int and args.budget > 0, "Budget : un nombre entier de tokens, strictement positif.")
    objectif, arret = texte_requis(args.objectif, "Objectif"), texte_requis(args.arret, "Critère d’arrêt")
    exiger(mobilisation_en_cours(base, cycle, "proposée") is None,
           f"Une proposition de mobilisation attend déjà la décision pour CYC-{cycle:04d}.")
    instant = datetime.now(timezone.utc).isoformat()
    n = base.execute("INSERT INTO mobilisations(cycle,auteur,critere,objectif,budget,arret,proposee) "
                     "VALUES(?,?,?,?,?,?,?)", (cycle, auteur, critere, objectif, args.budget, arret, instant)).lastrowid
    journal(base, cycle, "mobilisation-proposee", auteur, mobilisation=f"MOB-{n:04d}", critere=critere,
            objectif=objectif, budget_tokens=args.budget, arret=arret)
    return f"MOB-{n:04d} proposée · décision attendue de l’auteur du carnet (labo.py mobilisation-decision)."


def decider_mobilisation(base, cycle, auteur, decision, motif):
    exiger(decision in DECISIONS_MOBILISATION, "Décision : accordee ou refusee.")
    motif = texte_requis(motif, "Motif")
    ligne = mobilisation_en_cours(base, cycle, "proposée")
    exiger(ligne, f"Aucune proposition de mobilisation n’attend de décision pour CYC-{cycle:04d}.")
    exiger(not meme_auteur(auteur, [ligne["auteur"]]),
           "La décision revient à l’auteur du carnet, distinct de l’auteur de la proposition.")
    statut = DECISIONS_MOBILISATION[decision]
    if statut == "accordée":
        ouverte = base.execute("SELECT id, cycle FROM mobilisations WHERE statut='accordée'").fetchone()
        exiger(ouverte is None, "Une mobilisation est déjà accordée et ouverte : "
               f"MOB-{ouverte[0]:04d} (CYC-{ouverte[1]:04d}). La clore d’abord avec labo.py mobilisation-cloture."
               if ouverte else "")
    base.execute("UPDATE mobilisations SET statut=?, decideur=?, motif_decision=?, decidee=? WHERE id=?",
                 (statut, auteur, motif, datetime.now(timezone.utc).isoformat(), ligne["id"]))
    journal(base, cycle, "mobilisation-decision", auteur, mobilisation=f"MOB-{ligne['id']:04d}",
            decision=statut, motif=motif)
    return f"MOB-{ligne['id']:04d} {statut}."


def clore_mobilisation(base, cycle, auteur, bilan):
    bilan = texte_requis(bilan, "Bilan")
    ligne = mobilisation_en_cours(base, cycle, "accordée")
    exiger(ligne, f"Aucune mobilisation accordée et ouverte pour CYC-{cycle:04d}.")
    base.execute("UPDATE mobilisations SET statut='close', cloture_par=?, bilan=?, cloturee=? WHERE id=?",
                 (auteur, bilan, datetime.now(timezone.utc).isoformat(), ligne["id"]))
    journal(base, cycle, "mobilisation-cloture", auteur, mobilisation=f"MOB-{ligne['id']:04d}", bilan=bilan)
    return f"MOB-{ligne['id']:04d} close."


def liste_mobilisations(base):
    lignes = ["Mobilisation | Cycle | Statut | Critère | Budget (tokens) | Objectif | Arrêt | Proposée par | "
              "Décision | Bilan"]
    for m in base.execute("SELECT * FROM mobilisations ORDER BY id"):
        decision = f"{m['decideur']} : {m['motif_decision']}" if m["decideur"] else "—"
        bilan = f"{m['cloture_par']} : {m['bilan']}" if m["cloture_par"] else "—"
        lignes.append(f"MOB-{m['id']:04d} | CYC-{m['cycle']:04d} | {m['statut']} | {m['critere']} | {m['budget']} | "
                      f"{m['objectif']} | {m['arret']} | {m['auteur']} | {decision} | {bilan}")
    if len(lignes) == 1:
        lignes.append("Aucune mobilisation enregistrée.")
    return "\n".join(lignes)


def noter_memoire_utile(base, cycle, auteur, args):
    niveau, effet = apostrophes(args.niveau or ""), apostrophes(args.effet or "")
    exiger(niveau in NIVEAUX_MEMOIRE, "Niveau parmi : " + ", ".join(NIVEAUX_MEMOIRE) + ".")
    exiger(effet in EFFETS_MEMOIRE, "Effet parmi : " + ", ".join(EFFETS_MEMOIRE) + ".")
    valeurs = dict(fiche=texte_requis(args.fiche, "Nom de fiche"), requete=texte_requis(args.requete, "Requête"),
                   niveau=niveau, effet=effet, piece=texte_requis(args.piece, "Pièce"))
    base.execute("INSERT INTO memoire_utile(cycle,instant,auteur,fiche,requete,niveau,effet,piece) "
                 "VALUES(:cycle,:instant,:auteur,:fiche,:requete,:niveau,:effet,:piece)",
                 dict(valeurs, cycle=cycle, auteur=auteur, instant=datetime.now(timezone.utc).isoformat()))
    journal(base, cycle, "memoire-utile", auteur, **valeurs)
    return f"Usage de la mémoire noté : {valeurs['fiche']} · {niveau} · {effet}."


def noter_idee_c_absente(base, cycle, auteur, depots, resume):
    resume = texte_requis(resume, "Résumé de l’idée de C")
    verdict = verdict_recherche_c(depots)
    exiger(verdict == VERDICT_IDEE_ABSENTE,
           f"Une idée de C n’est conservée comme absente du carnet que si recherche-c conclut « {VERDICT_IDEE_ABSENTE} »"
           + (f" (verdict déposé : « {verdict} »)." if verdict else " (recherche-c absente)."))
    base.execute("INSERT INTO idees_c_absentes(cycle,instant,auteur,resume) VALUES(?,?,?,?)",
                 (cycle, datetime.now(timezone.utc).isoformat(), auteur, resume))
    journal(base, cycle, "idee-c-absente", auteur, resume=resume)
    return "Idée de C absente du carnet conservée."


def bilan_memoire(base):
    """Comptes par niveau et par effet, cycle par cycle puis au total, et idées de C absentes du carnet."""
    usages, idees = {}, {}
    for row in base.execute("SELECT cycle, niveau, effet FROM memoire_utile ORDER BY id"):
        usages.setdefault(row["cycle"], []).append((row["niveau"], row["effet"]))
    for row in base.execute("SELECT cycle, resume FROM idees_c_absentes ORDER BY id"):
        idees.setdefault(row["cycle"], []).append(row["resume"])

    def comptes(paires, rang, valeurs, zeros):
        n = {v: sum(1 for p in paires if p[rang] == v) for v in valeurs}
        return " · ".join(f"{v} {c}" for v, c in n.items() if c or zeros) or "—"

    lignes = ["Utilité de la mémoire, par cycle"]
    for cycle in sorted(set(usages) | set(idees)):
        paires = usages.get(cycle, [])
        lignes += [f"CYC-{cycle:04d} · {len(paires)} usage(s) de la mémoire",
                   "  Niveaux : " + comptes(paires, 0, NIVEAUX_MEMOIRE, False),
                   "  Effets : " + comptes(paires, 1, EFFETS_MEMOIRE, False),
                   f"  Idées de C absentes du carnet : {len(idees.get(cycle, []))}"]
        lignes += [f"    - {r}" for r in idees.get(cycle, [])]
    if len(lignes) == 1:
        lignes.append("Aucun usage noté.")
    toutes = [p for ps in usages.values() for p in ps]
    lignes += [f"Total · {len(toutes)} usage(s) sur {len(usages)} cycle(s)",
               "  Niveaux : " + comptes(toutes, 0, NIVEAUX_MEMOIRE, True),
               "  Effets : " + comptes(toutes, 1, EFFETS_MEMOIRE, True),
               f"  Idées de C absentes du carnet : {sum(len(v) for v in idees.values())}"]
    return "\n".join(lignes)


def executer(base, racine, args):
    op = args.action
    auteur = getattr(args, "auteur", "direction").strip()
    exiger(auteur, "Un identifiant d’auteur est requis.")
    if op == "creer":
        exiger(args.titre.strip(), "Un titre est requis.")
        exiger(getattr(args, "protocole", PROTOCOLE_COURANT) in PROTOCOLES, "Protocole inconnu.")
        i = base.execute("INSERT INTO cycles(titre) VALUES(?)", (args.titre,)).lastrowid
        journal(base, i, "creation", auteur, titre=args.titre,
                protocole=getattr(args, "protocole", PROTOCOLE_COURANT))
        return f"CYC-{i:04d}"
    if op == "cycles":
        return "\n".join(sortie_statut(etat(base, row[0]), False) for row in
                         base.execute("SELECT id FROM cycles ORDER BY id"))
    if op == "bilan-c":
        return bilan_idee_c(base)
    if op == "mobilisations":
        return liste_mobilisations(base)
    if op == "bilan-memoire":
        return bilan_memoire(base)
    i = identifiant(args.cycle, "CYC")
    if op == "provenance":
        return lire_provenance(base, i, args.type)
    info = etat(base, i)
    phase = info["phase"]
    d = liste_depots(base, i)
    if op in ("statut", "reprendre"):
        if op == "reprendre" and info["clos"] and info["niveau"] == 4:
            archive(racine, i, d, True)
        return sortie_statut(info, args.json)
    if op == "verifier":
        return verifier(base, racine, i)
    if op == "journal":
        return "\n".join(json.dumps(dict(row), ensure_ascii=False) for row in
                         base.execute("SELECT * FROM evenements WHERE cycle=? ORDER BY id", (i,)))
    if op == "lire":
        exiger(args.type in d, "Dépôt absent.")
        exiger(phase > 4 or args.type not in EXPLORATIONS, "Explorations scellées jusqu’à la confrontation.")
        if args.type in PROPOSITIONS:
            # Protocole 3 : C ne voit jamais les propositions. Elles restent fermées tant que C n’a pas
            # remis son unique rapport, et toujours refusées à l’auteur de exploration-c.
            exiger("exploration-c" in d, "Propositions fermées tant que C n’a pas déposé son rapport : "
                   "C ne lit jamais les propositions.")
            lecteur = getattr(args, "lecteur", None)
            exiger(not lecteur or not meme_auteur(lecteur, [d["exploration-c"]["auteur"]]),
                   "C ne lit jamais les propositions.")
        return d[args.type]["contenu"]
    if op == "hypotheses":
        lignes = base.execute("SELECT * FROM hypotheses WHERE cycle=? ORDER BY id", (i,))
        return "\n".join(json.dumps(dict(row) | {"id": f"HYP-{row['id']:04d}"}, ensure_ascii=False)
                         for row in lignes)
    if op == "usage-c":
        # Permis après la clôture : l’usage final de l’idée se lit souvent au bilan.
        exiger(info["protocole"] >= 2, "L’usage de l’idée de C ne se note qu’au protocole 2.")
        exiger("confrontation" in d, "Noter l’usage de l’idée de C après la confrontation.")
        exiger(args.usage in USAGES_IDEE_C, "Usage parmi : " + ", ".join(USAGES_IDEE_C) + ".")
        exiger(args.motif.strip(), "Motif requis : où l’idée de C sert, ou pourquoi elle est écartée.")
        journal(base, i, "usage-idee-c", auteur, phase=phase, usage=args.usage, motif=args.motif)
        return f"Usage de l’idée de C : {args.usage}."
    # Décision, clôture et mesures restent permises après la clôture du cycle : elles se lisent souvent au bilan.
    if op == "mobilisation-decision":
        return decider_mobilisation(base, i, auteur, args.decision, args.motif)
    if op == "mobilisation-cloture":
        return clore_mobilisation(base, i, auteur, args.bilan)
    if op == "memoire-utile":
        return noter_memoire_utile(base, i, auteur, args)
    if op == "idee-c-absente":
        return noter_idee_c_absente(base, i, auteur, d, args.resume)
    exiger(not info["clos"], "Cycle clos. Ouvrir un nouveau cycle pour toute révision.")
    if op == "mobilisation":
        return proposer_mobilisation(base, i, auteur, args)
    if op == "figer-cible":
        exiger(phase < 6, "La cible doit être figée avant la phase de démonstration.")
        depot(base, i, "cible-lean", auteur, document(args.fichier), provenance_saisie(args))
        return "Cible formelle figée."
    if op == "deposer":
        version = info["protocole"]
        exiger(args.type in phases(version)[phase][1] or anticipable(version, args.type, phase)
               or facultatif(version, args.type, phase),
               f"Le type {args.type} ne correspond pas à la phase {phase}.")
        provenance = provenance_saisie(args)
        verifier_auteur(args.type, auteur, d, provenance.get("session"), provenances_depots(base, i), version)
        controler_contenu(version, args.type, document(args.fichier), d)
        if args.type == "formalisation" and "source-lean" in d:
            exiger(meme_auteur(auteur, [d["source-lean"]["auteur"]]), "Formaliseur différent du reçu Lean.")
        depot(base, i, args.type, auteur, document(args.fichier), provenance)
        return f"Dépôt figé : {args.type}."
    if op == "avancer":
        exiger(phase < 8, "Utiliser decider après l’audit final.")
        exiger(not info["manquants"], "Pièces manquantes : " + ", ".join(info["manquants"]))
        if phase == 3 and (racine / "carte/index.html").is_file():
            ouverture = base.execute(
                "SELECT 1 FROM evenements WHERE cycle=? AND nature='ouverture-piste' LIMIT 1", (i,)
            ).fetchone()
            exiger(ouverture, "Avant les explorations, déclarer la filiation de la carte avec "
                   f"pilotage.py piste CYC-{i:04d} (--suite-de PARENT ou --nouvelle) --critere-arret TEXTE. "
                   "Préciser --portee locale ou generale à la première déclaration sans portée héritée.")
        base.execute("UPDATE cycles SET phase=phase+1 WHERE id=?", (i,))
        journal(base, i, "phase", auteur, phase=phase + 1)
        return sortie_statut(etat(base, i), False)
    if op == "checkpoint":
        mesures = json.loads(args.mesures)
        exiger(isinstance(mesures, dict) and all(type(v) in (int, float) and
               float("-inf") < v < float("inf") for v in mesures.values()), "Mesures numériques JSON attendues.")
        journal(base, i, "checkpoint", auteur, phase=phase, note=args.note, mesures=mesures)
        return "Checkpoint enregistré."
    if op == "hypothese":
        fiche = document(args.fichier)
        index = base.execute("INSERT INTO hypotheses(cycle,titre,auteur,origine) VALUES(?,?,?,?)",
                             (i, args.titre, auteur, fiche)).lastrowid
        code = f"HYP-{index:04d}"
        journal(base, i, "hypothese", auteur, hypothese=code, titre=args.titre,
                etat="non-verifiee", origine=fiche, sha256=empreinte(fiche))
        return code
    if op == "classer":
        index = identifiant(args.hypothese, "HYP")
        courant = base.execute("SELECT etat FROM hypotheses WHERE cycle=? AND id=?", (i, index)).fetchone()
        exiger(courant, "Hypothèse inconnue dans ce cycle.")
        exiger(courant[0] != "rejetee", "Hypothèse rejetée conservée. Documenter toute variante sous un nouvel identifiant.")
        exiger(args.motif.strip(), "Motif requis pour le classement.")
        piece = document(args.piece) if args.piece else None
        base.execute("UPDATE hypotheses SET etat=? WHERE id=?", (args.etat, index))
        journal(base, i, "classement", auteur, hypothese=args.hypothese, ancien=courant[0],
                etat=args.etat, motif=args.motif, piece=piece, sha256=empreinte(piece) if piece else None)
        return f"{args.hypothese} · {args.etat}"
    if op == "controler-lean":
        exiger(phase == 7, "Le contrôle Lean appartient à la phase 7.")
        provenance = provenance_saisie(args)
        verifier_auteur("formalisation", auteur, d, provenance.get("session"), provenances_depots(base, i))
        if "formalisation" in d:
            exiger(meme_auteur(auteur, [d["formalisation"]["auteur"]]), "Formaliseur différent du dépôt.")
        source, recu = controle_lean(args.lean, args.source, args.theoreme,
                                     d["cible-lean"]["contenu"] if "cible-lean" in d else None)
        depot(base, i, "source-lean", auteur, source, provenance)
        depot(base, i, "journal-lean", auteur, recu, provenance)
        return "Preuve contrôlée par Lean et reçu enregistré."
    if op == "decider":
        exiger(phase == 8 and not info["manquants"], "Un audit indépendant de phase 8 est requis.")
        exiger(not meme_auteur(auteur, [d["audit"]["auteur"]]), "La direction et l’audit doivent être distincts.")
        exiger(args.motif.strip(), "Motif scientifique requis.")
        exiger(not info["bilan_general_requis"], consigne_bilan_general(info["cycle"]))
        exiger(info["protocole"] < 2 or usage_idee_c(base, i) is not None,
               f"Noter d’abord ce que l’idée de C est devenue : labo.py usage-c CYC-{i:04d} AUTEUR USAGE MOTIF.")
        if args.niveau == 4:
            exiger("journal-lean" in d and "source-lean" in d, "Un contrôle Lean local est requis au niveau 4.")
            recu = json.loads(d["journal-lean"]["contenu"])
            verifier_version(recu["version"], version_autorisee(recu["sha256_binaire"]))
            exiger(recu["sha256"] == d["source-lean"]["empreinte"],
                   "Le reçu Lean ne correspond pas au source réuni pour l’audit.")
            exiger("cible-lean" in d and recu.get("sha256_cible") == d["cible-lean"]["empreinte"],
                   "La promotion exige une cible formelle figée et contrôlée.")
            audit = d["audit"]["contenu"]
            controles_audites(audit)
            correspondance = next(l for l in audit.splitlines() if l.startswith("Correspondance — OK."))
            exiger(d["cible-lean"]["empreinte"] in correspondance,
                   "L’attestation de correspondance doit citer le SHA-256 de la cible relue.")
        base.execute("UPDATE cycles SET clos=1,niveau=?,decision=? WHERE id=?", (args.niveau, args.decision, i))
        journal(base, i, "decision", auteur, decision=args.decision, niveau=args.niveau, motif=args.motif)
        return f"Cycle clos · {args.decision} · niveau {args.niveau}."
    raise ValueError(f"Action inconnue : {op}")


def arguments():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--racine", type=Path, default=Path(__file__).resolve().parent)
    commandes = p.add_subparsers(dest="action", required=True)

    def commande(nom, description, *champs, cycle=True):
        s = commandes.add_parser(nom, help=description, description=description)
        if cycle:
            s.add_argument("cycle", help="CYC-0001, etc.")
        for champ in champs:
            s.add_argument(champ)
        return s

    commande("creer", "Ouvrir un cycle au stade de la spécification.", "titre", cycle=False).add_argument(
        "--protocole", type=int, choices=PROTOCOLES, default=PROTOCOLE_COURANT,
        help="version du protocole ; 1 ou 2 seulement pour rejouer un cycle ouvert avant le 2 ou le 11 décembre 2026")
    commande("cycles", "Lister les cycles et leur prochaine action.", cycle=False)
    for nom in ("statut", "reprendre"):
        commande(nom, "Afficher la phase et les livrables manquants.").add_argument("--json", action="store_true")
    depot_cmd = commande("deposer", "Figer un rapport UTF-8 dans la phase courante.")
    depot_cmd.add_argument("type", choices=list(dict.fromkeys(
        [t for v in PROTOCOLES for _, types in phases(v).values() for t in types]
        + [t for v in PROTOCOLES for t in FACULTATIFS.get(v, {})])))
    depot_cmd.add_argument("auteur")
    depot_cmd.add_argument("fichier", type=Path)
    cible_cmd = commande("figer-cible", "Figer une proposition Lean autonome avant la phase 6.",
                         "auteur", "fichier")
    commande("avancer", "Ouvrir la phase suivante après réception de ses prérequis.")
    commande("lire", "Restituer un instantané, explorations consultables à partir de la phase 5.", "type").add_argument(
        "--lecteur", help="identifiant du lecteur ; les propositions sont toujours refusées à l’auteur de exploration-c")
    commande("journal", "Lire les événements historiques en JSON par ligne.")
    commande("provenance", "Afficher l’auteur, les indications de session et le paquet du dépôt.", "type")
    commande("verifier", "Recalculer les empreintes et contrôler les copies de preuves.")
    commande("checkpoint", "Consigner une reprise ou une mesure.", "auteur", "note").add_argument("--mesures", default="{}")
    s = commande("usage-c", "Noter ce que l’idée de C est devenue dans le résultat (protocole 2).", "auteur")
    s.add_argument("usage", choices=USAGES_IDEE_C)
    s.add_argument("motif")
    commande("bilan-c", "Tableau des cycles du protocole 2 : verdict de la seconde recherche et usage de l’idée de C.",
             cycle=False)
    s = commande("mobilisation", "Proposer une mobilisation exceptionnelle, soumise à la décision de l’auteur du carnet.",
                 "auteur")
    s.add_argument("--critere", required=True, choices=CRITERES_MOBILISATION)
    s.add_argument("--objectif", required=True)
    s.add_argument("--budget", required=True, type=int, help="budget en tokens")
    s.add_argument("--arret", required=True, help="critère d’arrêt de la mobilisation")
    s = commande("mobilisation-decision", "Enregistrer la décision de l’auteur du carnet sur la mobilisation proposée.",
                 "auteur")
    s.add_argument("decision", choices=tuple(DECISIONS_MOBILISATION))
    s.add_argument("motif")
    commande("mobilisation-cloture", "Clore la mobilisation accordée et ouverte du cycle.", "auteur", "bilan")
    commande("mobilisations", "Lister toutes les mobilisations et leur statut.", cycle=False)
    s = commande("memoire-utile", "Noter qu’un résultat retrouvé dans le second cerveau a servi au cycle.", "auteur")
    s.add_argument("--fiche", required=True)
    s.add_argument("--requete", required=True)
    s.add_argument("--niveau", required=True, help="parmi : " + ", ".join(NIVEAUX_MEMOIRE))
    s.add_argument("--effet", required=True, help="parmi : " + ", ".join(EFFETS_MEMOIRE))
    s.add_argument("--piece", required=True)
    commande("idee-c-absente", "Conserver une idée originale de C absente du carnet (après le verdict "
             f"« {VERDICT_IDEE_ABSENTE} »).", "auteur", "resume")
    commande("bilan-memoire", "Comptes par niveau et par effet de l’utilité de la mémoire, et idées de C absentes.",
             cycle=False)
    commande("hypothese", "Enregistrer une fiche d’hypothèse avec origine et sources.", "auteur", "titre", "fichier")
    commande("hypotheses", "Afficher les hypothèses du cycle avec leur statut.")
    s = commande("classer", "Classer une hypothèse et consigner les objections.", "hypothese", "auteur")
    s.add_argument("etat", choices=("active", "rejetee", "non-verifiee"))
    s.add_argument("motif")
    s.add_argument("--piece", type=Path)
    lean_cmd = commande("controler-lean", "Compiler un source avec le noyau Lean 4 et vérifier les axiomes du théorème.",
                        "auteur", "lean", "source", "theoreme")
    for cmd in (depot_cmd, cible_cmd, lean_cmd):
        cmd.add_argument("--session", help="Identifiant de session rapporté pour cette contribution.")
        cmd.add_argument("--modele-rapporte", help="Modèle rapporté pour cette contribution.")
    s = commande("decider", "Clore le cycle et, au niveau 4, archiver le dossier audité.", "auteur")
    s.add_argument("decision", choices=("poursuivre", "corriger", "abandonner", "expertise"))
    s.add_argument("niveau", type=int, choices=range(5))
    s.add_argument("motif")
    return p.parse_args()


def main():
    args = arguments()
    dossier = args.racine.resolve() / "08_DECISIONS"
    chemin = dossier / "labo.sqlite3"
    base = None
    try:
        if args.action == "provenance":
            base = sqlite3.connect(chemin.as_uri() + "?mode=ro", uri=True, timeout=30)
        else:
            dossier.mkdir(parents=True, exist_ok=True)
            base = sqlite3.connect(chemin, timeout=30)
        base.row_factory = sqlite3.Row
        base.execute("PRAGMA foreign_keys=ON")
        if args.action != "provenance":
            base.executescript(SCHEMA)
        with base:
            # Les lecteurs voient un instantané stable ; les mutations sont sérialisées.
            lectures = {"statut", "reprendre", "lire", "journal", "verifier", "cycles", "hypotheses", "provenance",
                        "bilan-c", "mobilisations", "bilan-memoire"}
            base.execute("BEGIN" if args.action in lectures else "BEGIN IMMEDIATE")
            sortie = executer(base, args.racine.resolve(), args)
        if args.action == "decider" and args.niveau == 4:
            # Un arrêt après le commit peut laisser une projection incomplète. La
            # copie canonique figée dans SQLite permet alors de lancer reprendre.
            i = identifiant(args.cycle, "CYC")
            archive(args.racine.resolve(), i, liste_depots(base, i), True)
    except (ValueError, OSError, sqlite3.Error, subprocess.SubprocessError) as erreur:
        print(f"Erreur : {erreur}", file=sys.stderr)
        return 1
    finally:
        if base is not None:
            base.close()
    if args.action in {"creer", "deposer", "avancer", "figer-cible", "controler-lean", "decider", "reprendre"}:
        publier_carte(args.racine.resolve())
    if args.action == "lire":
        sys.stdout.buffer.write(sortie.encode("utf-8"))
    else:
        print(sortie)
    return 0


if __name__ == "__main__":
    sys.exit(main())
