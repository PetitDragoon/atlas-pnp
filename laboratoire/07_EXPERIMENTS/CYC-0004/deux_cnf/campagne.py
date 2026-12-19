"""Oracle sur les variables originales, campagnes exhaustives et mesures séparées."""

import argparse
import json
import platform
import sys
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from time import perf_counter_ns

from supports import FAUX, calculer


def exiger(condition, contexte):
    if not condition:
        raise AssertionError(contexte)


def groupes(arbre):
    """Reconstruit les ensembles de feuilles à partir de l'arbre d'entrée."""
    if arbre is None:
        return [()]
    if isinstance(arbre, int):
        return [(arbre,)]
    fils = [groupes(t) for t in arbre]
    return [g for enfant in fils for g in enfant] + [sum((enfant[-1] for enfant in fils), ())]


def satisfait(c, bits):
    return any(bool(bits & (1 << (abs(lit) - 1))) == (lit > 0) for lit in c)


def equilibre(indices):
    if len(indices) == 1:
        return indices[0]
    milieu = len(indices) // 2
    return equilibre(indices[:milieu]), equilibre(indices[milieu:])


def peigne(indices):
    t = indices[0]
    for i in indices[1:]:
        t = (t, i)
    return t


def verifier(n, clauses, arbre):
    """Énumère toutes les affectations originales, y compris les variables inutilisées."""
    noeuds = calculer(n, clauses, arbre)
    sous_arbres = groupes(arbre)
    exiger(len(noeuds) == len(sous_arbres), "nœud manquant")
    mesures = Counter(passages=1)
    pics = Counter()
    chronos = Counter()
    domaine = range(1 << n)
    verites = [[satisfait(c, x) for x in domaine] for c in clauses]
    variables = [{abs(x) for x in c} for c in clauses]
    for noeud, feuilles in zip(noeuds, sous_arbres):
        dedans = set(feuilles)
        dehors = set(range(len(clauses))) - dedans
        bord = set().union(*(variables[i] for i in dedans)) & set().union(
            *(variables[i] for i in dehors)
        )
        exiger(tuple(sorted(bord)) == noeud.bord, ("bord", clauses, arbre, feuilles))
        exiger(all(abs(l) in bord for c in noeud.support for l in c), "symbole hors bord")
        masque = sum(1 << (i - 1) for i in bord)
        prolongements = {
            x & masque for x in domaine if all(verites[i][x] for i in feuilles)
        }
        conversions = [1 << (i - 1) for i in sorted(bord)]
        for cle in range(1 << len(bord)):
            x = sum(m for i, m in enumerate(conversions) if cle & (1 << i))
            lu = all(satisfait(c, x) for c in noeud.support)
            exiger(lu == (x in prolongements), ("support", clauses, arbre, feuilles, x))
        mesures.update(noeuds=1, cles=1 << len(bord), cles_positives=len(prolongements),
                       clauses_stockees=len(noeud.support), paires=noeud.mesures.paires,
                       resolvantes_non_tautologiques=noeud.mesures.resolvantes_non_tautologiques)
        exiger(len(noeud.support) <= max(1, 2 * len(bord) ** 2), "taille locale")
        pics["largeur"] = max(pics["largeur"], len(bord))
        pics["clauses_stockees"] = max(pics["clauses_stockees"], len(noeud.support))
        pics["clauses_intermediaires"] = max(pics["clauses_intermediaires"],
                                             noeud.mesures.pic_clauses)
        if len(noeud.enfants) == 2:
            chronos["fusions"] += 1
            chronos["somme_fusions_ns"] += noeud.duree_ns
            chronos["maximum_fusion_ns"] = max(chronos["maximum_fusion_ns"], noeud.duree_ns)
    return noeuds, mesures, pics, chronos


def agreger(total, pics, chronos, mesures, maxima, temps):
    total.update(mesures)
    pics |= maxima
    chronos["fusions"] += temps["fusions"]
    chronos["somme_fusions_ns"] += temps["somme_fusions_ns"]
    chronos["maximum_fusion_ns"] = max(chronos["maximum_fusion_ns"], temps["maximum_fusion_ns"])


