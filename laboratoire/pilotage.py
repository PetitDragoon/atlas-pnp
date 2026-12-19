"""Arbitrages et coûts du lanceur, dans le journal en ajout seul du laboratoire."""

import argparse
from contextlib import closing, contextmanager
import json
from collections import Counter
from pathlib import Path
import sqlite3
import time
from types import SimpleNamespace

import labo
from carte.actualiser import direction_du_cycle, liens_du_cycle, lire_notices


LABO = Path(__file__).resolve().parent
CRITERES = ("pertinence", "nouveaute", "faisabilite", "verifiabilite",
            "progres_attendu", "temoin_de_progres")
PLAFOND_PAR_DEFAUT = 6
POSTES = {"exploration-a", "exploration-b", "exploration-c", "confrontation", "demonstration", "critique"}
PORTEES = ("locale", "generale")
EFFETS_RESTE = ("reduit", "inchange", "indetermine")


@contextmanager
def transaction(racine, ecriture=False):
    chemin = Path(racine).resolve() / "08_DECISIONS" / "labo.sqlite3"
    with closing(sqlite3.connect(chemin.as_uri() + "?mode=rw", uri=True, timeout=30)) as base, base:
        base.row_factory = sqlite3.Row
        base.execute("PRAGMA foreign_keys=ON")
        base.execute("BEGIN IMMEDIATE" if ecriture else "BEGIN")
        yield base


def evenements(base, cycle, nature):
    lignes = base.execute("SELECT id, contenu FROM evenements WHERE cycle=? AND nature=? ORDER BY id",
                          (cycle, nature))
    return [(n, json.loads(texte)) for n, texte in lignes]


def dernier(base, cycle, nature):
    ligne = base.execute("SELECT contenu FROM evenements WHERE cycle=? AND nature=? ORDER BY id DESC LIMIT 1",
                         (cycle, nature)).fetchone()
    return json.loads(ligne[0]) if ligne else {}


def suspension(base, cycle):
    global_ = base.execute("SELECT contenu FROM evenements WHERE nature='interrupteur-global' ORDER BY id DESC LIMIT 1").fetchone()
    for regle in ((json.loads(global_[0]) if global_ else {}), dernier(base, cycle, "interrupteur-cycle")):
        if regle.get("suspendu"):
            return regle["motif"]
    return None


def valider_orientation(plan):
    for cle in CRITERES:
        labo.exiger(isinstance(plan.get(cle), str) and plan[cle].strip(), f"Critère manquant : {cle}")
    labo.exiger(type(plan.get("plafond_appels")) is int and plan["plafond_appels"] > 0, "Plafond d’appels positif requis.")
    if "niveau_vise" in plan:
        niveau = plan["niveau_vise"]
        labo.exiger(type(niveau) is int and 0 <= niveau <= 4, "Niveau visé attendu de 0 à 4.")
    modeles = plan.get("modeles", {})
    labo.exiger(isinstance(modeles, dict) and set(modeles) <= POSTES and
                all(isinstance(v, str) and v.strip() for v in modeles.values()), "Configuration des modèles invalide.")


def orienter(base, cycle, hypothese, plan):
    valider_orientation(plan)
    h = labo.identifiant(hypothese, "HYP")
    ligne = base.execute("SELECT etat FROM hypotheses WHERE id=? AND cycle=?", (h, cycle)).fetchone()
    labo.exiger(ligne and ligne[0] == "active", "Une hypothèse active de ce cycle est requise.")
    labo.exiger(not labo.etat(base, cycle)["clos"], "Cycle clos.")
    if plan.get("niveau_vise") == 4:
        etat = labo.etat(base, cycle)
        labo.exiger(etat["phase"] < 6 or "cible-lean" in etat["depots"],
                    "Ouvrir un cycle de révision pour figer une cible avant la démonstration.")
    entree = {"hypothese": f"HYP-{h:04d}", "plan": plan}
    if entree != dernier(base, cycle, "orientation"):
        labo.journal(base, cycle, "orientation", "direction", **entree)


