"""Dénombrement et certificat d'une orientation imposée en période deux."""

from itertools import combinations, product

from essai_glace import verifier_orientation
from flot_glace import prolongement
from propagation_glace import fermeture, incidences_sites
from reseau_glace import projections, reseau


def _mots_complets(n_sites, aretes, observations):
    """Énumère le produit des choix équilibrés sur les sites A, puis teste les B."""
    liaisons_a = {}
    masques_b = {}
    for e, (a, b) in enumerate(aretes):
        liaisons_a.setdefault(a, []).append(e)
        masques_b[b] = masques_b.get(b, 0) | (1 << e)
    assert set(liaisons_a).isdisjoint(masques_b)
    assert set(liaisons_a) | set(masques_b) == set(range(n_sites))
    assert all(masque.bit_count() == 4 for masque in masques_b.values())

    choix_par_site = []
    for liaisons in liaisons_a.values():
        assert len(liaisons) == 4
        choix = []
        # Un bit 1 oriente la liaison de A vers B. Choisir les deux sorties de A.
        for sorties in combinations(liaisons, 2):
            if all(int(e in sorties) == observations[e] for e in liaisons if e in observations):
                choix.append(sum(1 << e for e in sorties))
        choix_par_site.append(choix)

    solutions = set()
    for choix in product(*choix_par_site):
        # Les liaisons des différents sites A sont disjointes.
        mot = sum(choix)
        if all((mot & masque).bit_count() == 2 for masque in masques_b.values()):
            bits = tuple((mot >> e) & 1 for e in range(len(aretes)))
            verifier_orientation(n_sites, aretes, observations, bits)
            assert bits not in solutions
            solutions.add(bits)
    return solutions


def _frontiere(aretes, region, observations):
    entrantes, sortantes, libres = [], [], []
    for e, (a, b) in enumerate(aretes):
        if (a in region) == (b in region):
            continue
        if e not in observations:
            libres.append(e)
        elif aretes[e][observations[e]] in region:
            entrantes.append(e)
        else:
            sortantes.append(e)
    return {
        "region": sorted(region),
        "entrantes": entrantes,
        "sortantes": sortantes,
        "libres": libres,
        "exces_sortant_minimal": len(sortantes) - len(entrantes) - len(libres),
    }


def temoin_periode_deux() -> dict:
    """Contrôle séparément la racine à quatre liaisons et les deux choix sur 16."""
    coords, aretes = reseau(2)
    n_sites = len(coords)
    assert (n_sites, len(aretes)) == (16, 32)
    incidences = incidences_sites(n_sites, aretes)
    racine = {0: 0, 4: 1, 8: 1, 12: 0}
    masques = {"racine": racine, "16=0": {**racine, 16: 0}, "16=1": {**racine, 16: 1}}
    extremites = {site for e in masques["16=1"] for site in aretes[e]}
    assert len(extremites) == 10

    solutions = {
        nom: _mots_complets(n_sites, aretes, observations)
        for nom, observations in masques.items()
    }
    assert len(solutions["racine"]) == 16
    assert solutions["racine"] == solutions["16=0"]
    assert not solutions["16=1"]

    resultats = {}
    for nom, observations in masques.items():
        etat = fermeture(aretes, incidences, observations.copy())
        assert etat is not None and etat == observations
        deductions = len(etat) - len(observations)
        sites, tranches = projections(coords, aretes, etat)
        assert sites and tranches
        temoin = prolongement(n_sites, aretes, observations)
        assert (temoin is not None) == bool(solutions[nom])
        if temoin is not None:
            verifier_orientation(n_sites, aretes, observations, temoin)
            assert temoin in solutions[nom]
        resultats[nom] = {
            "observations": sorted(observations.items()),
            "orientations_completes": len(solutions[nom]),
            "deductions": deductions,
            "sites_acceptent": sites,
            "tranches_acceptent": tranches,
            "flot_accepte": temoin is not None,
            "temoin_flot": temoin,
        }

    region = {1, 2, 4, 7, 8, 11, 13, 14}
    frontiere = _frontiere(aretes, region, masques["16=1"])
    assert frontiere["sortantes"] == [0, 4, 8, 12, 16]
    assert frontiere["entrantes"] == [] and frontiere["libres"] == [20, 24, 28]
    assert frontiere["exces_sortant_minimal"] == 2
    return {
        "masques": resultats,
        "extremites_distinctes": sorted(extremites),
        "memes_mots_racine_et_branche_zero": solutions["racine"] == solutions["16=0"],
        "frontiere": frontiere,
    }
