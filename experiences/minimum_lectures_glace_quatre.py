"""Contrôle des petites coupes et du certificat minimal de la glace de période 4."""

import json
import subprocess
import tempfile
from math import comb
from pathlib import Path

from glace_motif_transportable import experience
from reseau_glace import reseau


def inventaire(aretes):
    racine = Path(__file__).resolve().parents[1]
    source = racine / "laboratoire/07_EXPERIMENTS/CYC-0046/petites_coupes.cpp"
    entree = "".join(f"{u} {v}\n" for u, v in aretes)
    with tempfile.TemporaryDirectory() as dossier:
        exe = Path(dossier) / "petites_coupes"
        subprocess.run(["c++", "-std=c++17", "-O2", str(source), "-o", str(exe)], check=True)
        sortie = subprocess.run([str(exe)], input=entree, text=True,
                                capture_output=True, check=True).stdout.splitlines()
    familles = int(sortie[0])
    assert familles == sum(comb(32, j) for j in range(7))
    coupes = {}
    for ligne in sortie[1:]:
        bord, petit_cote, nombre = map(int, ligne.split())
        assert 0 <= bord <= 12 and 0 <= petit_cote <= 6 and nombre > 0
        coupes.setdefault(bord, {})[petit_cote] = nombre
    assert coupes[0] == {0: 1}
    nombre = sum(sum(ligne.values()) for bord, ligne in coupes.items() if bord)
    assert nombre == 483776
    return dict(familles_mixtes_testees=familles, par_bord_et_petit_cote=coupes,
                coupes_non_triviales=nombre)


def couplage_entrees(aretes, observations):
    """Apparie chaque liaison à une des deux places numérotées de sa tête."""
    candidats = []
    for e, bouts in enumerate(aretes):
        sites = (bouts[observations[e]],) if e in observations else bouts
        candidats.append([2 * v + s for v in sites for s in (0, 1)])
    occupant = [-1] * len(aretes)

    def augmenter(e, visites):
        for place in candidats[e]:
            if place in visites:
                continue
            visites.add(place)
            autre = occupant[place]
            if autre == -1 or augmenter(autre, visites):
                occupant[place] = e
                return True
        return False

    for e in range(len(aretes)):
        augmenter(e, set())
    affectation = [-1] * len(aretes)
    for place, e in enumerate(occupant):
        if e != -1:
            assert place in candidats[e] and affectation[e] == -1
            affectation[e] = place
    return affectation, candidats


def verifier():
    coords, aretes = reseau(4)
    assert len(coords) == 128 and len(aretes) == 256 and len(set(aretes)) == 256
    voisins = [set() for _ in coords]
    for a, b in aretes:
        assert a % 2 == 0 and b % 2 == 1
        voisins[a].add(b)
        voisins[b].add(a)
    assert all(len(v) == 4 for v in voisins)
    maximum_commun = max(len(v & w) for i, v in enumerate(voisins) for w in voisins[:i])
    assert maximum_commun == 1
    petites = inventaire(aretes)

    temoin = experience(4)
    assert not temoin["flot_accepte"] and temoin["deductions"] == 0
    observations = dict(temoin["observations"])
    region = set(temoin["region"])
    places_region = {2 * v + s for v in region for s in (0, 1)}
    couplage, candidats = couplage_entrees(aretes, observations)
    liaisons_region = [e for e, places in enumerate(candidats) if places_region.intersection(places)]
    utilisees = [place for place in couplage if place != -1]
    assert len(places_region) == 16 and len(liaisons_region) == 15
    assert len(utilisees) == len(set(utilisees)) == 255
    assert len(places_region.intersection(utilisees)) == 15
    certificat = dict(
        taille=len(utilisees),
        objectif=len(aretes),
        places_region=sorted(places_region),
        liaisons_candidates_region=liaisons_region,
        place_par_liaison=couplage,
    )
    return dict(
        minimum=8,
        tailles_exclues=list(range(8)),
        maximum_voisins_communs=maximum_commun,
        inventaire=petites,
        temoin=temoin,
        couplage=certificat,
    )


if __name__ == "__main__":
    print(json.dumps(verifier(), ensure_ascii=False, indent=2))
