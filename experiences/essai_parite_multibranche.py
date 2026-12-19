"""Rejouer le compteur à deux dérivations et vérifier ses réglages communs."""

import argparse
from dataclasses import replace
from itertools import product
import json

from controles_parite_locale import _bloc_direct, _xor, montage_controle
from essai_compteur_recable import paire
from essai_parite_avec_derivation import Corrige, raccorder
from localiser_parite_avec_derivation import localiser_avec_derivation
from localiser_parite_multibranche import localiser_multibranche
from projections_sat import projeter, variables
from resumer_liaisons_parite import liaisons_signees, resumer_liaisons


def verifier_sortie(clauses, sortie):
    """Contrôler chaque annonce, même si elle diffère du bloc planté."""
    indices = sortie["indices"]
    bloc = [c for i, c in enumerate(clauses) if i in indices]
    dehors = [c for i, c in enumerate(clauses) if i not in indices]
    ports, bord = sortie["ports"], sortie["bord"]
    assert tuple(sorted(variables(bloc) & variables(dehors))) == bord
    assert projeter(bloc, bord) == sortie["support"]
    position = ports.index(sortie["garde"])
    attendus = {
        mot for mot in product((0, 1), repeat=4)
        if mot[position] != sortie["active"] or (sum(mot) - mot[position]) % 2 == sortie["parite"]
    }
    assert len(attendus) == 12 and projeter(bloc, ports) == attendus

    raccords = sortie["liaisons"]
    brutes = [clauses[i] for i, _, _ in raccords]
    bornes = sorted({externe for _, _, externe in raccords})
    visibles = (*ports, *bornes)
    exacts = projeter(bloc + brutes, visibles)
    termes = resumer_liaisons(ports, bord, sortie["support"], liaisons_signees(clauses, raccords))
    predits = set()
    for bits in product((0, 1), repeat=len(bornes)):
        valeurs = dict(zip(bornes, bits))
        for mot, options in termes.items():
            if any(all(valeurs[abs(lit)] == (lit > 0) for lit in terme) for terme in options):
                predits.add((*mot, *bits))
    assert exacts == predits

    # Approximation où chaque borne est jugée séparément, à quatre ports fixés.
    marges = [{(m[:4], m[4 + i]) for m in exacts} for i in range(len(bornes))]
    separes = {
        (*mot, *bits) for mot in attendus for bits in product((0, 1), repeat=len(bornes))
        if all((mot, bit) in marge for bit, marge in zip(bits, marges))
    }
    assert exacts <= separes
    return {
        "ports_puis_bornes": visibles,
        "reglages_fils_bloc": len(sortie["support"]),
        "reglages_exacts_apres_raccordement": len(exacts),
        "reglages_en_traitant_les_bornes_separement": len(separes),
        "reglages_en_oubliant_les_liaisons": len(attendus) * 2 ** len(bornes),
        "premier_faux_reglage_des_bornes_separees": min(separes - exacts, default=None),
        "termes_du_resume_sur_les_16_reglages": sum(len(v) for v in termes.values()),
    }


def essai(nom, clauses, corrige, cible=True):
    ancien = localiser_avec_derivation(clauses)
    annonces = localiser_multibranche(clauses)
    # À partir d’ici seulement le corrigé est comparé aux résultats des détecteurs.
    attendu = (corrige.indices, corrige.ports, corrige.garde, corrige.active,
               corrige.parite, corrige.liaisons)
    trouve = None
    autres = []
    for sortie in annonces:
        mesure = verifier_sortie(clauses, sortie)
        cle = tuple(sortie[k] for k in ("indices", "ports", "garde", "active", "parite", "liaisons"))
        if cible and cle == attendu:
            assert trouve is None, "Annonce répétée"
            trouve = mesure
        else:
            autres.append({"clauses_base_zero": sorted(sortie["indices"]), "ports": sortie["ports"],
                           "garde": sortie["garde"], "active": sortie["active"],
                           "parite": sortie["parite"], "liaisons_base_zero": sortie["liaisons"]})
    assert (trouve is not None) == cible, nom
    if not cible:
        assert all(r["indices"] != corrige.indices for r in annonces), "Leurre accepté"
    return {"cas": nom, "clauses_formule": len(clauses), "clauses_bloc_plante": len(corrige.indices),
            "liaisons_plantees_base_zero": corrige.liaisons, "nombre_annonces_ancien": len(ancien),
            "nombre_annonces_nouveau": len(annonces), "bloc_plante_retrouve": trouve is not None,
            "verification_bloc_plante": trouve, "autres_explications_verifiees": autres}


