"""Contrôle de la projection 3-CNF d'un petit réseau de glace périodique."""

from itertools import combinations, product

from flot_glace import prolongement
from projection_tomographique import projeter_bloc


def _clauses_glace(n_sites, aretes):
    entrants = [[] for _ in range(n_sites)]
    for variable, (u, v) in enumerate(aretes, start=1):
        entrants[u].append(-variable)
        entrants[v].append(variable)
    clauses = []
    for site in entrants:
        if len(site) != 4:
            raise ValueError("Chaque site doit porter quatre liaisons.")
        for triplet in combinations(site, 3):
            # Au moins une entrée et au moins une sortie dans chaque triplet.
            clauses.append(triplet)
            clauses.append(tuple(-lit for lit in triplet))
    return clauses


def _equilibree(n_sites, aretes, bits):
    """Compte les flèches par leur extrémité d'arrivée, sans utiliser la CNF."""
    if len(bits) != len(aretes) or any(bit not in (0, 1) for bit in bits):
        return False
    entrees = [0] * n_sites
    for liaison, bit in zip(aretes, bits):
        entrees[liaison[bit]] += 1
    return all(nombre == 2 for nombre in entrees)


def _temoin_valide(n_sites, aretes, observations, bits):
    return (_equilibree(n_sites, aretes, bits)
            and all(bits[e] == b for e, b in observations.items()))


def _enumerer_controles(n_sites, aretes, clauses, temoin):
    # Les extrémités de la liaison 0 restent entièrement observées. Inverser
    # cette seule flèche déséquilibre donc deux sites sans réparation possible.
    extremites = set(aretes[0])
    cachees = [e for e, liaison in enumerate(aretes) if extremites.isdisjoint(liaison)][:6]
    fixe = {e: b for e, b in enumerate(temoin) if e not in cachees}
    cas = []
    for inverse in (False, True):
        observations = dict(fixe)
        if inverse:
            observations[0] ^= 1
        bits = [observations.get(e, 0) for e in range(len(aretes))]
        completions = 0
        ecarts_cnf = 0
        for valeurs in product((0, 1), repeat=len(cachees)):
            for e, bit in zip(cachees, valeurs):
                bits[e] = bit
            direct = _equilibree(n_sites, aretes, bits)
            cnf = all(any(bits[abs(lit) - 1] == (lit > 0) for lit in clause)
                      for clause in clauses)
            completions += direct
            ecarts_cnf += direct != cnf
        solution = prolongement(n_sites, aretes, observations)
        cas.append({
            "liaison_zero_inversee": inverse, "liaisons_cachees": cachees,
            "orientations_enumerees": 2 ** len(cachees), "completions": completions,
            "ecarts_cnf": ecarts_cnf, "flot_accepte": solution is not None,
            "ecart_flot": (solution is not None) != bool(completions),
            "ecart_attendu": bool(completions) != (not inverse),
            "temoin_invalide": solution is not None and not _temoin_valide(
                n_sites, aretes, observations, solution),
        })
    return cas


def controle_symbolique(coords, aretes, lectures) -> dict:
    """Compare la projection ROBDD et le flot pour chaque mot du bord donné."""
    n_sites = len(coords)
    bord = sorted(e for e, _ in lectures)
    if (len(bord) != len(set(bord))
            or any(e < 0 or e >= len(aretes) for e in bord)):
        raise ValueError("Les indices des liaisons du bord doivent être distincts et valides.")
    clauses = _clauses_glace(n_sites, aretes)
    diagramme, racine, stats = projeter_bloc(clauses, [e + 1 for e in bord])
    if racine > 1 and diagramme.nodes[racine][0] < stats["prives"]:
        raise AssertionError("Une liaison cachée subsiste dans la projection.")
    admis_robdd = admis_flot = ecarts = invalides = 0
    reference = None
    for mot in range(2 ** len(bord)):
        observations = {e: (mot >> i) & 1 for i, e in enumerate(bord)}
        symbolique = diagramme.evaluate(racine, mot, 0)
        solution = prolongement(n_sites, aretes, observations)
        possible = solution is not None
        admis_robdd += symbolique
        admis_flot += possible
        ecarts += symbolique != possible
        if possible:
            if not _temoin_valide(n_sites, aretes, observations, solution):
                invalides += 1
            elif reference is None:
                reference = solution
    if reference is None:
        raise AssertionError("Aucune orientation équilibrée vérifiée pour les contrôles directs.")
    return {
        "sites": n_sites, "liaisons": len(aretes), "clauses": len(clauses),
        "bord": bord, "configurations_visibles": 2 ** len(bord),
        "acceptees_robdd": admis_robdd, "acceptees_flot": admis_flot,
        "ecarts": ecarts, "temoins_invalides": invalides, "robdd": stats,
        "controles_directs": _enumerer_controles(n_sites, aretes, clauses, reference),
    }