def campagne():
    total, pics, temps_total = Counter(), Counter(), Counter()
    resultats, chronometrages = {}, {}

    def groupe(nom, cas):
        famille, maxima, temps = Counter(), Counter(), Counter()
        for n, clauses, arbre in cas:
            _, mesures, maxima_cas, temps_cas = verifier(n, clauses, arbre)
            agreger(famille, maxima, temps, mesures, maxima_cas, temps_cas)
        resultats[nom] = {"sommes": dict(famille), "maxima": dict(maxima)}
        chronometrages[nom] = dict(temps)
        agreger(total, pics, temps_total, famille, maxima, temps)

    repertoire = ((),) + tuple((i,) for i in (-3, -2, -1, 1, 2, 3)) + tuple(
        (s * x, t * y) for x, y in combinations((1, 2, 3), 2)
        for s, t in product((-1, 1), repeat=2)
    )
    groupe("paires_exhaustives", ((3, c, (0, 1)) for c in product(repertoire, repeat=2)))
    groupe("triples_exhaustifs", ((3, c, a) for c in product(repertoire, repeat=3)
                                 for a in (((0, 1), 2), (0, (1, 2)))))

    temoins = [
        (0, (), None), (0, ((),), 0), (4, ((1, 2),), 0),
        (2, ((1, -1), (-1, -1), (-2, 2)), ((0,), ((1, 2),))),
        (3, ((1,), (-1,), (2, 3), (2, -3)), ((0, 1), (2, 3))),
        (3, ((1, 2), (-1, -2), (2, 3)), ((0, 1), 2)),
        (3, ((1, 2), (-1, 3), (-2,), (-3,)), ((0, 1), (2, 3))),
        (5, ((1, 2), (1, 3), (-1, 4), (-1, 5), (2, -2), (3, -3), (4, -4), (5, -5)),
         (((0, 1), (2, 3)), ((4, 5), (6, 7)))),
    ]
    groupe("cas_cibles", temoins)
    prive = calculer(*temoins[2])[0]
    contradiction = calculer(*temoins[4])[2]
    tautologique = calculer(*temoins[5])[2]
    non_trivial = calculer(*temoins[-1])[6]
    exiger((prive.bord, prive.support) == ((), ()), "variable privée de feuille")
    exiger((contradiction.bord, contradiction.support) == ((), FAUX), "composante isolée")
    exiger(tautologique.mesures.paires == 1 and
           tautologique.mesures.resolvantes_non_tautologiques == 0, "paire tautologique")
    exiger(non_trivial.support == ((2, 4), (2, 5), (3, 4), (3, 5)), "produit 2 × 2")
    exiger(non_trivial.mesures.paires == 4, "quatre paires")
    details = {"quatre_resolvantes": {"clauses": temoins[-1][1], "arbre": temoins[-1][2],
                                     "bord": non_trivial.bord, "support": non_trivial.support,
                                     "paires": non_trivial.mesures.paires}}

    for n in (3, 5, 8, 10, 12):
        clique = tuple(combinations(range(1, n + 1), 2))
        indices = tuple(range(len(clique)))
        groupe(f"clique_{n}", ((n, clique, a) for a in (equilibre(indices), peigne(indices))))

    tern = (1, 2, 3)
    points = (1, 2, 4)
    majorite = (points[0] & points[1]) | (points[1] & points[2]) | (points[2] & points[0])
    exiger(all(satisfait(tern, x) for x in points) and not satisfait(tern, majorite), "majorité")
    details["clause_ternaire"] = {"feuille": tern, "exterieur": ((-1,), (-2,), (-3,)),
                                 "clefs_vraies_un_bit": points, "majorite": majorite}
    enfants = ((1, 2, 4), (-4, 3))
    sorties = [any(all(satisfait(c, x | (h << 3)) for c in enfants) for h in (0, 1))
               for x in range(8)]
    exiger(sorties == [satisfait(tern, x) for x in range(8)], "fusion ternaire")
    impliques = [c for c in repertoire if all(satisfait(c, x) for x in range(8) if sorties[x])]
    exiger(impliques == [], "aucune clause non tautologique de largeur deux impliquée")
    details["fusion_ternaire"] = {"enfants": enfants, "exterieur": ((-1,), (-2,), (-3,)),
                                 "variable_oubliee": 4, "sorties": sorties,
                                 "clauses_binaires_ou_plus_courtes_impliquees": impliques}
    return ({"sommes": dict(total), "maxima": dict(pics), "ecarts": 0, "familles": resultats,
             "temoins": details}, {"familles": chronometrages, "total": dict(temps_total)})


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--verifier", type=Path, help="compare la sortie stable à la pièce déposée")
    p.add_argument("--temps", type=Path, help="fichier distinct pour les mesures de cette exécution")
    args = p.parse_args()
    debut = perf_counter_ns()
    chiffres, mesures = campagne()
    mesures.update(python=sys.version.split()[0], systeme=platform.system(),
                   architecture=platform.machine(), campagne_ns=perf_counter_ns() - debut)
    stable = json.dumps(chiffres, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
    if args.temps:
        args.temps.write_text(json.dumps(mesures, sort_keys=True, indent=2) + "\n", encoding="utf8")
    if args.verifier:
        exiger(args.verifier.read_text(encoding="utf8") == stable, "Résultats archivés différents")
        print(f"{chiffres['sommes']['passages']} passages, {chiffres['sommes']['cles']} clés conformes.")
    else:
        sys.stdout.write(stable)


if __name__ == "__main__":
    main()