def appels(base, cycle, hypothese):
    return [(n, e) for n, e in evenements(base, cycle, "appel-reserve") if e["hypothese"] == hypothese]


def preparer(racine, code):
    cycle = labo.identifiant(code, "CYC")
    with transaction(racine) as base:
        orientations = evenements(base, cycle, "orientation")
        numero, regle = orientations[-1] if orientations else (None, {})
        return numero, regle.get("plan", {}).get("modeles", {})


def reserver(racine, code, postes, fin=None, max_postes=None):
    """Réserver avant lancement, sous le plafond cumulé et le verrou SQLite."""
    cycle = labo.identifiant(code, "CYC")
    with transaction(racine, True) as base:
        etat = labo.etat(base, cycle)
        pause = suspension(base, cycle)
        if etat["clos"] or pause:
            return [], pause or "Cycle clos."
        if fin is not None and time.monotonic() >= fin:
            return [], "Durée de session atteinte avant réservation."
        orientations = evenements(base, cycle, "orientation")
        numero_orientation, orientation = orientations[-1] if orientations else (None, {})
        hypothese = orientation.get("hypothese")
        if hypothese:
            h = labo.identifiant(hypothese, "HYP")
            etat_h = base.execute("SELECT etat FROM hypotheses WHERE id=? AND cycle=?", (h, cycle)).fetchone()
            if not etat_h or etat_h[0] != "active":
                return [], f"{hypothese} n’est plus active."
        plafond = orientation.get("plan", {}).get("plafond_appels", PLAFOND_PAR_DEFAUT)
        restants = max(0, plafond - len(appels(base, cycle, hypothese)))
        if max_postes is not None:
            restants = min(max_postes, restants)
        termines = {e["reservation"] for _, e in evenements(base, cycle, "appel-termine")}
        en_attente = {e["poste"] for n, e in evenements(base, cycle, "appel-reserve") if n not in termines}
        reservations = []
        for poste, paquet in postes:
            if len(reservations) >= restants:
                break
            if poste in en_attente or poste not in etat["manquants"] + etat.get("anticipables", []):
                continue
            modele = orientation.get("plan", {}).get("modeles", {}).get(poste)
            if modele != paquet["modele_demande"] or numero_orientation != paquet["orientation"]:
                raise ValueError("Orientation modifiée. Repréparer la mission.")
            labo.journal(base, cycle, "appel-reserve", "lanceur", poste=poste, hypothese=hypothese, **paquet)
            ident = base.execute("SELECT last_insert_rowid()").fetchone()[0]
            reservations.append((poste, ident))
            en_attente.add(poste)
        return reservations, ("Plafond cumulé atteint." if restants == 0 else "Aucune mission disponible. Vérifier les réservations en attente.")


def terminer(racine, code, numero, poste, auteur, mesures, fichier=None, erreur=None):
    cycle = labo.identifiant(code, "CYC")
    with transaction(racine, True) as base:
        debut = base.execute("SELECT contenu FROM evenements WHERE id=? AND cycle=? AND nature='appel-reserve'",
                             (numero, cycle)).fetchone()
        labo.exiger(debut and json.loads(debut[0])["poste"] == poste, "Réservation inconnue pour ce poste.")
        labo.exiger(not any(e["reservation"] == numero for _, e in evenements(base, cycle, "appel-termine")),
                    "Réservation déjà terminée.")
        if fichier:
            args = SimpleNamespace(action="deposer", cycle=code, type=poste, auteur=auteur, fichier=fichier,
                                   reservation=numero, session=mesures.get("session"),
                                   modele_rapporte=mesures.get("modele_rapporte"))
            labo.executer(base, Path(racine), args)
        labo.journal(base, cycle, "appel-termine", auteur, reservation=numero, poste=poste,
                     resultat="depose" if fichier else "echec", mesures=mesures, erreur=erreur)
    if fichier:
        labo.publier_carte(racine)


