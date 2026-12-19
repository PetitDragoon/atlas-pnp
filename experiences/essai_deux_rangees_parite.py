"""Mesurer un bloc dont deux prises alimentent chacune une rangée de lampes."""

from itertools import product
import json
from random import Random

from controles_parite_locale import _xor
from localiser_parite_multibranche import localiser_multibranche
from projections_sat import projeter
from resumer_liaisons_parite import liaisons_signees, resumer_liaisons


def mesurer(longueur):
    ports = (1, 2, 3, 4)
    reglage = (1, 0, 1, 0)
    bloc = _xor(1, 2, 5) + [(4, -3, 5), (4, 3, -5)] + _xor(6, 7, 5)
    gauche = tuple(range(10, 10 + longueur))
    droite = tuple(range(10 + longueur, 10 + 2 * longueur))
    liaisons = [(6, z) for z in gauche] + [(7, z) for z in droite]
    lampes = gauche + droite
    dernier = max(lampes)
    temoin_decor = dernier + 11
    decor = [(port, temoin_decor) for port in ports]
    decor += [(z, a, temoin_decor) for z in lampes for a in range(dernier + 1, dernier + 11)]
    assert all(temoin_decor in clause for clause in decor)

    source = bloc + liaisons + decor
    ordre = list(range(len(source)))
    Random(420 + longueur).shuffle(ordre)
    clauses = [source[i] for i in ordre]
    reponses = localiser_multibranche(clauses)

    indices = frozenset(i for i, ancien in enumerate(ordre) if ancien < len(bloc))
    cible, = [r for r in reponses if r["indices"] == indices and r["ports"] == ports]
    raccords = liaisons_signees(clauses, cible["liaisons"])
    assert sorted(raccords) == sorted(liaisons)
    resume = resumer_liaisons(ports, cible["bord"], cible["support"], raccords)
    assert set(resume[reglage]) == {gauche, droite}

    temoins = {mot[4:] for mot in projeter(bloc, (*ports, 6, 7)) if mot[:4] == reglage}
    assert temoins == {(0, 1), (1, 0)}
    admis = 2 * (1 << longueur) - 1
    if longueur <= 2:
        # La variable vraie du décor rend toutes ses clauses satisfaites.
        oracle = projeter(bloc + liaisons, (*ports, *lampes))
        complets = {mot[4:] for mot in oracle if mot[:4] == reglage}
        attendus = {mot for mot in product((0, 1), repeat=len(lampes))
                    if all(mot[:longueur]) or all(mot[longueur:])}
        assert complets == attendus and len(complets) == admis
    return {
        "longueur_par_rangee": longueur, "reglage_des_ports": reglage,
        "nombre_de_clauses": len(clauses), "blocs_signales": len(reponses),
        "liaisons_de_la_cible": len(raccords), "prises_possibles": sorted(temoins),
        "termes_pour_ce_reglage": resume[reglage],
        "reglages_exterieurs_possibles_avant_contraintes": 1 << len(lampes),
        "reglages_exterieurs_admis_par_la_formule": admis,
    }


if __name__ == "__main__":
    print(json.dumps([mesurer(k) for k in (1, 2, 20)], ensure_ascii=False, indent=2))
