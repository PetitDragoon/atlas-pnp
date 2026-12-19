"""Mesurer des phases isolées et confronter les blocs aux témoins réservés à l'évaluation."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import groupby, product
import json
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import process_time_ns

from blocs import compiler, decouvrir, lire_dimacs, reference_28, remplacer, tomographier
from instances import dimacs, presenter, variante
from interface import MOTS, decider, huit_reglages, localiser

ICI = Path(__file__).resolve().parent
CAS = (
    "base", "etat", "recablage", "port_attache", "port_exterieur",
    "contexte_croissant", "contexte_insatisfaisable", "public", "maillon_retire",
    "pont", "jumeau",
)
HISTORIQUE = dict.fromkeys(CAS, "refus")
HISTORIQUE.update(dict.fromkeys(("base", "public", "maillon_retire"), "exact"))
HISTORIQUE.update(dict.fromkeys(("port_attache", "contexte_insatisfaisable", "jumeau"), "fusionné"))
TAILLES = ((4, 3), (8, 129), (12, 289))
GRAINES = (None, 3801)


def plages(indices):
    """Bornes inclusives, en numérotation brute à partir de 1."""
    resultat = []
    for _, elements in groupby(enumerate(indices), key=lambda paire: paire[1] - paire[0]):
        suite = [v for _, v in elements]
        resultat.append([suite[0], suite[-1]])
    return resultat


def presenter_sur_disque(fichier, n, k, cas, graine):
    brutes, ports_origine, temoins = variante(n, k, cas)
    presentees, image, ordre = presenter(brutes, graine)
    donnees = dimacs(presentees)
    if (n, k, cas, graine) == (12, 289, "etat", None):
        fichier = ICI / "cycle-12-copie-etat.cnf"
        assert fichier.read_bytes() == donnees
    else:
        fichier.write_bytes(donnees)
    clauses = tuple(lire_dimacs(fichier))
    assert clauses == presentees
    indices_ports = tuple(range(n)) if graine is None else tuple(reversed(range(n)))
    ports = tuple(image[ports_origine[i]] for i in indices_ports)
    attendus = set()
    for prives, indices in temoins:
        noms = frozenset(abs(image[v]) for v in prives)
        indices_origine = set(indices)
        lignes = tuple(i for i, j in enumerate(ordre, 1) if j in indices_origine)
        attendus.add((noms, lignes))
    ports_bloc = tuple(ports[j] for j, i in enumerate(indices_ports) if i < 3)
    return fichier, clauses, ports, indices_ports, ports_bloc, attendus


def essayer_historique(clauses, ports):
    try:
        return localiser(clauses, ports), None
    except ValueError as erreur:
        return None, str(erreur)


def classer_historique(clauses, ports, attendus, ports_bloc):
    bloc, erreur = essayer_historique(clauses, ports)
    if erreur is not None:
        return dict(statut="refus", motif=erreur)
    if (bloc.prives, bloc.indices) in attendus and bloc.ports == ports_bloc:
        statut = "exact"
    else:
        # Une fusion doit contenir strictement un bloc attendu, avec ses occurrences.
        assert any(prives <= bloc.prives and set(indices) < set(bloc.indices)
                   for prives, indices in attendus)
        statut = "fusionné"
    return dict(statut=statut, prives=len(bloc.prives), occurrences=len(bloc.indices),
                indices=plages(bloc.indices), ports=bloc.ports)


def mesurer_projection(clauses, bloc, cas):
    support, tranches = reference_28(bloc)
    direct, compteurs = huit_reglages(bloc)
    assert support == direct
    try:
        tomographie, detail = tomographier(bloc)
    except ValueError as erreur:
        assert cas == "maillon_retire"
        detail = dict(refus=str(erreur))
    else:
        assert cas != "maillon_retire" and tomographie == direct
    _, relation = compiler(bloc, support)
    for mot in MOTS:
        assert decider(relation, bloc.ports, mot).oui == (mot in direct)
    residu = remplacer(clauses, bloc, support)
    assert len(residu) == len(clauses) - len(bloc.indices) + len(relation)
    retour = dict(prives=len(bloc.prives), occurrences=len(bloc.indices),
                  indices=plages(bloc.indices), ports=bloc.ports, garde=bloc.garde,
                  mots_oui=["".join(map(str, mot)) for mot in sorted(support)],
                  relation=relation, occurrences_apres=len(residu),
                  huit_reglages=compteurs, tomographie=detail, fiche28=tranches)
    return retour, residu


def verifier_decisions(clauses, residus, ports, indices_ports, cas):
    n = len(ports)
    mots = product((0, 1), repeat=n) if n <= 8 else (
        mot + (extra,) + (0,) * (n - 4) for mot in MOTS for extra in range(2))
    verdicts = []
    for origine in mots:
        lu = tuple(origine[i] for i in indices_ports)
        oui = decider(clauses, ports, lu).oui
        for residu in residus:
            assert decider(residu, ports, lu).oui == oui
        if cas != "maillon_retire":
            attendu = sum(origine) % 2 == 0 and (origine[0] or origine[1] == origine[2])
            if cas == "public":
                attendu = attendu and (origine[1] or origine[2])
            if cas == "contexte_insatisfaisable":
                attendu = False
            assert oui == bool(attendu)
        verdicts.append(oui)
    return dict(oui=sum(verdicts), non=verdicts.count(False),
                remplacements_testes=len(residus), sha256=sha256(bytes(verdicts)).hexdigest())


def controller(n, k, cas, graine, entree):
    fichier, clauses, ports, indices_ports, ports_bloc, attendus = entree
    resultat = decouvrir(clauses, ports)
    obtenus = {(b.prives, b.indices) for b in resultat.candidats}
    assert obtenus == attendus and len(obtenus) == len(resultat.candidats)
    historique = classer_historique(clauses, ports, attendus, ports_bloc)
    assert historique["statut"] == HISTORIQUE[cas]
    blocs, residus = [], []
    for bloc in sorted(resultat.candidats, key=lambda b: b.indices):
        assert bloc.ports == ports_bloc and bloc.garde == ports[indices_ports.index(0)]
        assert bloc.clauses == tuple(clauses[i - 1] for i in bloc.indices)
        detail, residu = mesurer_projection(clauses, bloc, cas)
        blocs.append(detail)
        residus.append(residu)
    decisions = verifier_decisions(clauses, residus, ports, indices_ports, cas)
    donnees = fichier.read_bytes()
    return dict(n=n, k=k, cas=cas, graine=graine, ports=ports, octets=len(donnees),
                sha256=sha256(donnees).hexdigest(), occurrences=len(clauses),
                litteraux=sum(map(len, clauses)), composantes=resultat.composantes,
                occurrences_publiques=resultat.occurrences_publiques,
                visites_voisins=resultat.visites_voisins, candidats=blocs,
                historique=historique, decisions=decisions)


def chronometrer(entree, repetitions):
    fichier, clauses, ports, *_ = entree
    decouverte = decouvrir(clauses, ports)
    bloc, = decouverte.candidats
    calculs = (
        ("lecture_dimacs", lambda: tuple(lire_dimacs(fichier))),
        ("decouverte", lambda: decouvrir(clauses, ports)),
        ("historique", lambda: essayer_historique(clauses, ports)),
        ("fiche28", lambda: reference_28(bloc)),
        ("tomographie", lambda: tomographier(bloc)),
    )
    # Échauffement, résultats de référence et comparaisons hors intervalles chronométrés.
    references = {nom: calcul() for nom, calcul in calculs}
    assert references["lecture_dimacs"] == clauses and references["decouverte"] == decouverte
    assert references["fiche28"][0] == references["tomographie"][0]
    passages = []
    for i in range(repetitions):
        decalage = i % len(calculs)
        mesures = {}
        for nom, calcul in calculs[decalage:] + calculs[:decalage]:
            debut = process_time_ns()
            sortie = calcul()
            mesures[nom] = process_time_ns() - debut
            assert sortie == references[nom]
            del sortie
        passages.append(mesures)
    return dict(passages_ns=passages, medianes_ns={
        nom: median(lot[nom] for lot in passages) for nom, _ in calculs})


def lot_du_fichier_copie():
    fichier = ICI / "cycle-12-copie-etat.cnf"
    clauses = tuple(lire_dimacs(fichier))
    ports = tuple(range(1, 13))
    bloc, = decouvrir(clauses, ports).candidats
    support, _ = reference_28(bloc)
    assert tomographier(bloc)[0] == support
    residu = remplacer(clauses, bloc, support)
    oui = non = 0
    for mot in product((0, 1), repeat=len(ports)):
        attendu = sum(mot) % 2 == 0 and (mot[0] or mot[1] == mot[2])
        directe = decider(clauses, ports, mot).oui
        assert directe == decider(residu, ports, mot).oui == bool(attendu)
        oui += directe
        non += not directe
    print("Lot exhaustif avant et après remplacement :", oui, "OUI,", non, "NON.")


def verifier_indices_jumeaux():
    initiale, ports, _ = variante(4, 3, "jumeau")
    for graine in (None, 17):
        clauses, image, _ = presenter(initiale, graine)
        publics = tuple(image[p] for p in ports)
        premier, second = sorted(decouvrir(clauses, publics).candidats, key=lambda b: b.indices)
        support, _ = reference_28(premier)
        residu = remplacer(clauses, premier, support)
        support_second, _ = reference_28(second)
        try:
            remplacer(residu, second, support_second)
        except ValueError as erreur:
            assert "Relocaliser" in str(erreur)
        else:
            raise AssertionError("Des indices périmés ont été acceptés.")
        courant, = decouvrir(residu, publics).candidats
        assert courant.prives == second.prives
        projete, _ = reference_28(courant)
        final = remplacer(residu, courant, projete)
        assert len(final) == 20
        for mot in product((0, 1), repeat=4):
            assert decider(clauses, publics, mot).oui == decider(final, publics, mot).oui


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="enregistrer les coûts déterministes")
    parser.add_argument("--chronos", action="store_true", help="mesurer puis enregistrer les temps CPU")
    parser.add_argument("--rotations", type=int, default=5)
    parser.add_argument("--lot-copie", action="store_true", help="rejouer les 4 096 mots sur le DIMACS à 921 clauses")
    args = parser.parse_args()
    if args.lot_copie:
        lot_du_fichier_copie()
        return
    if args.rotations < 5 or args.rotations % 5:
        parser.error("Choisir un multiple positif de cinq rotations.")
    verifier_indices_jumeaux()
    controles, temps = [], []
    with TemporaryDirectory() as dossier:
        fichier = Path(dossier) / "presentation.cnf"
        for n, k in TAILLES:
            for cas in (CAS if n in (4, 12) else ("etat",)):
                for graine in GRAINES:
                    entree = presenter_sur_disque(fichier, n, k, cas, graine)
                    verif = controller(n, k, cas, graine, entree)
                    controles.append(verif)
                    if args.chronos and cas == "etat":
                        temps.append(dict(n=n, k=k, graine=graine, sha256=verif["sha256"],
                                          **chronometrer(entree, args.rotations)))
    donnees = json.dumps(controles, ensure_ascii=False, indent=2) + "\n"
    cible = ICI / "couts.json"
    if args.ecrire:
        cible.write_text(donnees, encoding="utf-8")
    assert cible.read_text(encoding="utf-8") == donnees
    if args.chronos:
        bilan = dict(horloge="process_time_ns", repetitions=args.rotations,
                     protocole="cinq phases en rotation, même candidat déjà localisé pour les deux projections",
                     controles=temps)
        (ICI / "chronos.json").write_text(json.dumps(bilan, ensure_ascii=False, indent=2) + "\n",
                                         encoding="utf-8")
    print(len(controles), "présentations ; historique", dict(Counter(
        c["historique"]["statut"] for c in controles)))


if __name__ == "__main__":
    main()
