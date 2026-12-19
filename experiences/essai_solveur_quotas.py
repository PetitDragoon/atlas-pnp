"""Comparer le solveur par quotas à des oracles indépendants et vérifier ses témoins."""

from itertools import combinations, product
import json
from pathlib import Path
from random import Random
from runpy import run_path

from contraintes_quotas import extraire
from controle_glace import _clauses_glace
from flot_glace import prolongement
from reseau_glace import reseau
from solveur_quotas import resoudre


def variables(clauses, imposes=()):
    return {abs(lit) for c in clauses for lit in c} | {abs(lit) for lit in imposes}


def mots(noms):
    ordre = sorted(noms)
    for valeurs in product((False, True), repeat=len(ordre)):
        yield {v if bit else -v for v, bit in zip(ordre, valeurs)}


def satisfait(clauses, imposes, mot):
    return all(lit in mot for lit in imposes) and all(any(lit in mot for lit in c) for c in clauses)


def controler(clauses, imposes=(), *, attendu=None, exact=True, exposant=1, quotas_seuls=False):
    noms = variables(clauses, imposes)
    if attendu is None:
        attendu = any(satisfait(clauses, imposes, mot) for mot in mots(noms))
    sortie = resoudre(clauses, imposes=imposes, exposant=exposant, exact=exact, quotas_seuls=quotas_seuls)
    statut = sortie["statut"]
    plan = sortie["plan"]
    composantes = plan["composantes"]
    assert plan["k"] == max(map(len, composantes), default=0)
    assert plan["dans_budget"] == (plan["k"] <= plan["limite_k"])
    assert sortie["calculs_flot"] <= sortie["branches_testees"] <= sum(2 ** len(c) for c in composantes)
    if statut == "INCONNU":
        assert not exact and not plan["dans_budget"], (clauses, imposes, sortie)
        return sortie
    assert statut == ("SAT" if attendu else "UNSAT"), (clauses, imposes, sortie)
    if attendu:
        modele = sortie["modele"]
        assert len(modele) == len(noms) and {abs(lit) for lit in modele} == noms
        assert satisfait(clauses, imposes, set(modele)), (clauses, imposes, modele)
    return sortie


def campagne_petites():
    ternaires = list(product((1, -1), (2, -2), (3, -3)))
    for masque in range(256):
        clauses = [c for i, c in enumerate(ternaires) if masque & (1 << i)]
        controler(clauses)
    for cas in (ternaires, ternaires[1:]):
        assert controler(cas, exact=False, exposant=0, quotas_seuls=True)["statut"] == "INCONNU"
        assert controler(cas, exact=False, exposant=0)["statut"] in ("SAT", "UNSAT")

    rng = Random(19073)
    for i in range(250):
        noms = rng.sample(range(10, 600), rng.randint(1, 7))
        clauses = []
        for _ in range(rng.randrange(15)):
            clause = tuple(rng.choice((-1, 1)) * rng.choice(noms)
                           for _ in range(rng.randint(1, 3)))
            clauses.append(clause)
        imposes = tuple(rng.choice((-1, 1)) * rng.choice(noms) for _ in range(rng.randrange(3)))
        controler(clauses, imposes)
        controler(clauses, imposes, exact=False, exposant=i % 2)
    for clauses, imposes in (([], ()), ([()], ()), ([(9, -9)], (72,)),
                             ([], (-5, 5)), ([(8,), (-8,)], ()), ([(3, 3, 3)], (-3,))):
        controler(clauses, imposes)
    return {"sous_ensembles_des_huit_ternaires": 256, "formules_aleatoires": 250}


def campagne_extraction():
    def paires(lits):
        return [tuple(sorted((-a, -b))) for a, b in combinations(lits, 2)]

    def glace(lits):
        triples = list(combinations(lits, 3))
        return triples + [tuple(-lit for lit in c) for c in triples]

    p = paires((1, -2, 3, -4, 5))
    g = glace((-3, 4, 5, -6))
    familles = [p, g, g[:-1], p[:-1], p + g, p + paires((1, -2, 5, 6)),
                glace((1, 2, 3, 4)) + glace((1, 2, 3, -5))]
    total = 0
    for famille in familles:
        clauses = sorted({tuple(sorted(c)) for c in famille})
        quotas, _ = extraire(clauses)
        for mot in mots(variables(clauses)):
            accepte = all(q.bas <= sum(lit in mot for lit in q.lits) <= q.haut for q in quotas)
            assert accepte == satisfait(clauses, (), mot), (clauses, mot, quotas)
            total += 1
        controler(clauses)
    return {"familles_de_motifs": len(familles), "mots_sur_les_quotas": total}