def deux_voyants_opposes():
    # Le choix du bit 11 laisse chaque voyant possible pour chaque réglage admis.
    # La porte XOR les rattache au compteur, et V = NON U relie ses deux prises.
    bloc = _bloc_direct(True) + _xor(5, 11, 7) + [(7, 8), (-7, -8)]
    ports = (1, 2, 3, 4)
    bornes = (9, 10)
    decor = [(v, 20) for v in (*ports, *bornes)]
    clauses = bloc + [(7, 9), (8, 10)] + decor
    corrige = Corrige(frozenset(range(len(bloc))), ports, 4, 0, 0,
                      ((len(bloc), 7, 9), (len(bloc) + 1, 8, 10)))
    ligne = essai("deux_voyants_opposes", clauses, corrige)
    exact = projeter(clauses, (*ports, *bornes))
    parite = projeter(bloc, ports)
    assert exact == {(*mot, z, w) for mot in parite for z, w in ((0, 1), (1, 0), (1, 1))}
    assert ligne["verification_bloc_plante"]["reglages_en_traitant_les_bornes_separement"] == 48
    ligne["projection_formule_entiere"] = {
        "reglages_admis": len(exact),
        "reglages_sur_les_bornes": sorted({mot[4:] for mot in exact}),
    }
    return ligne


def campagne():
    mesures = []
    for graine in (0, 1, 2, 3, 128, 129):
        clauses, corrige = raccorder(paire(graine)[1], graine, 2)
        ligne = essai(f"recable_deux_{graine}", clauses, corrige)
        if graine == 0:
            # Certificat indépendant du repérage. Le bit en position i-1 donne la variable i.
            bits = "000010100100010001010000100110101"
            assert variables(clauses) == set(range(1, len(bits) + 1))
            assert all(any(bits[abs(lit) - 1] == ("1" if lit > 0 else "0")
                           for lit in clause) for clause in clauses)
            ligne["solution_verifiee_des_76_clauses"] = bits
        mesures.append(ligne)
    mesures.append(essai("original_deux_0", *raccorder(paire(0)[0], 0, 2)))
    mesures.append(essai("direct_deux_0", *raccorder(montage_controle(0), 0, 2)))
    for nombre in (0, 1, 3, 4):
        mesures.append(essai(f"recable_{nombre}_liaisons", *raccorder(paire(0)[1], 0, nombre)))
    for graine in (0, 1):
        mesures.append(essai(f"leurre_deux_{graine}",
                             *raccorder(montage_controle(graine, intact=False), graine, 2),
                             cible=False))
    # Répéter une même paire de noms avec un signe inversé force la borne.
    clauses, corrige = raccorder(paire(0)[1], 0, 1)
    premiere, prise, borne = corrige.liaisons[0]
    [signe_prise] = [lit for lit in clauses[premiere] if abs(lit) == prise]
    [signe_borne] = [lit for lit in clauses[premiere] if abs(lit) == borne]
    nouvelle = len(clauses)
    corrige = replace(corrige, liaisons=(*corrige.liaisons, (nouvelle, prise, borne)))
    mesures.append(essai("liaisons_avec_memes_extremites",
                         [*clauses, (-signe_prise, signe_borne)], corrige))
    mesures.append(deux_voyants_opposes())
    return mesures


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cnf-temoin", action="store_true",
                        help="écrire le DIMACS anonymisé à deux liaisons de la graine 0")
    if parser.parse_args().cnf_temoin:
        formule, _ = raccorder(paire(0)[1], 0, 2)
        print("p cnf", max(variables(formule)), len(formule))
        for clause in formule:
            print(*clause, 0)
    else:
        print(json.dumps(campagne(), indent=2, ensure_ascii=False))
