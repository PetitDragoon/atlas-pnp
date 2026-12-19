"""Campagne déterministe sur le sélecteur figé. Exécuter avec python3 -B."""

import argparse
from collections import Counter
from contextlib import nullcontext
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
import platform
import random
import sys
from time import perf_counter
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from executer import decrire, executer, geometrie
from regle import selectionner

DOSSIER = Path(__file__).resolve().parent
CYCLE4 = DOSSIER.parent / "CYC-0004"
sys.path.insert(0, str(CYCLE4))
from encodage_hwb import instance, sat

GRAINES = (None, 17, 73)
PLAFOND_INSPECTIONS = 16_000_000
PLAFOND_CELLULES = 1 << 20
TAILLES = {
    "clique_binaire": (4, 6, 8, 12, 16, 24, 32, 40),
    "compteur": (4, 6, 8, 16, 32, 40),
    "triplets_positifs": (4, 6, 8, 12, 16, 24, 40, 56),
    "paires_xor": (3, 4, 5, 8, 12, 24, 40, 56),
}


def empreinte(objet):
    return sha256(json.dumps(objet, separators=(",", ":")).encode()).hexdigest()


def generer(famille, n):
    x = list(range(1, n + 1))
    if famille == "compteur":
        x, _, compteur, multiplexeur, dehors = instance(n)
        return compteur + multiplexeur + dehors, x
    if famille == "clique_binaire":
        return list(combinations(x, 2)), x
    if famille == "triplets_positifs":
        return list(combinations(x, 3)), x
    if famille == "paires_xor":
        clauses = []
        for y, (a, b) in enumerate(combinations(x, 2), n + 1):
            clauses.extend(((a, b, -y), (a, -b, y), (-a, b, y), (-a, -b, -y)))
        return clauses, x
    raise ValueError(famille)


def transformer(clauses, graine):
    noms = sorted({abs(lit) for c in clauses for lit in c})
    if graine is None:
        return clauses, {v: v for v in noms}
    hasard = random.Random(graine)
    images = noms.copy()
    hasard.shuffle(images)
    renommer = dict(zip(noms, images))
    transformees = []
    for c in clauses:
        clause = [(1 if lit > 0 else -1) * renommer[abs(lit)] for lit in c]
        hasard.shuffle(clause)
        transformees.append(tuple(clause))
    hasard.shuffle(transformees)
    return transformees, renommer


def verifier_frontieres_x(plan, geo, x):
    masque_x = sum(geo.indices[v] for v in x)
    candidats = [i for i, b in enumerate(geo.bords) if not b & ~masque_x]
    i = max(candidats, key=lambda j: geo.bords[j].bit_count())
    b = geo.bords[i].bit_count()
    return {
        "noeud": i, "b": b, "cles_vraies_par_prolongement_global": 1 << b,
        "total_prives": len(geo.noms) - len(x),
        "prives_avant_premier_x": next(j for j, v in enumerate(plan.ordre) if masque_x & geo.indices[v]),
    }


def mesurer_cas(famille, n, graine, archive=None):
    original, x = generer(famille, n)
    clauses, renommage = transformer(original, graine)
    x = [renommage[v] for v in x]
    # L'unique argument fourni au sélecteur est la suite explicite de clauses.
    plan = selectionner(clauses)
    debut = perf_counter()
    geo = geometrie(clauses, plan)
    geometrie_plan = decrire(plan, geo)
    duree_geo = perf_counter() - debut
    membre = f"{famille}/{n}/{'original' if graine is None else graine}.json"
    if archive is not None:
        archive.writestr(ZipInfo(membre), json.dumps(dict(noeuds=plan.noeuds, ordre=plan.ordre),
                                                    separators=(",", ":")), compress_type=ZIP_DEFLATED)
    cas = dict(famille=famille, n=n, graine=graine, occurrences=len(clauses), membre_plan=membre,
               entree_sha256=empreinte(clauses), arbre_sha256=empreinte(plan.noeuds),
               ordre_sha256=empreinte(plan.ordre), format=plan.format, methode=plan.methode,
               largeur_induite=plan.largeur_induite, seuil_regle=plan.seuil, taille_coeur=plan.taille_coeur,
               duree_choix_s=plan.duree_choix_s, duree_geometrie_s=duree_geo, **geometrie_plan)
    if famille == "paires_xor":
        cas["certificat_bord_x"] = verifier_frontieres_x(plan, geo, x)
    limites = []
    if cas.get("inspections_prevues", 0) > PLAFOND_INSPECTIONS:
        limites.append("inspections")
    if cas.get("cellules_max_prevues", 0) > PLAFOND_CELLULES:
        limites.append("cellules")
    if limites:
        cas.update(execution="non_materialisee", limites_depassees=limites)
    else:
        cas["execution"] = "complete"
        cas["mesures"] = executer(clauses, plan, geo, variables_oracle=8 if n <= 8 else 0)
        if plan.format == "dense":
            m = cas["mesures"]
            if m["inspections_total"] != cas["inspections_prevues"] or m["enregistrements_max"] != cas["cellules_max_prevues"]:
                raise AssertionError("Le décompte de l’exécution diffère du plan")
            if famille == "paires_xor" and m["cellules_table_toute_vraie_max"] < cas["certificat_bord_x"]["cles_vraies_par_prolongement_global"]:
                raise AssertionError("Le certificat de table pleine et la matérialisation divergent")
    debut = perf_counter()
    if famille == "compteur":
        # Petit : DPLL sans indications. Grand : chercher le prolongement de x=(1,0,...,0).
        hypothese = {} if n <= 8 else {v: v == x[0] for v in x}
        reference = sat(clauses, hypothese)
        cas["oracle_racine"] = "DPLL_sans_hypothese" if not hypothese else "DPLL_x1_vrai_autres_x_faux"
    else:
        # Les trois familles restantes admettent un témoin direct sur toutes les variables.
        principaux = set(x)
        affectation = {v: famille != "paires_xor" or v in principaux for v in geo.noms}
        reference = all(any(affectation[abs(lit)] == (lit > 0) for lit in c) for c in clauses)
        cas["oracle_racine"] = "affectation_complete_verifiee"
    cas["duree_oracle_racine_s"] = perf_counter() - debut
    if not reference or (not limites and reference != cas["mesures"]["verdict_sat"]):
        raise AssertionError(("Verdict de référence", famille, n, graine))
    cas["oracle_racine_sat"] = reference
    return cas