def classer_interruption(base, cycle, numero, motif):
    debut = base.execute("SELECT contenu FROM evenements WHERE id=? AND cycle=? AND nature='appel-reserve'",
                         (numero, cycle)).fetchone()
    labo.exiger(debut and all(e["reservation"] != numero for _, e in evenements(base, cycle, "appel-termine")),
                "Réservation ouverte introuvable.")
    labo.journal(base, cycle, "appel-termine", "direction", reservation=numero, poste=json.loads(debut[0])["poste"],
                 resultat="issue-inconnue", mesures={"duree_s": None, "jetons_fournisseur": None}, erreur=motif)


def bilan(base, cycle, verdict, motif, piece, familles, *, conserve=None, ecarte=None,
          blocage=None, outil_local=None, effet_reste=None, reste_apres=None, reorientation=None, cause=None):
    d = labo.liste_depots(base, cycle)
    ouverture = dernier(base, cycle, "ouverture-piste")
    comparaison = {}
    if ouverture.get("portee") == "generale":
        labo.exiger(effet_reste in EFFETS_RESTE, "Qualifier l’effet sur le reste entier avec --effet-reste.")
        labo.exiger(reste_apres and reste_apres.strip(), "Décrire le reste entier au critère initial avec --reste-apres.")
        comparaison = dict(critere_progres=ouverture["critere_progres"], reste_avant=ouverture["reste_avant"],
                           reste_apres=reste_apres.strip(), effet_reste=effet_reste)
        if effet_reste == "reduit":
            labo.exiger(ouverture["reste_avant"].split() != reste_apres.split(),
                        "Préciser quelle mesure ou obligation du reste entier a changé.")
        else:
            labo.exiger(reorientation and reorientation.strip(),
                        "Motiver l’arbitrage pour la suite avec --reorientation.")
        if reorientation is not None:
            labo.exiger(reorientation.strip(), "Décrire la réorientation.")
            comparaison["reorientation"] = reorientation.strip()
    else:
        labo.exiger(all(v is None for v in (effet_reste, reste_apres, reorientation)),
                    "La comparaison du reste entier exige une portée générale déclarée avant exploration.")
    if verdict == "avance" or effet_reste == "reduit":
        labo.exiger(piece in {"experience", "critique", "journal-lean", "audit"} and piece in d,
                    "Le progrès doit citer une expérience, une critique, un reçu Lean ou un audit déposé.")
    if familles is not None:
        labo.exiger("confrontation" in d and 1 <= familles <= 3, "Documenter les familles dans la confrontation déposée.")
    observations = {cle: texte for cle, texte in dict(conserve=conserve, ecarte=ecarte, blocage=blocage,
                                                      outil_local=outil_local).items() if texte is not None}
    for cle, texte in observations.items():
        labo.exiger(texte.strip(), f"Observation vide : {cle}")
    labo.journal(base, cycle, "bilan-scientifique", "direction", verdict=verdict, motif=motif,
                 piece=piece, sha256=d[piece]["empreinte"] if piece in d else None, familles=familles,
                 hypothese=dernier(base, cycle, "orientation").get("hypothese"), **observations, **comparaison,
                 **({"cause": cause} if cause else {}))


def donnees_pistes(base, avec_notices=True):
    titres = dict(base.execute("SELECT id, titre FROM cycles"))
    chemin = next(ligne[2] for ligne in base.execute("PRAGMA database_list") if ligne[1] == "main")
    notices = lire_notices(Path(chemin).parent.parent / "carte") if chemin and avec_notices else {}
    declarations = {n: json.loads(texte) for n, texte in base.execute(
        "SELECT cycle, contenu FROM evenements WHERE nature='ouverture-piste' ORDER BY id")}
    return titres, notices, declarations


