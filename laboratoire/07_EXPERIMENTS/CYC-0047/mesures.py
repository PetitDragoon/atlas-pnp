"""Coûts de P et D sur T(r,h). Rejouer sans option, archiver avec --chronos."""
import argparse
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import platform
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter_ns

import direct
import projection
from commun import evaluer, lire_dimacs
from instances import arbres, dimacs, presenter


DOSSIER = Path(__file__).resolve().parent
PRINCIPAL = (9, 5)
TAILLES = ((1, 5), (3, 5), (6, 5), PRINCIPAL, (9, 1), (9, 3))
GRAINE = 4701
ROTATIONS = 6
VOIES = {
    "P": (projection.decouvrir, projection.projeter),
    "D": (direct.decouvrir, direct.compiler),
}
PHASES = ("lecture", "decouverte", "projection_ou_compilation", "decision", "total")


def oracle(mot):
    """Dans les coordonnées des ports signés, deux zéros consécutifs sont interdits."""
    return all(a or b for a, b in zip(mot, mot[1:]))


def scenarios(r):
    mots = tuple(product((0, 1), repeat=r + 1))
    return {"OUI": (mots[-1],), "NON": (mots[0],), "lot": mots}


def verifier(condition, message):
    if not condition:
        raise ValueError(message)


def preparer_entree(r, h, graine, temporaire):
    clauses, ports = arbres(r, h)
    clauses, image, _ = presenter(clauses, graine)
    octets = dimacs(clauses)
    if (r, h) == PRINCIPAL and graine is None:
        fichier = DOSSIER / "arbres-r9-h5.cnf"
        verifier(fichier.read_bytes() == octets, "L’archive principale diffère du générateur.")
    else:
        fichier = temporaire / "entree.cnf"
        fichier.write_bytes(octets)
    return fichier, tuple(image[p] for p in ports), octets


def compter(fichier, ports, octets, lots):
    """Rejouer les mouvements sur la forêt découverte, hors de tout chronométrage."""
    foret = projection.decouvrir(lire_dimacs(fichier), ports)
    graphe = direct.decouvrir(lire_dimacs(fichier), ports)
    p = projection.projeter(foret)
    d = direct.compiler(graphe)
    attendu = Counter(frozenset(pair) for pair in zip(ports, ports[1:]))
    verifier(Counter(p) == Counter(d) == attendu, "Les multiensembles de clauses divergent.")

    eliminations = insertions = 0
    bords = [set(c) for c in foret.bords]
    for v in reversed(foret.ordre):
        parent = foret.parents[v]
        if parent is not None:
            eliminations += 1
            insertions += len(bords[v])
            bords[parent].update(bords[v])
            bords[v].clear()

    clauses = len(graphe.voisins)
    incidences = sum(map(len, graphe.voisins))
    publics = sum(map(len, graphe.publics))
    litt_compiles = sum(map(len, p))
    bilans = {}
    for nom, mots in lots.items():
        verdicts = tuple(map(oracle, mots))
        for relation in (p, d):
            mesures = tuple(evaluer(relation, ports, mot) for mot in mots)
            verifier(mesures == verdicts, f"Décisions erronées pour {nom}.")
        bilans[nom] = {
            "mots_distincts": len(mots), "OUI": sum(verdicts), "NON": len(mots) - sum(verdicts),
            "preparations_par_voie": 1, "bits_valides_par_voie": len(ports) * len(mots),
            "tests_de_clauses_par_voie": len(p) * len(mots),
            "tests_de_litteraux_par_voie": litt_compiles * len(mots),
        }
    return {
        "dimacs_sha256": sha256(octets).hexdigest(), "octets_dimacs": len(octets),
        "ports_ordonnes": list(ports), "clauses": clauses, "occurrences": publics + incidences,
        "occurrences_publiques": publics, "prives": incidences // 2,
        "relation": {"clauses": len(p), "litteraux": litt_compiles,
                     "multiensemble_verifie_sur_P_D_et_paires_consecutives": True},
        "P": {"sommets_postordre": len(foret.ordre), "eliminations_privees": eliminations,
              "litteraux_copies_au_depart": sum(map(len, foret.bords)),
              "litteraux_proposes_aux_unions_parents": insertions},
        "D": {"sommets_visites_compilation": clauses, "voisins_parcourus_compilation": incidences,
              "litteraux_proposes_aux_unions_composantes": publics},
        "decisions": bilans,
    }


def passage(fichier, ports, mots, voie):
    decouvrir, compiler = VOIES[voie]
    t0 = perf_counter_ns()
    clauses = lire_dimacs(fichier)
    t1 = perf_counter_ns()
    structure = decouvrir(clauses, ports)
    t2 = perf_counter_ns()
    relation = compiler(structure)
    t3 = perf_counter_ns()
    verdicts = tuple(evaluer(relation, ports, mot) for mot in mots)
    t4 = perf_counter_ns()
    return [t1 - t0, t2 - t1, t3 - t2, t4 - t3, t4 - t0], verdicts


