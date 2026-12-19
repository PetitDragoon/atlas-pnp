"""Qualifier, consulter et projeter les affirmations du laboratoire (Python 3.10+)."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import tempfile
from urllib.parse import quote

from labo import CAUSES, EXPLORATIONS, document, empreinte, exiger, identifiant, journal


STATUTS = {
    "etabli": "Fait établi", "reproduit": "Résultat reproduit",
    "candidat": "Résultat nouveau candidat", "conjecture": "Conjecture",
    "refute": "Réfuté", "inconnu": "Inconnu",
}
ORIGINES_RELECTURE = {
    "interne": "interne", "autre-famille": "autre famille de modèles",
    "humain": "humaine", "non-renseignee": "non renseignée",
}
NEGATIF = {
    "temoin": "Témoin", "motif": "Erreur constatée", "detecteur": "Détecté par",
    "portee": "Portée de la réfutation", "reexamen": "Condition de réexamen",
}
# Champs ajoutés le 29 novembre 2026 : la cause est exigée pour toute nouvelle réfutation, « laisse » est facultatif.
NEGATIF_COMPLEMENT = {"cause": "Cause", "laisse": "Ce qu’elle a laissé"}
SCHEMA = """
CREATE TABLE IF NOT EXISTS affirmations(
 id TEXT PRIMARY KEY NOT NULL, enonce TEXT NOT NULL, domaine TEXT NOT NULL,
 cycle INTEGER NOT NULL REFERENCES cycles(id), hypothese INTEGER REFERENCES hypotheses(id),
 origine TEXT, revision_origine INTEGER,
 CHECK ((origine IS NULL) = (revision_origine IS NULL)),
 FOREIGN KEY(origine,revision_origine) REFERENCES qualifications(affirmation,revision));
CREATE TABLE IF NOT EXISTS qualifications(
 affirmation TEXT NOT NULL REFERENCES affirmations(id), revision INTEGER NOT NULL CHECK(revision>0),
 cycle INTEGER NOT NULL REFERENCES cycles(id), instant TEXT NOT NULL, auteur TEXT NOT NULL,
 statut TEXT NOT NULL CHECK(statut IN ('etabli','reproduit','candidat','conjecture','refute','inconnu')),
 justification TEXT NOT NULL, reference TEXT, pieces TEXT NOT NULL, echec TEXT,
 CHECK ((statut='refute') = (echec IS NOT NULL)),
 CHECK (statut!='etabli' OR reference IS NOT NULL),
 PRIMARY KEY(affirmation,revision));
CREATE TABLE IF NOT EXISTS resumes_qualifications(
 affirmation TEXT NOT NULL, revision INTEGER NOT NULL, resume TEXT NOT NULL,
 PRIMARY KEY(affirmation,revision),
 FOREIGN KEY(affirmation,revision) REFERENCES qualifications(affirmation,revision));