def direction_connue(numero, titres, notices, declarations):
    if declarations.get(numero, {}).get("direction"):
        return declarations[numero]["direction"]
    direction = direction_du_cycle(titres[numero], notices.get(numero, {}))
    return None if direction == "non-renseignee" else direction


def poursuites_notice(cycle, titres, notices):
    notice = notices.get(cycle, {})
    if "parents" not in notice:
        return None
    liens = liens_du_cycle(cycle, notice, titres)
    direction = direction_connue(cycle, titres, notices, {})
    return [p for p in notice["parents"] if liens[str(p)]["type"] == "suite" and
            (not direction or direction_connue(p, titres, notices, {}) in (None, direction))]


def objectif_general(declaration):
    return declaration.get("obstacle_general"), declaration.get("critere_progres")


def cadrage_general(base, parents, declarations, precedente, obstacle, critere, reste):
    # Rejouer l’ouverture garde la mesure figée, même si un parent a depuis complété son bilan.
    if precedente.get("portee") == "generale" and precedente["parents"] == sorted(parents):
        objectifs = {objectif_general(precedente)}
        restes = {precedente.get("reste_avant")}
    else:
        objectifs = {objectif_general(declarations.get(p, {})) for p in parents}
        restes = {dernier(base, p, "bilan-scientifique").get("reste_apres") for p in parents}
    if len(objectifs) == 1:
        obstacle_parent, critere_parent = objectifs.pop()
        obstacle = obstacle_parent if obstacle is None else obstacle.strip()
        critere = critere_parent if critere is None else critere.strip()
        if (obstacle, critere) == (obstacle_parent, critere_parent) and reste is None and len(restes) == 1:
            reste = restes.pop()
    mesures = dict(obstacle_general=obstacle, critere_progres=critere, reste_avant=reste)
    for cle, valeur in mesures.items():
        labo.exiger(valeur and valeur.strip(), f"Préciser --{cle.replace('_', '-')} pour cette série générale.")
    return {cle: valeur.strip() for cle, valeur in mesures.items()}


def ouvrir_piste(base, cycle, parents, critere_arret, *, direction=None, methodes=None, carte_installee=False,
                 portee=None, obstacle_general=None, critere_progres=None, reste_avant=None):
    labo.exiger(critere_arret.strip(), "Décrire le critère de réexamen ou d’arrêt.")
    titres, notices, declarations = donnees_pistes(base)
    labo.exiger(len(parents) == len(set(parents)) and all(p in titres and p < cycle for p in parents),
                "Chaque parent doit être un cycle antérieur distinct du registre.")
    if direction:
        direction_du_cycle(titres[cycle], {"direction": direction})
    elif cycle in declarations:
        direction = declarations[cycle].get("direction")
    else:
        direction = direction_connue(cycle, titres, notices, declarations)
    entree = dict(parents=sorted(parents), critere_arret=critere_arret.strip(), direction=direction)
    if methodes:
        for numero, libelle in methodes.items():
            parent = int(numero)
            labo.exiger(parent in titres and parent < cycle and parent not in parents,
                        "Une reprise de méthode doit citer un cycle antérieur distinct des parents de poursuite.")
            labo.exiger(libelle.strip(), "Décrire la méthode reprise.")
        entree["methodes"] = methodes
    precedente = declarations.get(cycle, {})
    sans_mesures = all(v is None for v in (obstacle_general, critere_progres, reste_avant))
    if entree == precedente and portee is None and sans_mesures:
        return
    labo.exiger(direction or not carte_installee,
                "Préciser le mandat de la piste avec --direction egalite, separation ou transversal.")
    if portee is None:
        portees_parents = {declarations.get(p, {}).get("portee") for p in parents}
        portee = precedente.get("portee") if precedente.get("parents") == entree["parents"] else None
        if portee is None and len(portees_parents) == 1:
            portee = portees_parents.pop()
    labo.exiger(portee in PORTEES, "Préciser la portée de la série avec --portee locale ou generale.")
    entree["portee"] = portee
    if portee == "generale":
        entree.update(cadrage_general(base, parents, declarations, precedente,
                                     obstacle_general, critere_progres, reste_avant))
    else:
        labo.exiger(sans_mesures,
                    "Les mesures du reste entier appartiennent aux pistes de portée générale.")
    if entree == precedente:
        return
    etat = labo.etat(base, cycle)
    exploration_commencee = (etat["phase"] > 4 or any(p in etat["depots"] for p in labo.EXPLORATIONS)
                             or any(e["poste"] in labo.EXPLORATIONS for _, e in evenements(base, cycle, "appel-reserve")))
    labo.exiger(not etat["clos"] and not exploration_commencee and not dernier(base, cycle, "bilan-scientifique"),
                "Consigner la piste avant le début de l’exploration et avant le bilan.")
    labo.exiger(not direction or all(direction_connue(p, titres, notices, declarations) in (None, direction)
                                     for p in parents),
                "Les deux cycles ont des directions différentes.")
    labo.journal(base, cycle, "ouverture-piste", "direction", **entree)


