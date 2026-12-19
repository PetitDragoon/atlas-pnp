"""Masquer chaque implication d'un port copié par deux clauses ternaires."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import product
import json

from campagne import emballer, ports_historiques
from masquage import feuilles, geometrie, localiser, sat, selectionner
from moteur import normaliser
from substitution import compiler, compiler_noeud


def instance(n, renommer):
    """Modifier le bloc de CYC-0010 avant de reconstruire la clique extérieure."""
    clauses, indices, bord, modele = ports_historiques(n, False)
    locales = [clauses[j] for j in sorted(indices)]
    noms = {abs(lit) for clause in locales for lit in clause}
    binaires = {frozenset(c) for c in locales if len(c) == 2}
    frais = max(noms) + 1
    bloc = []
    for clause in locales:
        if len(clause) == 2 and frozenset(-lit for lit in clause) in binaires:
            bloc.extend(((*clause, frais), (*clause, -frais)))
            frais += 1
        else:
            bloc.append(clause)
    assert frais - max(noms) - 1 == 8 * (n - 1)
    return emballer(bloc, bord, modele & noms, renommer)


def absorber(clauses, bord):
    """Une passe sur les occurrences. Le bord fourni est celui de l'entrée brute."""
    formule = []
    occurrences = defaultdict(list)
    for brute in clauses:
        clause = normaliser(brute)
        if clause is None:
            continue
        i = len(formule)
        formule.append(clause)
        for lit in clause:
            if abs(lit) not in bord:
                occurrences[abs(lit)].append((i, lit))

    retirees = set()
    ajoutees = []
    for voisinage in occurrences.values():
        if len(voisinage) != 2:
            continue
        (i, lit), (j, autre) = voisinage
        if autre != -lit:
            continue
        gauche = tuple(v for v in formule[i] if v != lit)
        droite = tuple(v for v in formule[j] if v != autre)
        if gauche == droite:
            assert i not in retirees and j not in retirees
            retirees.update((i, j))
            ajoutees.append(gauche)
    return [c for i, c in enumerate(formule) if i not in retirees] + ajoutees, len(ajoutees)


def certificat(sortie, indice):
    """Rejouer la résolution responsable du refus et son test de largeur."""
    preuve = sortie.motif["resolution"]
    assert preuve["noeud"] == indice
    pivot = preuve["pivot"]
    pos, neg = set(preuve["positive"]), set(preuve["negative"])
    assert pivot in pos and -pivot in neg
    resolvante = (pos - {pivot}) | (neg - {-pivot})
    assert resolvante == set(preuve["resolvante"]) and len(resolvante) == 4
    assert all(-lit not in resolvante for lit in resolvante)
    # Vérifier les deux parents, même si l'un provient d'une étape antérieure.
    for bits in product((False, True), repeat=4):
        affectation = dict(zip(sorted(map(abs, resolvante)), bits))
        assert sat((pos, neg), affectation.copy()) == any(
            affectation[abs(lit)] == (lit > 0) for lit in resolvante)
    return preuve


def mesurer(n, renomme, oracle_jusqua):
    clauses, bloc, coordonnees, modele = instance(n, renomme)
    assert all(any((abs(lit) in modele) == (lit > 0) for lit in c) for c in clauses)
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    i = localiser(plan, bloc)
    assert feuilles(plan, i) == bloc
    bord = set(geo.variables(geo.bords[i]))
    assert bord == set(coordonnees) and geo.bords[plan.racine] == 0
    locales = [clauses[j] for j in sorted(bloc)]
    d = len({abs(lit) for c in locales for lit in c})
    prives = {abs(lit) for c in locales for lit in c} - bord
    assert set(plan.ordre[:len(prives)]) == prives
    q = d + 1
    assert len(clauses) - len(locales) == q * (q - 1) // 2

    brut = compiler_noeud(clauses, plan, geo, i)
    assert brut.statut == "refus"
    assert all(brut.stats[k] == 0 for k in ("substitutions", "condensations", "paquets", "retraits"))
    assert brut.stats["clauses_mixtes"] == len(locales) == 32 * (n - 1) + 1
    preuve = certificat(brut, i)
    racine = compiler_noeud(clauses, plan, geo, plan.racine)
    assert racine.statut == "refus" or racine.accepte(set())
    preuve_racine = certificat(racine, plan.racine) if racine.statut == "refus" else None

    reduites, nombre = absorber(locales, bord)
    assert nombre == 8 * (n - 1) and len(reduites) == 24 * (n - 1) + 1
    reparee = compiler(reduites, bord, indice=i)
    attendues = {((tuple(sorted(coordonnees[:-1])), 0),), (((coordonnees[-1],), 1),)}
    assert reparee.statut == "affine" and not reparee.visibles
    assert set(reparee.branches) == attendues
    assert reparee.stats["substitutions"] == reparee.stats["condensations"] == 4 * (n - 1)
    assert reparee.stats["paquets"] == n - 1
    reduites_racine, nombre_racine = absorber(clauses, set())
    assert nombre_racine == nombre
    racine_reparee = compiler(reduites_racine, set(), indice=plan.racine)
    assert racine_reparee.statut != "refus" and racine_reparee.accepte(set())

    mots = admis = 0
    if n <= oracle_jusqua:
        for bits in product((False, True), repeat=len(coordonnees)):
            affectation = dict(zip(coordonnees, bits))
            reference = sat(locales, affectation.copy())
            attendu = bits[-1] or sum(bits[:-1]) % 2 == 0
            vrais = {v for v in affectation if affectation[v]}
            assert reference == attendu == reparee.accepte(vrais)
            mots += 1
            admis += int(reference)
    return {
        "n": n, "presentation": "R" if renomme else "I", "clauses": len(clauses),
        "d_bloc": d, "q_clique": q, "methode": plan.methode, "noeud": i,
        "bord": len(bord), "feuilles": len(locales), "modele_global_verifie": True,
        "statut_bloc": brut.statut, "stats_bloc": brut.stats, "certificat": preuve,
        "statut_racine": racine.statut,
        "decision_racine": racine.accepte(set()) if racine.statut != "refus" else None,
        "stats_racine": racine.stats, "certificat_racine": preuve_racine, "absorptions": nombre,
        "statut_repare": reparee.statut, "stats_reparees": reparee.stats,
        "absorptions_racine": nombre_racine, "statut_racine_reparee": racine_reparee.statut,
        "decision_racine_reparee": racine_reparee.accepte(set()),
        "branches_reparees": reparee.branches, "cles_possibles": 2 ** len(bord),
        "cles_admises_par_formule": 3 * 2 ** (n - 1), "mots_oracle": mots, "admis_oracle": admis,
    }


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("tailles", type=int, nargs="*", default=[3, 4, 5, 8, 16])
    parser.add_argument("--oracle-jusqua", type=int, default=5)
    args = parser.parse_args()
    print(json.dumps([mesurer(n, r, args.oracle_jusqua)
                      for n in args.tailles for r in (False, True)], indent=2, ensure_ascii=False))
