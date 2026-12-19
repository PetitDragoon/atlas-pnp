"""Comparer le détecteur à quatre ports et celui qui cherche une dérivation."""

from dataclasses import dataclass
from itertools import product
import json
from random import Random

from controles_parite_locale import montage_controle
from decor_parite import historique
from essai_compteur_recable import paire, recabler
from essai_localisation_parite import localiser
from localiser_parite_avec_derivation import localiser_avec_derivation
from projections_sat import projeter, variables


@dataclass(frozen=True)
class Corrige:
    indices: frozenset[int]
    ports: tuple[int, ...]
    garde: int
    active: int
    parite: int
    # (position dans la formule, variable du compteur, variable du décor).
    liaisons: tuple[tuple[int, int, int], ...]


def raccorder(montage, graine, nombre):
    clauses, indices, ports, garde, active, parite = montage
    bloc = [c for i, c in enumerate(clauses) if i in indices]
    decor = [c for i, c in enumerate(clauses) if i not in indices]
    internes = sorted(variables(bloc) - ports)
    exterieurs = sorted(variables(decor) - ports)
    rng = Random(17391 + graine)
    fils = rng.sample(internes, nombre)
    bornes = rng.sample(exterieurs, nombre)
    positions = sorted(rng.sample(range(len(clauses) + nombre), nombre))
    par_position = dict(zip(positions, zip(fils, bornes)))
    # Les deux signes parcourent les quatre combinaisons sur les graines 0 à 3.
    ajoutees, indices_vises, liaisons = [], set(), []
    origine = 0
    for position in range(len(clauses) + nombre):
        if position in par_position:
            fil, borne = par_position[position]
            signes = graine + len(liaisons)
            clause = (fil if signes & 1 else -fil, borne if signes & 2 else -borne)
            ajoutees.append(clause if rng.getrandbits(1) else clause[::-1])
            liaisons.append((position, fil, borne))
        else:
            if origine in indices:
                indices_vises.add(position)
            ajoutees.append(clauses[origine])
            origine += 1
    return ajoutees, Corrige(frozenset(indices_vises), tuple(sorted(ports)), garde,
                             active, parite, tuple(liaisons))


def comparer_supports(clauses, corrige, reponse):
    """Comparer avec l'énumération des affectations du bloc et du bloc raccordé."""
    bloc = [clauses[i] for i in sorted(corrige.indices)]
    indice, fil, borne = corrige.liaisons[0]
    clause = clauses[indice]
    bord = tuple(sorted((*corrige.ports, fil)))
    support = projeter(bloc, bord)
    assert reponse["bord"] == bord and reponse["support"] == support

    # Après raccordement du fil à la clause, cacher le fil et regarder la borne.
    visibles = (*corrige.ports, borne)
    reel = projeter([*bloc, clause], visibles)
    avec_table = set()
    for mot, bit in product(reponse["support"], (0, 1)):
        valeurs = dict(zip(bord, mot))
        valeurs[borne] = bit
        if any(valeurs[abs(lit)] == (lit > 0) for lit in clause):
            avec_table.add(tuple(valeurs[nom] for nom in visibles))
    assert avec_table == reel

    autorises = projeter(bloc, corrige.ports)
    assert len(autorises) == 12 and {mot[:-1] for mot in reel} == autorises
    # Avec la seule projection sur quatre ports, fil libre peut toujours
    # satisfaire la clause binaire, quelle que soit la valeur de la borne.
    approximation = {(*mot, bit) for mot, bit in product(autorises, (0, 1))}
    en_trop = sorted(approximation - reel)
    return {
        "bord_du_bloc": list(bord), "reglages_sur_cinq_fils": len(support),
        "ports_puis_borne": list(visibles), "reglages_avec_la_liaison": len(reel),
        "reglages_avec_le_fil_oublie": len(approximation),
        "faux_reglages": len(en_trop), "premier_faux_reglage": en_trop[0] if en_trop else None,
    }


def essai(cas, graine, montage, nombre):
    clauses, corrige = raccorder(montage, graine, nombre)
    ancien, *_ = localiser(clauses)
    annonces = localiser_avec_derivation(clauses)
    # Seule la correction reçoit les étiquettes du générateur.
    cibles = []
    if nombre == 1 and cas == "recable":
        indice, fil, borne = corrige.liaisons[0]
        cibles = [r for r in annonces
                  if (r["indices"], r["ports"], r["garde"], r["active"], r["parite"],
                      r["derivation"], r["fil"], r["exterieur"]) ==
                  (corrige.indices, corrige.ports, corrige.garde, corrige.active,
                   corrige.parite, indice, fil, borne)]
    ligne = {
        "cas": cas, "graine": graine, "clauses": len(clauses),
        "derivations_plantees_base_zero": corrige.liaisons,
        "ancien_trouve_bloc_plante": corrige.indices in ancien,
        "ancien_autres_blocs": len(ancien.keys() - {corrige.indices}),
        "nouveau_annonces": len(annonces), "nouveau_cibles_exactes": len(cibles),
        "nouveau_autres_annonces": len(annonces) - len(cibles),
    }
    if cibles:
        ligne["support"] = comparer_supports(clauses, corrige, cibles[0])
    return ligne


def essai_nomme():
    formule = recabler(historique()) + [(5, 11)]
    (reponse,) = localiser_avec_derivation(formule)
    bloc, decor = formule[:19], formule[19:-1]
    ports = (1, 2, 3, 4)
    visibles = (*ports, 11)
    assert reponse["indices"] == frozenset(range(19))
    assert (reponse["derivation"], reponse["fil"], reponse["exterieur"]) == (74, 5, 11)
    assert reponse["ports"] == ports and reponse["bord"] == (*ports, 5)
    quatre = projeter(bloc, ports)
    cinq = reponse["support"]
    assert cinq == {(*mot, mot[0] ^ mot[1]) for mot in quatre}
    assert cinq == projeter(bloc, (*ports, 5))
    # mot[4] est le fil dérivé. La clause (5 OU 11) le relie à z.
    avec_liaison = {(*mot[:4], z) for mot, z in product(cinq, (0, 1)) if mot[4] or z}
    decor_visible = projeter(decor, visibles)
    exact = projeter(formule, visibles)
    oublie = {(*mot, z) for mot, z in product(quatre, (0, 1))} & decor_visible
    assert exact == avec_liaison & decor_visible and len(exact) == 4
    assert len(oublie) == 5 and oublie - exact == {(1, 1, 1, 1, 0)}
    assert (1, 1, 1, 1, 1) in exact
    return {"cas": "nomme", "clauses": len(formule), "ports_puis_borne": visibles,
            "variable_derivee": 5, "clause_ajoutee": formule[-1],
            "reglages_globaux_exacts": sorted(exact),
            "reglages_globaux_avec_le_fil_oublie": len(oublie),
            "faux_reglages_globaux": sorted(oublie - exact)}


def campagne():
    mesures = [
        essai("recable", g, paire(g)[1], 1) for g in (0, 1, 2, 3, 128, 129)
    ]
    mesures.extend(essai("leurre", g, montage_controle(g, intact=False), 1)
                   for g in (0, 1))
    mesures.append(essai("intact", 0, paire(0)[1], 0))
    mesures.append(essai("deux_liaisons", 0, paire(0)[1], 2))
    mesures.append(essai_nomme())
    return mesures


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