def suivi_piste(base, cycle, bilan_courant, avec_notices=True):
    titres, notices, declarations = donnees_pistes(base, avec_notices)
    declaration = declarations.get(cycle, {})
    notice = poursuites_notice(cycle, titres, notices)
    origine = "direction" if declaration else ("notice" if notice is not None else "non renseignée")
    parents = declaration.get("parents", notice or [])
    # Des branches peuvent converger. Garder le plus long chemin pour chaque direction connue.
    chemins = {cycle: {direction_connue(cycle, titres, notices, declarations): []}}
    serie = []
    for numero in sorted(titres, reverse=True):
        if numero not in chemins:
            continue
        b = bilan_courant if numero == cycle else dernier(base, numero, "bilan-scientifique")
        stagne = (b.get("effet_reste") == "inchange" if "effet_reste" in b else b.get("verdict") == "stagne")
        if not stagne and (b or numero != cycle):
            continue
        if numero in declarations:
            precedents = declarations[numero]["parents"]
        else:
            precedents = poursuites_notice(numero, titres, notices) or []
        for direction, aval in chemins[numero].items():
            chemin = [numero, *aval] if stagne else aval
            if len(chemin) > len(serie):
                serie = chemin
            for p in precedents:
                autre = direction_connue(p, titres, notices, declarations)
                if direction and autre and direction != autre:
                    continue
                if objectif_general(declarations.get(p, {})) != objectif_general(declarations.get(numero, {})):
                    continue
                branches = chemins.setdefault(p, {})
                direction_du_chemin = direction or autre
                if direction_du_chemin not in branches or len(chemin) > len(branches[direction_du_chemin]):
                    branches[direction_du_chemin] = chemin
    return dict(origine_filiation=origine, suites_de=[f"CYC-{p:04d}" for p in parents],
                suites_selon_notice=([f"CYC-{p:04d}" for p in notice] if notice is not None else None),
                ecart_notice=(set(parents) != set(notice) if declaration and notice is not None else None),
                critere_arret=declaration.get("critere_arret"), portee=declaration.get("portee"),
                obstacle_general=declaration.get("obstacle_general"), critere_progres=declaration.get("critere_progres"),
                reste_avant=declaration.get("reste_avant"), stagnations_consecutives=len(serie),
                cycles_stagnants=[f"CYC-{n:04d}" for n in serie])