def controle_petites(cas):
    total = Counter()
    formats = Counter()
    for clauses in cas:
        plan = selectionner(clauses)
        geo = geometrie(clauses, plan)
        m = executer(clauses, plan, geo, variables_oracle=3)
        reference = any(all(any(a[abs(lit) - 1] == (lit > 0) for lit in c) for c in clauses)
                        for a in product((False, True), repeat=3))
        if m["verdict_sat"] != reference or m.get("noeuds_oracle", 0) != len(plan.noeuds):
            raise AssertionError(("Contrôle exhaustif", clauses))
        formats[plan.format] += 1
        total.update(formules=1, sat=int(reference), insat=int(not reference),
                     noeuds=m.get("noeuds_oracle", 0), cles=m.get("cles_oracle", 0))
    return dict(total, formats=dict(formats))


def campagne(archive=None):
    sources = [DOSSIER / f for f in ("choix.py", "separateurs.py", "regle.py", "executer.py",
                                      "campagne.py")]
    sources.extend((CYCLE4 / "encodage_hwb.py", CYCLE4 / "deux_cnf" / "supports.py"))
    alphabet = ((), (1,), (-1,), (1, -1), (1, 1), (-1, 2), (1, -1, 2), (-2, -2, 3))
    suites = (c for taille in range(4) for c in product(alphabet, repeat=taille))
    triplets = [tuple(i * s for i, s in enumerate(signes, 1))
                for signes in product((-1, 1), repeat=3)]
    cubes = (c for taille in range(9) for c in combinations(triplets, taille))
    return {
        "python": platform.python_version(),
        "sources_sha256": {p.name: sha256(p.read_bytes()).hexdigest() for p in sources},
        "plafond_inspections": PLAFOND_INSPECTIONS,
        "plafond_cellules": PLAFOND_CELLULES,
        "petites": controle_petites(suites),
        "cubes_signes": controle_petites(cubes),
        "cas": [mesurer_cas(f, n, graine, archive) for f, tailles in TAILLES.items()
                for n in tailles for graine in GRAINES],
    }


def hors_chronometrages(objet):
    if isinstance(objet, list):
        return [hors_chronometrages(x) for x in objet]
    if isinstance(objet, dict):
        return {k: hors_chronometrages(v) for k, v in objet.items() if not k.startswith("duree_")}
    return objet


def verifier_rejeu():
    reference = json.loads((DOSSIER / "mesures.json").read_text())
    recalcule = campagne()
    if hors_chronometrages(reference) != hors_chronometrages(recalcule):
        raise AssertionError("Le rejeu diffère des mesures archivées hors chronométrages")
    with ZipFile(DOSSIER / "plans.zip") as archive:
        if sorted(archive.namelist()) != sorted(c["membre_plan"] for c in reference["cas"]):
            raise AssertionError("Inventaire des plans invalide")
        for cas in reference["cas"]:
            p = json.loads(archive.read(cas["membre_plan"]))
            if empreinte(p["noeuds"]) != cas["arbre_sha256"] or empreinte(p["ordre"]) != cas["ordre_sha256"]:
                raise AssertionError(("Plan archivé différent du plan recalculé", cas["membre_plan"]))
    print("Mesures hors chronométrages et 90 plans archivés reproduits.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sortie", type=Path, help="Par défaut, écrire sur la sortie standard.")
    parser.add_argument("--plans", type=Path, help="Archiver les ordres et arbres intégraux en ZIP.")
    parser.add_argument("--verifier", action="store_true", help="Rejouer et contrôler les archives du cycle.")
    args = parser.parse_args()
    if args.verifier:
        verifier_rejeu()
        sys.exit(0)
    with ZipFile(args.plans, "w") if args.plans else nullcontext() as archive:
        texte = json.dumps(campagne(archive), ensure_ascii=False, indent=2) + "\n"
    if args.sortie:
        args.sortie.write_text(texte)
    else:
        sys.stdout.write(texte)
