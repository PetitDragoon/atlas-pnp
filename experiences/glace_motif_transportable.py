"""Huit observations de glace incompatibles pour toute période paire n >= 4."""

import json

from essai_glace import verifier_orientation
from flot_glace import prolongement
from propagation_glace import fermeture, incidences_sites
from reseau_glace import projections, reseau
from temoin_glace_periode_deux import _frontiere


def motif(n):
    if n < 4:
        raise ValueError("Le motif demande quatre couches distinctes.")
    coords, aretes = reseau(n)

    def site(q, couche, s):
        x, y = q
        return 2 * (((couche % n) * n + y) * n + x) + s

    centre = (1, 1)
    bas, haut = site(centre, 0, 0), site(centre, 1, 1)
    cibles = {centre: (2, 1), (0, 1): (0, 1), (1, 0): (1, 0)}
    chemins = []
    fleches = [(bas, site(centre, -1, 1)), (haut, site(centre, 2, 0))]
    for q, cible in cibles.items():
        b, a = site(q, 0, 1), site(q, 1, 0)
        chemins.append((bas, b, a, haut))
        fleches.extend([(b, site(cible, 0, 0)), (a, site(cible, 1, 1))])
    region = {v for chemin in chemins for v in chemin}
    liaisons_des_chemins = {tuple(sorted(paire)) for chemin in chemins
                           for paire in zip(chemin, chemin[1:])}
    internes = {tuple(sorted((a, b))) for a, b in aretes if a in region and b in region}
    assert len(region) == 8 and len(internes) == 9 and internes == liaisons_des_chemins
    indices = {tuple(sorted(paire)): e for e, paire in enumerate(aretes)}
    observations = {}
    for depart, arrivee in fleches:
        assert depart in region and arrivee not in region
        e = indices[tuple(sorted((depart, arrivee)))]
        observations[e] = aretes[e].index(arrivee)
    assert len(observations) == 8 and len({v for e in observations for v in aretes[e]}) == 16
    return coords, aretes, chemins, region, observations


def bilans_tranches(valeurs, aretes, observations, niveaux):
    """Retourne pour chaque niveau les entrées, sorties et liaisons libres au bord."""
    bilans = {t: {"entrantes": 0, "sortantes": 0, "libres": 0} for t in niveaux}
    for e, (a, b) in enumerate(aretes):
        u, v = valeurs[a], valeurs[b]
        if u == v:
            continue
        if e in observations:
            bit = observations[e]
            bilans[valeurs[aretes[e][bit]]]["entrantes"] += 1
            bilans[valeurs[aretes[e][1 - bit]]]["sortantes"] += 1
        else:
            bilans[u]["libres"] += 1
            bilans[v]["libres"] += 1
    return bilans


def verifier_bilans(bilans, taille_bord):
    for bilan in bilans.values():
        assert sum(bilan.values()) == taille_bord
        assert abs(bilan["sortantes"] - bilan["entrantes"]) <= bilan["libres"]


def experience(n):
    coords, aretes, chemins, region, observations = motif(n)
    etat = fermeture(aretes, incidences_sites(len(coords), aretes), observations)
    assert etat == observations and projections(coords, aretes, etat) == (True, True)
    flot_accepte = prolongement(len(coords), aretes, observations) is not None
    assert not flot_accepte
    bord = _frontiere(aretes, region, observations)
    assert (len(bord["sortantes"]), len(bord["entrantes"]), len(bord["libres"])) == (8, 0, 6)

    historiques = {}
    for axe, nom in enumerate(("x", "y", "k")):
        valeurs = [p[axe] for p in coords]
        tranches = bilans_tranches(valeurs, aretes, etat, range(n))
        verifier_bilans(tranches, 2 * n ** 2)
        historiques[nom] = tranches

    hauteur = [(x + y + ((k + v % 2) % 2)) % n for v, (x, y, k) in enumerate(coords)]
    assert all((hauteur[u] != hauteur[v]) == (e % 4 == 0) for e, (u, v) in enumerate(aretes))
    quatriemes = bilans_tranches(hauteur, aretes, etat, range(n))
    verifier_bilans(quatriemes, 2 * n ** 2)
    parite = bilans_tranches([h % 2 for h in hauteur], aretes, etat, (0, 1))
    verifier_bilans(parite, n ** 3)
    assert parite[1] == {"entrantes": 4, "sortantes": 0, "libres": n ** 3 - 4}

    ligne = dict(periode=n, sites=len(coords), liaisons=len(aretes), region=sorted(region),
                 observations=sorted(observations.items()), bord=bord,
                 liaisons_internes=sum(a in region and b in region for a, b in aretes),
                 deductions=len(etat) - len(observations),
                 tranches_historiques_verifiees=3 * n,
                 tranches_quatrieme_coordonnee_verifiees=len(quatriemes),
                 quatrieme_coupe_de_parite=parite[1],
                 flot_accepte=flot_accepte)
    if n == 4:
        ligne["chemins"] = chemins
        ligne["bilans_par_niveau"] = dict(**historiques, j=quatriemes)
        # Contrôles positifs au même endroit. Vérifier les témoins entiers du flot.
        for e in observations:
            reste = observations.copy()
            del reste[e]
            solution = prolongement(len(coords), aretes, reste)
            assert solution is not None
            verifier_orientation(len(coords), aretes, reste, solution)
        ligne["suppressions_unitaires_prolongeables"] = len(observations)
    return ligne


if __name__ == "__main__":
    print(json.dumps([experience(n) for n in (4, 6, 8, 12, 16)], ensure_ascii=False, indent=2))