def chronometrer(fichier, ports, lots):
    brut = {nom: {v: [] for v in VOIES} for nom in lots}
    attendus = {nom: tuple(map(oracle, mots)) for nom, mots in lots.items()}
    noms = list(lots)
    for i in range(ROTATIONS):
        for decalage in range(len(noms)):
            nom = noms[(i + decalage) % len(noms)]
            for voie in (("P", "D") if i % 2 == 0 else ("D", "P")):
                temps, verdicts = passage(fichier, ports, lots[nom], voie)
                verifier(verdicts == attendus[nom], f"Échec du passage chronométré {nom}/{voie}.")
                brut[nom][voie].append(temps)
    return {
        nom: {v: {"passages_ns": lignes, "medianes_ns": list(map(median, zip(*lignes)))}
              for v, lignes in couples.items()}
        for nom, couples in brut.items()
    }


def verifier_chronos(archive, couts):
    verifier(archive["phases"] == list(PHASES), "Phases archivées incohérentes.")
    verifier(archive["rotations"] == ROTATIONS, "Nombre de rotations incohérent.")
    verifier(archive["couts_sha256"] == sha256(serialiser(couts)).hexdigest(),
             "Les chronos ne correspondent pas aux coûts structurels.")
    verifier(archive["cas"].keys() == couts["cas"].keys(), "Cas chronométrés incomplets.")
    for cle, scenarios_mesures in archive["cas"].items():
        verifier(scenarios_mesures.keys() == couts["cas"][cle]["decisions"].keys(),
                 "Scénarios chronométrés incomplets.")
        for couple in scenarios_mesures.values():
            verifier(couple.keys() == VOIES.keys(), "Paire chronométrée incomplète.")
            for serie in couple.values():
                lignes = serie["passages_ns"]
                verifier(len(lignes) == ROTATIONS, "Nombre de passages incohérent.")
                for t in lignes:
                    verifier(len(t) == len(PHASES) and min(t) >= 0 and sum(t[:4]) == t[-1],
                             "Temps de bout en bout incohérent.")
                verifier(serie["medianes_ns"] == list(map(median, zip(*lignes))),
                         "Médianes archivées incohérentes.")


def serialiser(objet):
    return (json.dumps(objet, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def campagne(archiver):
    couts = {
        "famille": "T(r,h)", "principal": list(PRINCIPAL), "graine_signee": GRAINE,
        "tailles_r_h": [list(t) for t in TAILLES],
        "portee": "Comptage déterministe des tailles et opérations indiquées, hors chronométrage. "
                  "Les insertions proposées comprennent les doublons. Les décisions comptent les "
                  "visites de l’évaluateur commun pour des mots valides. Les deux voies reçoivent "
                  "les mêmes octets et ports. L’oracle sur les mots utilise les coordonnées du générateur.",
        "cas": {},
    }
    temps = {}
    with TemporaryDirectory() as dossier:
        for r, h in TAILLES:
            lots = scenarios(r)
            for presentation, graine in (("originale", None), ("signee", GRAINE)):
                cle = f"r{r}-h{h}-{presentation}"
                fichier, ports, octets = preparer_entree(r, h, graine, Path(dossier))
                couts["cas"][cle] = compter(fichier, ports, octets, lots)
                if archiver:
                    temps[cle] = chronometrer(fichier, ports, lots)

    bilan = couts["cas"]["r9-h5-originale"]["decisions"]["lot"]
    verifier((bilan["OUI"], bilan["NON"]) == (144, 880), "Effectifs principaux incohérents.")
    fichier_couts = DOSSIER / "couts.json"
    fichier_chronos = DOSSIER / "chronos.json"
    if archiver:
        archive = {
            "date_utc": datetime.now(timezone.utc).isoformat(),
            "python": platform.python_version(), "systeme": platform.system(),
            "architecture": platform.machine(), "rotations": ROTATIONS, "phases": list(PHASES),
            "protocole": "Nanosecondes de perf_counter_ns. Six rotations avec alternance P,D puis D,P "
                         "et décalage cyclique des scénarios OUI, NON, lot. Chaque passage rouvre le "
                         "même fichier, redécouvre, compile une seule fois puis décide tous ses mots. "
                         "Froid logiciel par passage, processus, interpréteur et cache disque partagés. "
                         "Les ports et les tuples de bits sont déjà en mémoire. Génération, oracle, "
                         "contrôle des verdicts et comptage structurel sont hors chronométrage. "
                         "Le total va de l’ouverture du fichier à la matérialisation des verdicts.",
            "couts_sha256": sha256(serialiser(couts)).hexdigest(), "cas": temps,
        }
        verifier_chronos(archive, couts)
        fichier_couts.write_bytes(serialiser(couts))
        fichier_chronos.write_bytes(serialiser(archive))
    else:
        verifier(json.loads(fichier_couts.read_text()) == couts, "Les coûts archivés divergent.")
        verifier_chronos(json.loads(fichier_chronos.read_text()), couts)
    print(f"{len(couts['cas'])} présentations vérifiées. Cas principal : 144 OUI et 880 NON.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chronos", action="store_true", help="Mesurer et réécrire les deux archives JSON.")
    campagne(parser.parse_args().chronos)