def campagne_montages():
    clique = list(combinations(range(1, 101), 2))
    sortie = controler(clique, attendu=True, exposant=0, exact=False)
    assert sortie["reconnaissance"]["cliques"] == 1 and sortie["plan"]["k"] == 0
    assert sortie["branches_testees"] == sortie["calculs_flot"] == 1
    assert controler(clique, (-1, -100), attendu=False)["statut"] == "UNSAT"

    sites, aretes = reseau(2)
    glace = _clauses_glace(len(sites), aretes)
    sortie = controler(glace, attendu=True, exposant=0, exact=False)
    assert sortie["reconnaissance"]["deux_sur_quatre"] == len(sites)
    assert sortie["plan"]["k"] == 0
    rng = Random(721)
    for _ in range(32):
        obs = {e: rng.randrange(2) for e in rng.sample(range(len(aretes)), rng.randrange(1, 13))}
        imposes = tuple(e + 1 if bit else -(e + 1) for e, bit in obs.items())
        compatible = prolongement(len(sites), aretes, obs) is not None
        observe = controler(glace, imposes, attendu=compatible, exposant=0, exact=False)
        assert observe["statut"] != "INCONNU" and observe["plan"]["k"] == 0, (imposes, observe)

    grands_sites, grandes_aretes = reseau(12)
    grande_glace = _clauses_glace(len(grands_sites), grandes_aretes)
    grand = controler(grande_glace, (1,), attendu=True, exposant=0, exact=False)
    assert grand["reconnaissance"]["deux_sur_quatre"] == len(grands_sites)
    assert grand["plan"]["k"] == 0 and grand["branches_testees"] == grand["calculs_flot"] == 1

    path = Path(__file__).resolve().parents[1] / "laboratoire/07_EXPERIMENTS/CYC-0018/lampes.py"
    compiler = run_path(str(path))["reduire"]
    for lit in (1, -1):
        _, clauses, u, v = compiler(3, [(1,), (2,), (3,), (lit,)])
        for a, b in product((-1, 1), repeat=2):
            controler(clauses, (a * u, b * v))
        assert controler(clauses, (u, v))["statut"] == ("SAT" if lit > 0 else "UNSAT")
    _, compilees, u, v = compiler(100, clique)
    masque = controler(compilees, (u, v), attendu=True, exposant=0, exact=False)
    assert masque["statut"] == "SAT" and masque["reconnaissance"]["cliques"] == 1
    assert masque["plan"]["k"] == 0 and masque["branches_testees"] == masque["calculs_flot"] == 1
    return {"clauses_de_la_clique": len(clique), "sites_de_glace": len(sites),
            "observations_de_glace": 32, "montages_a_deux_lampes": 2,
            "sites_de_la_grande_glace": len(grands_sites), "clauses_de_la_grande_glace": len(grande_glace),
            "clauses_du_montage_de_100_lampes": len(compilees)}


def campagne_budget():
    cycle = [(i + 1, (i + 1) % 10 + 1, (i + 2) % 10 + 1) for i in range(10)]
    refuse = controler(cycle, attendu=True, exact=False, quotas_seuls=True)
    assert refuse["statut"] == "INCONNU" and not refuse["plan"]["dans_budget"]
    assert refuse["plan"]["k"] == 10 and refuse["branches_testees"] == 0
    assert (refuse["plan"]["taille"], refuse["plan"]["limite_k"]) == (129, 7)
    exact = controler(cycle, attendu=True, exact=True, quotas_seuls=True)
    elargi = controler(cycle, attendu=True, exposant=2, exact=False)
    assert exact["statut"] == elargi["statut"] == "SAT"
    # Dans cette famille, tous les fils sont déjà fixés quand on atteint une feuille.
    assert exact["branches_testees"] > 0 and exact["calculs_flot"] == 0

    protegee = list(combinations(range(20, 24), 2))
    deux = controler(protegee + cycle, attendu=True, exact=True)
    assert sorted(map(len, deux["plan"]["composantes"])) == [0, 10]
    paires = list(combinations((20, 21, 22), 2))
    impossible = paires + [(-a, -b) for a, b in paires]
    deux = controler(impossible + cycle, attendu=False, exposant=0, exact=False)
    assert deux["statut"] == "UNSAT" and not deux["plan"]["dans_budget"]
    return {"cycle_hors_budget": refuse["plan"]["k"],
            "branches_du_cycle_en_mode_exact": exact["branches_testees"]}


if __name__ == "__main__":
    print(json.dumps({**campagne_petites(), **campagne_extraction(),
                      **campagne_montages(), **campagne_budget()}, indent=2, ensure_ascii=False))