def tableau(base, cycle):
    labo.etat(base, cycle)
    plan = dernier(base, cycle, "orientation")
    debuts = evenements(base, cycle, "appel-reserve")
    fins = dict((e["reservation"], e) for _, e in evenements(base, cycle, "appel-termine"))
    b = dernier(base, cycle, "bilan-scientifique")
    try:
        piste = suivi_piste(base, cycle, b)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as erreur:
        # Une carte en cours d’édition ne doit pas bloquer une suspension, une reprise ou un bilan.
        piste = suivi_piste(base, cycle, b, avec_notices=False)
        piste["avertissement"] = f"Calcul limité aux filiations du registre. Notices illisibles : {erreur}"
    signaux = []
    if b.get("effet_reste") in ("inchange", "indetermine"):
        signaux.append("Le progrès sur le reste entier n’est pas établi. Arbitrage consigné : " + b["reorientation"])
    if piste["stagnations_consecutives"] >= 2:
        signaux.append("Au moins deux cycles successifs de cette piste stagnent. Réexaminer la stratégie.")
    if b.get("familles") == 1:
        signaux.append("Une seule famille de raisonnements relevée à la confrontation.")
    if b.get("verdict") == "derive":
        signaux.append("La direction a constaté une dérive par rapport à l’objectif.")
    totaux = Counter()
    effectifs = Counter()
    durees = []
    for e in fins.values():
        usage = e["mesures"].get("jetons_fournisseur") or {}
        totaux.update(usage)
        effectifs.update(usage.keys())
        if e["mesures"].get("duree_s") is not None:
            durees.append(e["mesures"]["duree_s"])
    return dict(orientation=plan, suspendu=suspension(base, cycle), reservations=len(debuts),
                couverture="Appels réservés par ce lanceur depuis son instrumentation. Autres appels et passé non mesurés.",
                plafond_cumule=plan.get("plan", {}).get("plafond_appels", PLAFOND_PAR_DEFAUT),
                jetons_connus=dict(totaux) or None, effectifs_par_compteur=dict(effectifs),
                cumul_durees_appels_mesurees_s=round(sum(durees), 2) if durees else None,
                issues_inconnues_classees=sum(e["resultat"] == "issue-inconnue" for e in fins.values()),
                reservations_a_reconcilier=[{"id": n, "poste": e["poste"]} for n, e in debuts if n not in fins],
                appels_hypothese=len(appels(base, cycle, plan.get("hypothese"))),
                echecs=sum(e["resultat"] == "echec" for e in fins.values()),
                reservations_sans_issue=len(debuts)-len(fins),
                usages_inconnus=sum(not fins.get(n, {}).get("mesures", {}).get("jetons_fournisseur")
                                    for n, _ in debuts),
                piste=piste, bilan=b or None, signaux=signaux)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--racine", type=Path, default=LABO)
    subs = p.add_subparsers(dest="action", required=True)
    for nom in ("piste", "orienter", "suspendre", "reactiver", "bilan", "classer-interruption", "tableau"):
        s = subs.add_parser(nom)
        s.add_argument("cycle")
        if nom == "piste":
            filiation = s.add_mutually_exclusive_group(required=True)
            filiation.add_argument("--nouvelle", action="store_true", help="ouvrir une piste sans parent")
            filiation.add_argument("--suite-de", nargs="+", metavar="CYCLE", help="cycle(s) poursuivi(s)")
            s.add_argument("--direction", choices=("egalite", "separation", "transversal"),
                           help="mandat du cycle si le titre ne le précise pas")
            s.add_argument("--portee", choices=PORTEES, help="portée de la série, héritée si les parents s’accordent")
            s.add_argument("--obstacle-general", help="obligation à traiter sur l’ensemble du problème visé")
            s.add_argument("--critere-progres", help="mesure ou obligation vérifiable sur le reste entier")
            s.add_argument("--reste-avant", help="état initial du reste entier selon ce critère")
            s.add_argument("--methode-de", nargs=2, metavar=("CYCLE", "LIBELLE"), action="append",
                           help="outil repris d’un autre cycle, avec son usage (option répétable)")
            s.add_argument("--critere-arret", required=True, help="observation qui fera réexaminer ou arrêter la piste")
        if nom == "orienter":
            s.add_argument("hypothese")
            s.add_argument("plan", type=Path)
        if nom in ("suspendre", "reactiver"):
            s.add_argument("--global", dest="global_", action="store_true")
        if nom == "suspendre":
            s.add_argument("--cause", choices=tuple(labo.CAUSES), required=True,
                           help="cause de l’arrêt, dans la liste fermée de labo.CAUSES")
        if nom == "bilan":
            s.add_argument("verdict", choices=("avance", "stagne", "derive"))
            s.add_argument("--piece")
            s.add_argument("--familles", type=int)
            s.add_argument("--conserve", help="résultat ou argument à conserver")
            s.add_argument("--ecarte", help="voie écartée et raison")
            s.add_argument("--blocage", help="ligne du tableau « Où la recherche bute » et ce qui change ou reste ouvert")
            s.add_argument("--outil-local", help="outil obtenu et portée de son apport au problème visé")
            s.add_argument("--effet-reste", choices=EFFETS_RESTE, help="effet établi sur le reste entier")
            s.add_argument("--reste-apres", help="état final du reste entier selon le critère de l’ouverture")
            s.add_argument("--reorientation", help="arbitrage motivé pour la suite de la série")
            s.add_argument("--cause", choices=tuple(labo.CAUSES),
                           help="cause, si la piste stagne, dérive ou écarte une voie")
        if nom == "classer-interruption":
            s.add_argument("reservation", type=int)
        if nom in ("suspendre", "reactiver", "bilan", "classer-interruption"):
            s.add_argument("motif")
    a = p.parse_args()
    try:
        cycle = labo.identifiant(a.cycle, "CYC")
        with transaction(a.racine, a.action != "tableau") as base:
            labo.etat(base, cycle)
            if hasattr(a, "motif"):
                labo.exiger(a.motif.strip(), "Motif requis.")
            if a.action == "piste":
                parents = [labo.identifiant(code, "CYC") for code in a.suite_de or []]
                methodes = None
                if a.methode_de:
                    methodes = {str(labo.identifiant(code, "CYC")): texte.strip()
                                for code, texte in a.methode_de}
                    labo.exiger(len(methodes) == len(a.methode_de), "Méthode déclarée deux fois pour le même cycle.")
                ouvrir_piste(base, cycle, parents, a.critere_arret, direction=a.direction, methodes=methodes,
                             carte_installee=(a.racine / "carte/index.html").is_file(), portee=a.portee,
                             obstacle_general=a.obstacle_general, critere_progres=a.critere_progres,
                             reste_avant=a.reste_avant)
            elif a.action == "orienter":
                orienter(base, cycle, a.hypothese, json.loads(a.plan.read_text()))
            elif a.action in ("suspendre", "reactiver"):
                portee = "global" if a.global_ else "cycle"
                extra = {"cause": a.cause} if a.action == "suspendre" else {}
                labo.journal(base, cycle, "interrupteur-" + portee, "direction",
                             suspendu=a.action == "suspendre", motif=a.motif, **extra)
            elif a.action == "classer-interruption":
                classer_interruption(base, cycle, a.reservation, a.motif)
            elif a.action == "bilan":
                bilan(base, cycle, a.verdict, a.motif, a.piece, a.familles,
                      conserve=a.conserve, ecarte=a.ecarte, blocage=a.blocage, outil_local=a.outil_local,
                      effet_reste=a.effet_reste, reste_apres=a.reste_apres, reorientation=a.reorientation,
                      cause=a.cause)
            print(json.dumps(tableau(base, cycle), ensure_ascii=False, indent=2))
        if a.action in ("piste", "bilan"):
            labo.publier_carte(a.racine)
    except (ValueError, OSError, sqlite3.Error) as erreur:
        p.exit(1, f"Erreur : {erreur}\n")


if __name__ == "__main__":
    main()