CREATE TABLE IF NOT EXISTS pieces_affirmations(
 sha256 TEXT PRIMARY KEY NOT NULL, contenu TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS dependances(
 affirmation TEXT NOT NULL, revision INTEGER NOT NULL,
 depend_de TEXT NOT NULL, depend_de_revision INTEGER NOT NULL,
 instant TEXT NOT NULL, auteur TEXT NOT NULL, motif TEXT NOT NULL,
 CHECK (affirmation != depend_de),
 PRIMARY KEY(affirmation,revision,depend_de,depend_de_revision),
 FOREIGN KEY(affirmation,revision) REFERENCES qualifications(affirmation,revision),
 FOREIGN KEY(depend_de,depend_de_revision) REFERENCES qualifications(affirmation,revision));
"""
for table in ("affirmations", "qualifications", "resumes_qualifications", "pieces_affirmations", "dependances"):
    for operation in ("UPDATE", "DELETE"):
        SCHEMA += (f"CREATE TRIGGER IF NOT EXISTS figer_{table}_{operation} BEFORE {operation} ON {table}"
                   " BEGIN SELECT RAISE(ABORT,'registre en ajout seul'); END;\n")


def texte(valeur, champ):
    exiger(isinstance(valeur, str) and valeur.strip(), f"Texte requis pour {champ}.")
    return valeur.strip()


def champs(objet, permis):
    exiger(isinstance(objet, dict), "Objet JSON attendu.")
    exiger(not (set(objet) - set(permis)), "Champs inconnus : " + ", ".join(sorted(set(objet) - set(permis))))


def ident_aff(valeur):
    exiger(isinstance(valeur, str) and re.fullmatch(r"C-(?:00[1-9]|0[1-9]\d|[1-9]\d{2,})", valeur),
           "Identifiant attendu : C-001, C-010, C-100, etc.")
    return valeur


def cycle_id(valeur):
    return identifiant(texte(valeur, "cycle"), "CYC")


def numero_cycle(i):
    return f"CYC-{i:04d}"


def recu(base, racine, source, figer=False):
    """Vérifier la pièce et distinguer un dépôt gelé d'un fichier du projet."""
    source = texte(source, "pièce")
    if source.startswith("depot:"):
        cycle, sep, genre = source[6:].partition("/")
        exiger(sep and genre, "Pièce attendue : depot:CYC-0001/audit.")
        ligne = base.execute(
            "SELECT d.contenu,d.empreinte,c.phase FROM depots d JOIN cycles c ON c.id=d.cycle "
            "WHERE d.cycle=? AND d.type=?", (cycle_id(cycle), genre)).fetchone()
        exiger(ligne, f"Dépôt absent : {source}")
        exiger(ligne["phase"] > 4 or genre not in EXPLORATIONS, "Exploration encore scellée.")
        h = empreinte(ligne["contenu"])
        exiger(h == ligne["empreinte"], f"Empreinte du dépôt invalide : {source}")
    else:
        chemin = Path(source)
        exiger(not chemin.is_absolute() and ".." not in chemin.parts, "Chemin relatif au projet attendu.")
        projet = racine.parent
        fichier = (projet / chemin).resolve()
        exiger(fichier.is_relative_to(projet) and fichier.is_file(), f"Pièce locale absente ou extérieure : {source}")
        exiger(racine / "03_EXPLORATION" not in fichier.parents,
               "Référencer une exploration par son dépôt gelé après la confrontation.")
        contenu = document(fichier)
        h = empreinte(contenu)
        if figer:
            base.execute("INSERT INTO pieces_affirmations VALUES (?,?) ON CONFLICT(sha256) DO NOTHING",
                         (h, contenu))
    return {"source": source, "sha256": h}


def cible_origine(base, origine):
    if origine is None:
        return None, None
    exiger(isinstance(origine, str) and re.fullmatch(r"C-\d+@[1-9]\d*", origine),
           "Origine attendue : C-001@1.")
    ident, rev = origine.split("@")
    ligne = base.execute("SELECT 1 FROM qualifications WHERE affirmation=? AND revision=?",
                         (ident_aff(ident), int(rev))).fetchone()
    exiger(ligne, f"Version d’origine absente : {origine}")
    return ident, int(rev)


def qualification(base, racine, fiche, cycle, resume_precedent=None, exiger_cause=True):
    champs(fiche, ("statut", "auteur", "justification", "reference", "pieces", "echec", "cycle", "resume"))
    resume = texte(fiche["resume"], "résumé") if "resume" in fiche else resume_precedent
    statut = texte(fiche.get("statut"), "statut")
    exiger(statut in STATUTS, "Statut inconnu : " + statut)
    auteur = texte(fiche.get("auteur"), "auteur")
    justification = texte(fiche.get("justification"), "justification")
    reference = fiche.get("reference")
    if reference is not None or statut == "etabli":
        reference = texte(reference, "référence bibliographique")
    sources = fiche.get("pieces")
    exiger(isinstance(sources, list) and sources, "Au moins une pièce justificative est requise.")
    pieces = [recu(base, racine, src, figer=True) for src in sources]
    exiger(len({p["source"] for p in pieces}) == len(pieces), "Pièce justificative répétée.")
    echec = fiche.get("echec")
    if statut == "refute":
        champs(echec, {**NEGATIF, **NEGATIF_COMPLEMENT})
        cause = echec.get("cause")
        if exiger_cause or cause is not None:
            exiger(cause in CAUSES, "Cause de réfutation attendue parmi : " + ", ".join(CAUSES))
        laisse = echec.get("laisse")
        echec = {cle: texte(echec.get(cle), cle) for cle in NEGATIF} | ({"cause": cause} if cause else {})
        if laisse is not None:
            echec["laisse"] = texte(laisse, "laisse")
    else:
        exiger(echec is None, "Une fiche d’échec exige le statut refute.")
    cycle = cycle_id(fiche["cycle"]) if "cycle" in fiche else cycle
    exiger(base.execute("SELECT 1 FROM cycles WHERE id=?", (cycle,)).fetchone(), "Cycle de qualification inconnu.")
    return dict(cycle=cycle, statut=statut, auteur=auteur, justification=justification,
                reference=reference, pieces=pieces, echec=echec, resume=resume)


def historique(base, ident):
    ident_aff(ident)
    ligne = base.execute("SELECT * FROM affirmations WHERE id=?", (ident,)).fetchone()
    exiger(ligne, f"Affirmation inconnue : {ident}")
    relectures = {}
    for auteur, instant, contenu in base.execute(
        "SELECT auteur,instant,contenu FROM evenements WHERE cycle=? AND nature='relecture' ORDER BY id",
        (ligne["cycle"],)
    ):
        avis = json.loads(contenu)
        if avis["affirmation"] == ident:
            relectures.setdefault(avis["revision"], []).append(avis | {"auteur": auteur, "instant": instant})
    versions = []
    for row in base.execute("SELECT q.*,r.resume FROM qualifications q LEFT JOIN resumes_qualifications r "
                            "USING(affirmation,revision) WHERE q.affirmation=? ORDER BY q.revision", (ident,)):
        q = dict(row)
        if q["resume"] is None:
            del q["resume"]
        q["pieces"] = json.loads(q["pieces"])
        q["echec"] = json.loads(q["echec"]) if q["echec"] else None
        q["relectures"] = relectures.get(q["revision"], [])
        versions.append(q)
    return dict(ligne) | {"versions": versions}


def relire(base, racine, cible, preuve, origine, auteur, resultat, piece):
    ident, revision = cible_origine(base, cible)
    entree = historique(base, ident)
    version = entree["versions"][revision - 1]
    cible_preuve = next((p for p in version["pieces"] if p["sha256"] == preuve), None)
    exiger(cible_preuve,
           "La preuve doit être le SHA-256 d’une pièce figée de cette version.")
    verifier_piece(base, racine, cible_preuve)
    exiger(origine in ORIGINES_RELECTURE, "Origine de relecture inconnue.")
    auteur = texte(auteur, "auteur de la relecture")
    avis = dict(affirmation=ident, revision=revision, preuve_sha256=preuve, origine=origine,
                resultat=texte(resultat, "résultat de la relecture"), piece=recu(base, racine, piece, figer=True))
    if any(r["auteur"] == auteur and all(r[k] == v for k, v in avis.items()) for r in version["relectures"]):
        return
    journal(base, entree["cycle"], "relecture", auteur, **avis)


def ajouter_version(base, ident, revision, q):
    base.execute("INSERT INTO qualifications(affirmation,revision,instant,cycle,auteur,statut,justification,"
                 "reference,pieces,echec) VALUES (?,?,?,?,?,?,?,?,?,?)",
                 (ident, revision, datetime.now(timezone.utc).isoformat(), q["cycle"], q["auteur"],
                  q["statut"], q["justification"], q["reference"], json.dumps(q["pieces"], ensure_ascii=False),
                  json.dumps(q["echec"], ensure_ascii=False) if q["echec"] else None))
    if q["resume"] is not None:
        base.execute("INSERT INTO resumes_qualifications(affirmation,revision,resume) VALUES (?,?,?)",
                     (ident, revision, q["resume"]))


def verifier_lien_hypothese(base, cycle, hyp, statut):
    if hyp is None:
        return
    ligne = base.execute("SELECT etat FROM hypotheses WHERE id=? AND cycle=?", (hyp, cycle)).fetchone()
    exiger(ligne, "Hypothèse inconnue dans le cycle de l’affirmation.")
    exiger((ligne["etat"] == "rejetee") == (statut == "refute"),
           "Le classement de l’hypothèse et le statut de l’affirmation divergent.")


def revision_auditee(base, precedente, q, cible):
    if precedente["statut"] in ("etabli", "reproduit"):
        cycle = q["cycle"]
        ligne = base.execute("SELECT clos,niveau FROM cycles WHERE id=?", (cycle,)).fetchone()
        preuve = f"depot:{numero_cycle(cycle)}/audit"
        exiger(cycle > precedente["cycle"] and ligne["clos"] and (ligne["niveau"] or 0) >= 3
               and any(p["source"] == preuve for p in q["pieces"]),
               "La révision d’un résultat validé requiert un cycle ultérieur audité et son dépôt d’audit.")
        audit = base.execute("SELECT contenu FROM depots WHERE cycle=? AND type='audit'", (cycle,)).fetchone()
        exiger(re.search(r"(?<![\w-])" + re.escape(cible) + r"(?![\w-])", audit[0]),
               f"L’audit doit identifier la version examinée : {cible}.")


def creer(base, racine, ident, fiche, exiger_cause=True):
    ident_aff(ident)
    champs(fiche, ("enonce", "domaine", "cycle", "hypothese", "origine", "qualification"))
    cycle = cycle_id(fiche.get("cycle"))
    exiger(base.execute("SELECT 1 FROM cycles WHERE id=?", (cycle,)).fetchone(), "Cycle inconnu.")
    hyp = fiche.get("hypothese")
    if hyp is not None:
        hyp = identifiant(texte(hyp, "hypothèse"), "HYP")
    parent, rev = cible_origine(base, fiche.get("origine"))
    q = qualification(base, racine, fiche.get("qualification"), cycle, exiger_cause=exiger_cause)
    enonce = texte(fiche.get("enonce"), "énoncé")
    domaine = texte(fiche.get("domaine"), "domaine et hypothèses")
    valeurs = (ident, enonce, domaine, cycle, hyp, parent, rev)
    precedent = base.execute("SELECT * FROM affirmations WHERE id=?", (ident,)).fetchone()
    if precedent:
        version = historique(base, ident)["versions"][0]
        exiger(tuple(precedent) == valeurs and all(version.get(k) == v for k, v in q.items()),
               f"Identifiant déjà attribué à un autre dépôt : {ident}")
        return
    verifier_lien_hypothese(base, cycle, hyp, q["statut"])
    if parent:
        revision_auditee(base, historique(base, parent)["versions"][rev - 1], q, f"{ident}@1")
    base.execute("INSERT INTO affirmations VALUES (?,?,?,?,?,?,?)", valeurs)
    ajouter_version(base, ident, 1, q)


def qualifier(base, racine, ident, depuis, fiche):
    exiger(depuis >= 1, "La première révision porte le numéro 1.")
    entree = historique(base, ident)
    courante = entree["versions"][-1]
    exiger(courante["revision"] in (depuis, depuis + 1), "Révision de départ périmée.")
    precedente = entree["versions"][depuis - 1]
    q = qualification(base, racine, fiche, entree["cycle"], precedente.get("resume"))
    if courante["revision"] == depuis + 1 and all(courante.get(k) == v for k, v in q.items()):
        return  # Réessai de la même transaction.
    exiger(courante["revision"] == depuis, "Révision de départ périmée.")
    exiger(courante["statut"] != "refute", "Réfutation conservée. Enregistrer une variante avec origine.")
    verifier_lien_hypothese(base, entree["cycle"], entree["hypothese"], q["statut"])
    revision_auditee(base, courante, q, f"{ident}@{depuis + 1}")
    ajouter_version(base, ident, depuis + 1, q)


def amorcer(base, racine):
    """Indexer des éléments documentés avant l'ouverture des explorations de CYC-0002."""
    auteur = "Inventaire documentaire du laboratoire"
    cas = [
        ("C-001", "CYC-0001", None,
         "c(A) + c(B) = c(A ∪ B) + c(A ∩ B).",
         "Toute liste finie, deux prédicats décidables, comptage par position et union inclusive.",
         dict(statut="reproduit", justification="L’audit du cycle 1 rattache la preuve Lean "
              "Labo.inclusionExclusion à cette identité classique (niveau 4).",
              pieces=["depot:CYC-0001/audit", "depot:CYC-0001/journal-lean"])),
        ("C-002", "CYC-0001", "HYP-0001",
         "c(A) + c(B) = c(A ∪ B) pour tous A et B.",
         "Toute liste finie, deux prédicats décidables sur ses valeurs, comptage des occurrences.",
         dict(statut="refute", justification="Le classement de HYP-0001 et le calcul par masques "
              "documentent la double contribution de la position commune.",
              pieces=["depot:CYC-0001/experience", "depot:CYC-0001/critique",
                      "laboratoire/04_HYPOTHESES/REJECTED/CYC-0001-addition.md"],
              echec=dict(temoin="Liste [a], A(a) et B(a) vrais. La somme vaut 2, l’union vaut 1.",
                         motif="Le calcul additionne deux fois chaque occurrence commune.",
                         detecteur="Direction du laboratoire (témoin consigné dans HYP-0001), "
                                   "confirmé par le contradicteur du cycle.",
                         portee="L’égalité universelle échoue dès qu’une occurrence satisfait les deux prédicats.",
                         reexamen="Démontrer que l’intersection est vide sur les positions considérées, "
                                 "ou corriger la formule par le compte de l’intersection."))),
        ("C-003", "CYC-0002", "HYP-0002",
         "Le compte exact des solutions se calcule en temps déterministe 2^O(w) poly(taille de l’entrée).",
         "3-CNF et équations Hx=b sur F₂, arbre binaire de clauses fourni. w est la dimension maximale "
         "d’intersection des espaces de formes aux coupures. Le coût inclut les opérations binaires.",
         dict(statut="conjecture", justification="Hypothèse active. La récurrence, les multiplicités et "
              "le coût de chaque fusion restent à démontrer dans le cycle 2.",
              pieces=["depot:CYC-0002/spec", "depot:CYC-0002/carte"])),
        ("C-004", "CYC-0002", None,
         "L’indépendance deux à deux des trois conditions permet de multiplier leurs probabilités de succès.",
         "Trois clauses sous la loi uniforme des solutions d’un système de parités. "
         "Ce cas témoin figure dans le carnet antérieur à l’exploration du cycle 2.",
         dict(statut="refute", justification="Le dénombrement sur les 64 choix de deux mots libres "
              "et l’argument des sept puis six choix concordent.",
              pieces=["fiches/17-clauses-mixtes.md", "experiences/clauses-mixtes.json"],
              echec=dict(temoin="U et V sont deux mots libres de trois bits, W = U ⊕ V. "
                                "Chaque condition impose un mot non nul. Chaque paire accepte 49/64. "
                                "Le produit prédit 343/8 solutions, l’énumération en compte 42.",
                         motif="La troisième condition exclut U = V. Les trois marges ne décrivent pas cette dépendance.",
                         detecteur="Expérience locale sur les clauses mixtes, consignée dans la fiche 17. "
                                   "La source ne nomme pas d’intervenant individuel.",
                         portee="Multiplication des marges sur la seule justification d’indépendance deux à deux.",
                         reexamen="Établir l’indépendance mutuelle ou prouver une factorisation conditionnelle "
                                 "qui garde la dépendance commune."))),
        ("C-005", "CYC-0002", None,
         "Le comptage exact CNF-XOR admet un algorithme paramétré par la largeur de la décomposition d’incidence.",
         "Décomposition du graphe d’incidence fournie, selon le modèle et les conventions du corollaire 25.",
         dict(statut="etabli", justification="Référence publiée utilisée pour la comparaison bibliographique. "
              "La largeur d’incidence est le paramètre de ce résultat.",
              reference="de Colnet, Szeider et Zhang, IJCAI 2024, corollaire 25. "
                        "https://ijcai.org/proceedings/2024/367",
              pieces=["depot:CYC-0002/litterature", "fiches/19-comptage-structure.md"])),
    ]
    for ident, cycle, hyp, enonce, domaine, q in cas:
        creer(base, racine, ident, dict(cycle=cycle, hypothese=hyp, enonce=enonce, domaine=domaine,
                                        qualification=q | {"auteur": auteur}), exiger_cause=False)


def version_courante(base, ident):
    ligne = base.execute("SELECT revision, statut FROM qualifications WHERE affirmation=? "
                         "ORDER BY revision DESC LIMIT 1", (ident,)).fetchone()
    return (ligne[0], ligne[1]) if ligne else (None, None)


def appuis(base, ident):
    """Dépendances directes de la version courante ; à défaut, celles de la plus récente version qui en déclare."""
    courante, _ = version_courante(base, ident)
    ligne = base.execute("SELECT max(revision) FROM dependances WHERE affirmation=? AND revision<=?",
                         (ident, courante)).fetchone()
    if not ligne or ligne[0] is None:
        return [], None
    rows = base.execute("SELECT depend_de, depend_de_revision, motif FROM dependances "
                        "WHERE affirmation=? AND revision=? ORDER BY length(depend_de), depend_de",
                        (ident, ligne[0])).fetchall()
    return [dict(id=r[0], revision=r[1], motif=r[2]) for r in rows], ligne[0]


def amont(base, ident):
    vus, pile = [], [ident]
    while pile:
        for d in appuis(base, pile.pop())[0]:
            if d["id"] not in vus:
                vus.append(d["id"])
                pile.append(d["id"])
    return vus


def aval(base, ident):
    directs = lambda i: sorted({r[0] for r in base.execute(
        "SELECT DISTINCT affirmation FROM dependances WHERE depend_de=?", (i,))
        if any(d["id"] == i for d in appuis(base, r[0])[0])}, key=lambda x: (len(x), x))
    vus, pile = [], [ident]
    while pile:
        for x in directs(pile.pop()):
            if x not in vus:
                vus.append(x)
                pile.append(x)
    return vus


def dependre(base, cible, source, auteur, motif):
    """Déclarer qu’une version d’affirmation s’appuie sur une version d’une autre."""
    ident, rev = cible_origine(base, cible)
    dep, drev = cible_origine(base, source)
    exiger(ident != dep, "Une affirmation ne peut s’appuyer sur elle-même.")
    exiger(ident not in amont(base, dep) , f"Dépendance circulaire : {dep} s’appuie déjà sur {ident}.")
    exiger(not base.execute("SELECT 1 FROM dependances WHERE affirmation=? AND revision=? AND depend_de=? "
                            "AND depend_de_revision=?", (ident, rev, dep, drev)).fetchone(),
           "Dépendance déjà déclarée.")
    base.execute("INSERT INTO dependances VALUES (?,?,?,?,?,?,?)",
                 (ident, rev, dep, drev, datetime.now(timezone.utc).isoformat(),
                  texte(auteur, "auteur"), texte(motif, "motif")))


def rapport_dependances(base, ident):
    ident_aff(ident)
    exiger(version_courante(base, ident)[0], f"Affirmation inconnue : {ident}")
    directs, depuis = appuis(base, ident)
    etat = lambda i: dict(id=i, revision=version_courante(base, i)[0], statut=version_courante(base, i)[1])
    return dict(id=ident, version_des_appuis=depuis, appuis_directs=directs,
                amont=[etat(i) for i in amont(base, ident)], aval=[etat(i) for i in aval(base, ident)])


def fragiles(base):
    """Affirmations non réfutées dont un appui, direct ou lointain, est réfuté ou a changé de version."""
    sortie = []
    for (ident,) in base.execute("SELECT id FROM affirmations ORDER BY length(id), id").fetchall():
        if version_courante(base, ident)[1] == "refute":
            continue
        raisons = []
        for i in [ident] + amont(base, ident):
            for d in appuis(base, i)[0]:
                rev, statut = version_courante(base, d["id"])
                if statut == "refute":
                    raisons.append(f"{d['id']} est réfutée (appui de {i})")
                elif rev != d["revision"]:
                    raisons.append(f"{d['id']} est passée de la version {d['revision']} à {rev} (appui de {i})")
        if raisons:
            sortie.append(dict(id=ident, raisons=sorted(set(raisons))))
    return sortie


def toutes(base):
    return [historique(base, row[0]) for row in base.execute(
        "SELECT id FROM affirmations ORDER BY length(id),id")]


def lien_piece(p):
    source = p["source"]
    if source.startswith("depot:"):
        return f"`{source}`"
    return f"[{Path(source).name}](../../{quote(source, safe='/')})"


def hors_cycle(racine, *, verifier_pieces=False):
    """Lire les notices datées indépendamment des qualifications SQLite."""
    projet = racine.parent
    notices = {}
    for chemin in sorted((racine / "04_HYPOTHESES/hors-cycle").glob("*.json")):
        dossier = json.loads(document(chemin))
        champs(dossier, ("date", "notice", "pieces", "affirmations"))
        date = texte(dossier.get("date"), "date")
        datetime.strptime(date, "%Y-%m-%d")
        notice = texte(dossier.get("notice"), "notice")
        pieces = dossier.get("pieces")
        exiger(isinstance(pieces, dict) and notice in pieces, "Notice hors cycle sans empreinte.")
        for source, sha in pieces.items():
            path = (projet / source).resolve()
            exiger(not Path(source).is_absolute() and path.is_relative_to(projet)
                   and racine / "03_EXPLORATION" not in path.parents,
                   f"Chemin de pièce hors cycle interdit : {source}")
            exiger(isinstance(sha, str) and re.fullmatch("[0-9a-f]{64}", sha),
                   f"Empreinte invalide : {source}")
            if verifier_pieces:
                exiger(hashlib.sha256(path.read_bytes()).hexdigest() == sha,
                       f"Pièce hors cycle modifiée : {source}")
        lignes = dossier.get("affirmations")
        exiger(isinstance(lignes, list) and lignes, "Annexe sans affirmation.")
        for ligne in lignes:
            champs(ligne, ("id", "enonce", "portee", "pieces"))
            ident = texte(ligne.get("id"), "identifiant hors cycle")
            exiger(re.fullmatch(r"HC-[A-Z0-9-]+", ident) and ident not in notices,
                   f"Identifiant hors cycle invalide ou dupliqué : {ident}")
            refs = ligne.get("pieces")
            exiger(isinstance(refs, list) and refs and all(isinstance(s, str) and s in pieces for s in refs),
                   f"Pièces absentes du manifeste : {ident}")
            notices[ident] = dict(id=ident, date=date, cycle=None, niveau=None,
                                  enonce=texte(ligne.get("enonce"), "énoncé"),
                                  portee=texte(ligne.get("portee"), "portée"),
                                  pieces=[dict(source=s, sha256=pieces[s]) for s in [notice, *refs]])
    return notices


def projections(base, annexes=None):
    registre = [
        "# Registre des affirmations mathématiques", "",
        "Cette vue présente la dernière qualification de chaque affirmation. SQLite conserve les versions, "
        "les auteurs et les empreintes des pièces. Les catégories et les niveaux de preuve du laboratoire "
        "répondent à deux questions distinctes.", "",
        " | ".join(["ID", "Affirmation", "Statut", "Cycle", "Hypothèse"]),
        "--- | --- | --- | --- | ---",
    ]
    detail = []
    if annexes:
        registre[4:4] = ["[Travaux hors cycle](#hors-cycle) · Notices documentaires sans niveau officiel.", ""]
        detail.extend(["## Hors cycle", "",
                       "Ces notices datées sont conservées dans [les manifestes](hors-cycle/). "
                       "Elles ne comptent ni comme cycles ni comme qualifications SQLite. "
                       "La commande `historique` restitue leurs empreintes et `verifier` contrôle les fichiers.", ""])
        for a in annexes.values():
            detail.extend([f"### {a['id']}", "", a["enonce"], "", a["portee"], "",
                           a["date"] + " · " + " · ".join(lien_piece(p) for p in a["pieces"]), ""])
    neg = ["# Mémoire négative", "",
           "Chaque entrée nomme la proposition invalidée et les conditions qui justifieraient une nouvelle "
           "variante. L’identifiant et le numéro de révision renvoient au registre.", "",
           "[Registre des affirmations](CLAIM_LEDGER.md)", ""]
    for a in toutes(base):
        ident = a["id"]
        q = a["versions"][-1]
        hyp = f"HYP-{a['hypothese']:04d}" if a["hypothese"] is not None else "—"
        resume = " ".join(q.get("resume", a["enonce"]).splitlines()).replace("|", r"\|")
        registre.append(f"[{ident}](#{ident.lower()}) | {resume} | {STATUTS[q['statut']]} "
                        f"| {numero_cycle(a['cycle'])} | {hyp}")
        preuves = " · ".join(lien_piece(p) for p in q["pieces"])
        detail.extend([f"## {ident}", ""])
        if "resume" in q:
            detail.extend([q["resume"], ""])
        detail.extend([a["domaine"], "", q["justification"], "",
                       f"Version {q['revision']} · {q['auteur']} · {preuves}", ""])
        for version in a["versions"]:
            for avis in version["relectures"]:
                detail.extend([f"Relecture de {ident}@{version['revision']} · {ORIGINES_RELECTURE[avis['origine']]} "
                               f"(déclarée) · {avis['auteur']} · {avis['resultat']}", "",
                               f"Preuve relue `{avis['preuve_sha256']}` · Compte rendu {lien_piece(avis['piece'])} "
                               f"(`{avis['piece']['sha256']}`)", ""])
        if q["reference"]:
            ref = re.sub(r"https?://[^\s]+", lambda m: f"<{m[0]}>", q["reference"])
            detail.extend([ref, ""])
        directs, _ = appuis(base, ident)
        if directs:
            detail.extend(["S’appuie sur · " + " · ".join(f"[{d['id']}](#{d['id'].lower()})@{d['revision']}"
                                                         for d in directs), ""])
        dessus = aval(base, ident)
        if dessus:
            detail.extend(["Ce qui repose dessus · " + " · ".join(f"[{x}](#{x.lower()})" for x in dessus), ""])
        if a["origine"]:
            origine = a["origine"]
            detail.extend([f"Affirmation d’origine · [{origine}](#{origine.lower()}), "
                           f"version {a['revision_origine']}.", ""])
        if q["statut"] == "refute":
            neg.extend([f"## {ident} · {a['enonce']}", "", f"{numero_cycle(a['cycle'])} · "
                        f"[{ident}@{q['revision']}](CLAIM_LEDGER.md#{ident.lower()})"
                        + (f" · {hyp}" if a["hypothese"] else ""), "",
                        f"**Hypothèses.** {a['domaine']}", ""])
            for cle, libelle in NEGATIF.items():
                neg.extend([f"**{libelle}.** {q['echec'][cle]}", ""])
            if q["echec"].get("cause"):
                neg.extend([f"**Cause.** {CAUSES.get(q['echec']['cause'], q['echec']['cause'])}", ""])
            if q["echec"].get("laisse"):
                neg.extend([f"**Ce qu’elle a laissé.** {q['echec']['laisse']}", ""])
            neg.extend([preuves, ""])
    registre.extend(["", *detail, "## Consulter ou alimenter le registre", "",
        "La commande `python3 -B laboratoire/affirmations.py historique C-002` restitue les pièces "
        "et leurs SHA-256. `python3 -B laboratoire/affirmations.py lire-piece EMPREINTE` "
        "restitue la copie figée d’une pièce locale. Les liens vers les fichiers ouvrent leur version de travail. "
        "`python3 -B laboratoire/labo.py hypotheses CYC-0001` retrouve les hypothèses du cycle dans le "
        "[registre SQLite](../08_DECISIONS/labo.sqlite3). Pour lire un dépôt gelé, utiliser par exemple "
        "`python3 -B laboratoire/labo.py lire CYC-0001 critique`.", "",
        "Les statuts disponibles sont " + ", ".join(f"`{s}` ({lib})" for s, lib in STATUTS.items()) + ".", "",
        "Pour créer une affirmation, préparer un objet JSON avec `cycle`, `enonce`, `domaine` "
        "et `qualification`. Les clés facultatives `hypothese` et `origine` désignent une hypothèse "
        "du même cycle et une version antérieure, par exemple `C-002@1`. Dans la qualification, donner "
        "`statut`, `auteur`, `justification` et une liste `pieces` de dépôts ou de fichiers UTF-8 "
        "relatifs au projet. Un fait établi demande une `reference` bibliographique. Une réfutation "
        "demande un objet `echec` avec " + ", ".join(f"`{k}`" for k in NEGATIF) + ", une `cause` prise dans "
        "la liste fermée (" + ", ".join(f"`{k}`" for k in CAUSES) + ") et, si possible, `laisse` : ce que la voie "
        "réfutée laisse d’utilisable.", "",
        "```sh", "python3 -B laboratoire/affirmations.py creer C-006 fiche.json",
        "python3 -B laboratoire/affirmations.py qualifier C-006 1 qualification.json",
        "python3 -B laboratoire/affirmations.py exporter",
        "python3 -B laboratoire/affirmations.py verifier", "```", "",
        "Une requalification conserve l’énoncé et nomme la révision de départ. Le champ facultatif "
        "`resume` précise le texte de la vue courte pour cette révision. En son absence, le résumé "
        "précédent est repris. Fournir le nouveau "
        "`cycle` dans la qualification pour une révision d’un résultat validé et citer son dépôt "
        "d’audit. L’audit de ce cycle ultérieur doit identifier explicitement la nouvelle version, "
        "par exemple `C-001@2`. "
        "Pour reformuler un énoncé, créer une affirmation avec sa version d’origine. Les deux vues "
        "sont régénérées à partir de SQLite après chaque saisie.", "",
        "[Mémoire négative](MEMOIRE_NEGATIVE.md)"])
    return {"CLAIM_LEDGER.md": "\n".join(registre).rstrip() + "\n",
            "MEMOIRE_NEGATIVE.md": "\n".join(neg).rstrip() + "\n"}


def exporter(base, racine):
    dossier = racine / "04_HYPOTHESES"
    dossier.mkdir(exist_ok=True)
    for nom, contenu in projections(base, hors_cycle(racine)).items():
        cible = dossier / nom
        if cible.is_file() and cible.read_bytes() == contenu.encode("utf-8"):
            continue
        tampon = tempfile.NamedTemporaryFile(dir=dossier, delete=False)
        temporaire = Path(tampon.name)
        try:
            with tampon:
                tampon.write(contenu.encode("utf-8"))
                os.fchmod(tampon.fileno(), 0o644)
            temporaire.replace(cible)
        finally:
            temporaire.unlink(missing_ok=True)


def verifier_piece(base, racine, piece):
    if piece["source"].startswith("depot:"):
        exiger(recu(base, racine, piece["source"]) == piece, f"Dépôt modifié : {piece['source']}")
    else:
        contenu_piece(base, piece["sha256"])


def verifier(base, racine):
    exiger(not base.execute("PRAGMA foreign_key_check").fetchone(), "Lien étranger invalide dans le registre.")
    entrees = toutes(base)
    total = 0
    for a in entrees:
        versions = a["versions"]
        exiger(versions and [q["revision"] for q in versions] == list(range(1, len(versions) + 1)),
               f"Historique discontinu : {a['id']}")
        verifier_lien_hypothese(base, a["cycle"], a["hypothese"], versions[-1]["statut"])
        for q in versions:
            pieces = q["pieces"].copy()
            for avis in q["relectures"]:
                exiger(avis["preuve_sha256"] in {p["sha256"] for p in q["pieces"]},
                       "La preuve relue ne correspond pas à la version.")
                pieces.append(avis["piece"])
            for p in pieces:
                verifier_piece(base, racine, p)
        total += len(versions)
    for a in entrees:
        exiger(a["id"] not in amont(base, a["id"]), f"Dépendance circulaire autour de {a['id']}.")
    annexes = hors_cycle(racine, verifier_pieces=True)
    for nom, contenu in projections(base, annexes).items():
        cible = racine / "04_HYPOTHESES" / nom
        exiger(cible.is_file() and cible.read_bytes() == contenu.encode(), f"Vue à régénérer : {nom}")
    bilan = f"{len(entrees)} affirmations, {total} qualifications, pièces et deux vues contrôlées."
    return bilan + (f" {len(annexes)} notices hors cycle contrôlées." if annexes else "")


def contenu_piece(base, h):
    ligne = base.execute("SELECT contenu FROM pieces_affirmations WHERE sha256=?", (h,)).fetchone()
    exiger(ligne and empreinte(ligne[0]) == h, f"Copie figée absente ou altérée : {h}")
    return ligne[0]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--racine", type=Path, default=Path(__file__).resolve().parent,
                   help="Répertoire du laboratoire contenant 08_DECISIONS/labo.sqlite3.")
    sous = p.add_subparsers(dest="action", required=True)
    for cmd, aide in (("amorcer", "Importer les cinq affirmations historiques documentées."),
                      ("exporter", "Reconstituer les deux vues Markdown."),
                      ("verifier", "Contrôler les références, les pièces et les deux vues."),
                      ("lister", "Lister les dernières qualifications.")):
        sous.add_parser(cmd, help=aide)
    sous.add_parser("lire-piece", help="Restituer un fichier archivé par son SHA-256.").add_argument("sha256")
    relecture = sous.add_parser("relire", help="Consigner une relecture d’une pièce figée sans changer la qualification.")
    relecture.add_argument("cible", help="Affirmation et révision, par exemple C-001@1.")
    relecture.add_argument("preuve", help="SHA-256 de la pièce relue, disponible dans historique.")
    relecture.add_argument("origine", choices=ORIGINES_RELECTURE, help="Origine déclarée de la relecture.")
    relecture.add_argument("auteur", help="Auteur déclaré du compte rendu.")
    relecture.add_argument("resultat", help="Conclusion du relecteur.")
    relecture.add_argument("piece", help="Compte rendu local au projet ou référence depot:CYC-…/type.")
    dep = sous.add_parser("dependre", help="Déclarer qu’une version d’affirmation s’appuie sur une autre.")
    dep.add_argument("cible", help="Version qui s’appuie, par exemple C-473@1.")
    dep.add_argument("source", help="Version sur laquelle elle s’appuie, par exemple C-472@1.")
    dep.add_argument("auteur")
    dep.add_argument("motif", help="Ce que la cible emprunte à la source.")
    sous.add_parser("dependances", help="Appuis, amont et aval d’une affirmation.").add_argument("id")
    sous.add_parser("fragiles", help="Affirmations dont un appui est réfuté ou a changé de version.")
    for cmd in ("creer", "qualifier", "historique"):
        s = sous.add_parser(cmd)
        s.add_argument("id", help="Identifiant stable, par exemple C-001.")
        if cmd == "qualifier":
            s.add_argument("depuis", type=int, help="Révision de départ.")
        if cmd != "historique":
            s.add_argument("fiche", type=Path, help="Objet JSON UTF-8. Le champ facultatif resume de la "
                           "qualification alimente la vue courte et se transmet aux révisions suivantes.")
    args = p.parse_args()
    racine = args.racine.resolve()
    uri = (racine / "08_DECISIONS" / "labo.sqlite3").as_uri() + "?mode=rw"
    try:
        with closing(sqlite3.connect(uri, uri=True, timeout=30)) as base:
            base.row_factory = sqlite3.Row
            base.execute("PRAGMA foreign_keys=ON")
            base.executescript(SCHEMA)
            lecture = args.action in ("historique", "lister", "verifier", "lire-piece", "dependances", "fragiles")
            with base:
                base.execute("BEGIN" if lecture else "BEGIN IMMEDIATE")
                if args.action == "historique":
                    if args.id.startswith("HC-"):
                        resultat = hors_cycle(racine).get(args.id)
                        exiger(resultat, f"Notice hors cycle inconnue : {args.id}")
                    else:
                        resultat = historique(base, args.id)
                    print(json.dumps(resultat, ensure_ascii=False, indent=2))
                elif args.action == "lire-piece":
                    sys.stdout.buffer.write(contenu_piece(base, args.sha256).encode("utf-8"))
                elif args.action == "lister":
                    for a in toutes(base):
                        q = a["versions"][-1]
                        print(f"{a['id']} · {STATUTS[q['statut']]} · {q.get('resume', a['enonce'])}")
                    for a in hors_cycle(racine).values():
                        print(f"{a['id']} · Hors cycle · {a['enonce']}")
                elif args.action == "verifier":
                    print(verifier(base, racine))
                elif args.action == "amorcer":
                    amorcer(base, racine)
                elif args.action == "creer":
                    creer(base, racine, args.id, json.loads(document(args.fiche)))
                elif args.action == "qualifier":
                    qualifier(base, racine, args.id, args.depuis, json.loads(document(args.fiche)))
                elif args.action == "dependre":
                    dependre(base, args.cible, args.source, args.auteur, args.motif)
                elif args.action == "dependances":
                    print(json.dumps(rapport_dependances(base, args.id), ensure_ascii=False, indent=2))
                elif args.action == "fragiles":
                    resultat = fragiles(base)
                    print(json.dumps(resultat, ensure_ascii=False, indent=2) if resultat
                          else "Aucune affirmation fragilisée par ses appuis.")
                elif args.action == "relire":
                    relire(base, racine, args.cible, args.preuve, args.origine, args.auteur, args.resultat, args.piece)
            if not lecture:
                # La base est canonique. Sérialiser aussi les projections pour éviter un export obsolète.
                with base:
                    base.execute("BEGIN IMMEDIATE")
                    exporter(base, racine)
                print("Registre disponible. Les deux vues Markdown sont à jour.")
    except (ValueError, OSError, sqlite3.Error) as exc:
        print(f"Erreur : {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
