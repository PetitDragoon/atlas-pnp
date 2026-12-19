"""Classe les observations de zéro à cinq liaisons sur la glace de période 2."""

import json
from itertools import combinations
from math import comb

from propagation_glace import fermeture, incidences_sites
from reseau_glace import projections, reseau
from temoin_glace_periode_deux import _frontiere, _mots_complets


def geometrie(coords, aretes):
    """Identifie les coordonnées de Q4 dans la numérotation de reseau(2)."""
    points = [(x, y, k, x ^ y ^ k ^ (site % 2))
              for site, (x, y, k) in enumerate(coords)]
    assert len(set(points)) == 16
    axes = [[] for _ in range(4)]
    for e, (u, v) in enumerate(aretes):
        differences = [i for i in range(4) if points[u][i] != points[v][i]]
        assert len(differences) == 1
        axes[differences[0]].append(e)
    assert len(set(aretes)) == 32 and all(len(bord) == 8 for bord in axes)
    region = {v for v, point in enumerate(points) if point[3]}
    assert region == {1, 2, 4, 7, 8, 11, 13, 14}
    return region, axes


class FiltrePeriodeDeux:
    """Prépare les incidences et les coupes du graphe numéroté de période 2."""

    def __init__(self):
        self.coords, self.aretes = reseau(2)
        self.region, self.axes = geometrie(self.coords, self.aretes)
        self.incidences = incidences_sites(len(self.coords), self.aretes)

    def verdicts(self, observations):
        """Renvoie les deux verdicts (filtre historique, filtre avec la quatrième coupe)."""
        deductions = fermeture(self.aretes, self.incidences, observations)
        if deductions is None or not projections(self.coords, self.aretes, deductions)[1]:
            return False, False
        bord = _frontiere(self.aretes, self.region, deductions)
        desequilibre = abs(len(bord["sortantes"]) - len(bord["entrantes"]))
        return True, desequilibre <= len(bord["libres"])


def supports_par_lecture(orientations, nombre_liaisons):
    """Un bit par orientation complète. Une intersection vide certifie l'impossibilité."""
    univers = (1 << len(orientations)) - 1
    uns = [0] * nombre_liaisons
    for i, orientation in enumerate(orientations):
        marque = 1 << i
        for e, bit in enumerate(orientation):
            if bit:
                uns[e] |= marque
    return univers, [(univers ^ un, un) for un in uns]


def campagne():
    filtre = FiltrePeriodeDeux()
    coords, aretes = filtre.coords, filtre.aretes
    region, axes = filtre.region, filtre.axes
    orientations = _mots_complets(len(coords), aretes, {})
    univers, supports = supports_par_lecture(orientations, len(aretes))
    maximum = 5
    releve = [dict(lectures=k, masques=0, incompatibles=0, manques_six_tranches=0,
                   manques_apres_coupe=0) for k in range(maximum + 1)]
    manques = set()
    observations = {}

    def parcourir(debut, possibles):
        niveau = len(observations)
        ligne = releve[niveau]
        ligne["masques"] += 1
        if not possibles:
            ligne["incompatibles"] += 1
            # Un masque prolongeable ne peut être un échec de détection.
            # Les filtres utilisés ici sont exactement ceux de CYC-0020.
            historique, avec_coupe = filtre.verdicts(observations)
            if historique:
                ligne["manques_six_tranches"] += 1
                manques.add(tuple(sorted(observations.items())))
                if avec_coupe:
                    ligne["manques_apres_coupe"] += 1
        if niveau < maximum:
            for e in range(debut, len(aretes)):
                for bit, support in enumerate(supports[e]):
                    observations[e] = bit
                    parcourir(e + 1, possibles & support)
                del observations[e]

    parcourir(0, univers)
    for ligne in releve:
        k = ligne["lectures"]
        assert ligne["masques"] == comb(len(aretes), k) * 2 ** k

    # Famille construite indépendamment de la liste des erreurs du filtre.
    sortantes, entrantes = set(), set()
    for cinq in combinations(axes[3], 5):
        bits_sortants = tuple((e, int(aretes[e][0] in region)) for e in cinq)
        sortantes.add(bits_sortants)
        entrantes.add(tuple((e, 1 - bit) for e, bit in bits_sortants))
    assert manques == sortantes | entrantes
    assert not (sortantes & entrantes)
    assert all(ligne["manques_apres_coupe"] == 0 for ligne in releve)
    return dict(periode=2, sites=len(coords), liaisons=len(aretes),
                orientations_completes=len(orientations), region=sorted(region),
                bords_par_coordonnee=axes, par_cardinal=releve,
                premiere_taille_manquee=min(map(len, manques)),
                manques_cinq_sortantes=len(sortantes), manques_cinq_entrantes=len(entrantes),
                famille_des_manques_verifiee=True)


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
