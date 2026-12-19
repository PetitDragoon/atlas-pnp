"""Vérifie la barrière de progression de CYC-0059 sur le graphe étiqueté."""

import json
from collections import Counter, defaultdict
from itertools import combinations

from essai_glace import verifier_orientation
from glace_cycles_reference import retourner
from reseau_glace import reseau


TEMOIN = "5c5a5ca555c5ccc55a3c3ac535c3cca35c5c55c563c5ccc95a3c63c365a3cc99"
CHEMIN = (
    (89, 159, 156, 174, 173, 168, 171, 90),
    (223, 220, 217, 218, 232, 235, 173, 174),
    (64, 131, 129, 158, 159, 92, 93, 66),
    (128, 195, 194, 221, 223, 156, 158, 129),
)


def supports_caches(aretes, nombre_sites):
    """Réunit deux chemins simples de même longueur aux intérieurs disjoints."""
    voisins = [[] for _ in range(nombre_sites)]
    for e, (a, b) in enumerate(aretes):
        if e != 0:
            voisins[a].append((b, e))
            voisins[b].append((a, e))

    supports = set()
    for origine in range(nombre_sites):
        moities = defaultdict(list)

        def explorer(sites, liaisons):
            longueur = len(liaisons)
            dernier = sites[-1]
            if longueur >= 2 and origine < dernier:
                moities[dernier, longueur].append((set(sites[1:-1]), liaisons))
            if longueur < 4:
                for v, e in voisins[dernier]:
                    if v not in sites:
                        explorer((*sites, v), (*liaisons, e))

        explorer((origine,), ())
        for chemins in moities.values():
            for (interieur_a, a), (interieur_b, b) in combinations(chemins, 2):
                if interieur_a.isdisjoint(interieur_b):
                    supports.add(tuple(sorted(a + b)))
    return supports


def verticales(liaisons):
    """Le bit 16k+i représente la verticale d’interface k et de colonne i."""
    return sum(1 << (e // 4) for e in liaisons if e % 4 == 3)


def desaccord(masques):
    suivants = (masques >> 16) | ((masques & 0xffff) << 48)
    return masques ^ suivants


def interfaces(masques):
    return [(masques >> (16 * k)) & 0xffff for k in range(4)]


def verifier():
    sites, aretes = reseau(4)
    supports = supports_caches(aretes, len(sites))
    longueurs = Counter(map(len, supports))
    assert longueurs == {6: 250, 8: 653}
    mot = int(TEMOIN, 16)
    assert len(TEMOIN) == 64 and len(aretes) == 256
    bits = [(mot >> e) & 1 for e in range(len(aretes))]
    etapes = []
    for pas in range(len(CHEMIN) + 1):
        if pas:
            cycle = CHEMIN[pas - 1]
            assert tuple(sorted(cycle)) in supports
            retourner(aretes, bits, cycle)
        verifier_orientation(len(sites), aretes, {0: 1}, bits)
        masques = verticales(e for e, b in enumerate(bits) if b)
        par_interface = interfaces(masques)
        assert all(m.bit_count() == 8 for m in par_interface)
        if pas == 0:
            initial = desaccord(masques)
        etapes.append({"masques_hex": [f"{m:04x}" for m in par_interface],
                       "D": desaccord(masques).bit_count()})
    assert etapes[0]["masques_hex"] == ["522f", "522f", "562e", "562e"]
    assert [s["D"] for s in etapes] == [4, 6, 4, 4, 0]

    increments = Counter(desaccord(verticales(c)) for c in supports)
    histogramme = Counter()
    for delta, nombre in increments.items():
        apres = (initial ^ delta).bit_count()
        histogramme[apres] += nombre
        assert delta == 0 or apres >= 6
    assert histogramme == {4: 123, 6: 160, 8: 540, 10: 16, 12: 64}

    doubles = {a ^ b for a in increments for b in increments}
    # Zéro est disponible dans la projection. Compléter à trois termes couvre
    # donc aussi toutes les suites de zéro, un ou deux retournements.
    assert 0 in increments and all(initial ^ a not in doubles for a in increments)
    return {
        "periode": 4,
        "lecture": {"liaison": 0, "bit_A_vers_B": 1},
        "mot_hex_bit_e_de_poids_2_puissance_e": TEMOIN,
        "longueurs_des_supports": dict(sorted(longueurs.items())),
        "J_initial_hex_par_interface": [f"{j:04x}" for j in interfaces(initial)],
        "D_apres_un_support_meme_non_dirige": dict(sorted(histogramme.items())),
        "increments_distincts": len(increments),
        "sommes_de_deux_increments_distinctes": len(doubles),
        "chemin_en_liaisons": CHEMIN,
        "etapes": etapes,
        "longueur_minimale_pour_D_inferieur_a_4": 4,
        "plus_petit_pic_de_D_pour_ce_temoin": 6,
    }


if __name__ == "__main__":
    print(json.dumps(verifier(), ensure_ascii=False, indent=2))
