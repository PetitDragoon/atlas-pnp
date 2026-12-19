"""Expérience de révélation de liaisons dans la glace Ih périodique."""

import json
from collections import deque
from random import Random
from time import perf_counter

from controle_glace import controle_symbolique
from flot_glace import prolongement
from reseau_glace import composante_en_defaut, projections, reseau, sens_force, temoins


def bit_initial(e):
    return int(e % 4 in (0, 2))


def verifier_orientation(n_sites, aretes, observations, bits):
    assert len(bits) == len(aretes)
    assert all(bits[e] == b for e, b in observations.items())
    entrees = [0] * n_sites
    for extremites, b in zip(aretes, bits):
        assert b in (0, 1)
        entrees[extremites[b]] += 1
    assert all(compte == 2 for compte in entrees)


def lectures_arbre(n_sites, aretes):
    """Les flèches cachées forment un arbre couvrant, donc il reste un seul état."""
    voisins = [[] for _ in range(n_sites)]
    for e, (u, v) in enumerate(aretes):
        voisins[u].append((v, e))
        voisins[v].append((u, e))
    arbre = set()
    degres = [0] * n_sites
    vus = {0}
    file = deque([0])
    while file:
        u = file.popleft()
        for v, e in voisins[u]:
            if v not in vus:
                vus.add(v)
                file.append(v)
                arbre.add(e)
                degres[v] += 1
                degres[u] += 1
    assert len(arbre) == n_sites - 1
    # Préférer un bit intérieur, que la seule lecture d'une feuille ne fixe pas.
    def priorite(e):
        u, v = aretes[e]
        return (min(degres[u], degres[v]), -e)
    dernier = max(arbre, key=priorite)
    lectures = [(e, bit_initial(e)) for e in range(len(aretes)) if e not in arbre]
    return lectures + [(dernier, 1 - bit_initial(dernier))]


def lire_bit(n_sites, aretes, avant, temoin, e):
    """Prédire avant lecture et vérifier le certificat de coupure si le bit est forcé."""
    bit, region = sens_force(n_sites, aretes, avant, temoin, e)
    if bit is None:
        return {"sens_force": None}
    essai = {**avant, e: 1 - bit}
    entrees = sorties = libres = 0
    for i, (u, v) in enumerate(aretes):
        if (u in region) == (v in region):
            continue
        if i not in essai:
            libres += 1
        elif aretes[i][essai[i]] in region:
            entrees += 1
        else:
            sorties += 1
    assert abs(entrees - sorties) > libres
    certificat = dict(sens_force=bit, sites_coupure=len(region), entrees_visibles=entrees,
                      sorties_visibles=sorties, bord_libre=libres)
    if len(region) <= 8:
        certificat["indices_sites"] = sorted(region)
    return certificat


def mesurer_paire(coords, aretes, lectures, region=None):
    n_sites = len(coords)
    avant = dict(lectures[:-1])
    e, b = lectures[-1]
    assert e not in avant and b != bit_initial(e)
    apres = {**avant, e: b}
    temoin = prolongement(n_sites, aretes, avant)
    assert temoin is not None
    verifier_orientation(n_sites, aretes, avant, temoin)
    prediction = lire_bit(n_sites, aretes, avant, temoin, e)
    assert prediction["sens_force"] == 1 - b
    # Contrôle positif avec exactement le même masque que le cas incompatible.
    correct = {**avant, e: 1 - b}
    temoin_correct = prolongement(n_sites, aretes, correct)
    assert temoin_correct is not None
    verifier_orientation(n_sites, aretes, correct, temoin_correct)
    debut = perf_counter()
    incompatible = prolongement(n_sites, aretes, apres) is None
    duree = perf_counter() - debut
    assert incompatible and all(projections(coords, aretes, avant))
    sites_ok, tranches_ok = projections(coords, aretes, apres)
    assert composante_en_defaut(n_sites, aretes, avant) is None
    certificat = composante_en_defaut(n_sites, aretes, apres)
    ligne = dict(lues_avant=len(avant), derniere_liaison=e, sens_lu=b,
                 avant_possible=True, sens_oppose_possible=True,
                 apres_possible=False, refus_sites=not sites_ok,
                 refus_sites_et_tranches=not tranches_ok, composante_en_defaut=certificat,
                 prediction_avant_lecture=prediction,
                 flot_refus_ms=round(duree * 1000, 3))
    if region is not None:
        # Avec toute la frontière fixée, autant de têtes dedans que dehors.
        frontiere = {i for i, (u, v) in enumerate(aretes) if (u in region) != (v in region)}
        assert frontiere == apres.keys()
        entrantes = sum(aretes[i][apres[i]] in region for i in frontiere)
        flux = 2 * entrantes - len(frontiere)
        assert abs(flux) == 2
        ligne.update(sites_region=len(region), bord=len(frontiere), flux_entrant_net=flux)
    else:
        assert temoin == temoin_correct
        ligne["prolongements_avant"] = 1
    return ligne


def premiere_extinction(lectures, possible, borne):
    """Premier préfixe refusé. Toutes les conditions testées sont monotones."""
    if possible(dict(lectures[:borne])):
        return None
    bas, haut = 0, borne
    while haut - bas > 1:
        milieu = (bas + haut) // 2
        if possible(dict(lectures[:milieu])):
            bas = milieu
        else:
            haut = milieu
    return haut


def trajectoire(coords, aretes, graine):
    alea = Random(graine)
    ordre = list(range(len(aretes)))
    alea.shuffle(ordre)
    lectures = [(e, alea.randrange(2)) for e in ordre]
    n_sites = len(coords)
    sites = premiere_extinction(lectures, lambda obs: projections(coords, aretes, obs)[0],
                                len(aretes))
    tranches = premiere_extinction(lectures, lambda obs: projections(coords, aretes, obs)[1],
                                   sites or len(aretes))
    def possible(obs):
        return prolongement(n_sites, aretes, obs) is not None
    exact = premiere_extinction(lectures, possible, tranches or len(aretes))
    certificat = None
    prediction = None
    # Contrôle indépendant au milieu d'un préfixe valide : les deux sens peuvent
    # encore être admis. Le parcours reçoit seulement l'indice de la future lecture.
    rang = (exact - 1) // 2 if exact is not None else len(lectures) // 2
    milieu = dict(lectures[:rang])
    cible = lectures[rang][0]
    controle = lire_bit(n_sites, aretes, milieu, prolongement(n_sites, aretes, milieu), cible)
    permis = [b for b in (0, 1) if possible({**milieu, cible: b})]
    assert permis == ([0, 1] if controle["sens_force"] is None else [controle["sens_force"]])
    if exact is not None:
        precedent = dict(lectures[:exact - 1])
        bits = prolongement(n_sites, aretes, precedent)
        verifier_orientation(n_sites, aretes, precedent, bits)
        assert composante_en_defaut(n_sites, aretes, precedent) is None
        observations = dict(lectures[:exact])
        assert not possible(observations)
        certificat = composante_en_defaut(n_sites, aretes, observations)
        e, b = lectures[exact - 1]
        prediction = lire_bit(n_sites, aretes, precedent, bits, e)
        assert prediction["sens_force"] == 1 - b
        assert sites is None or exact <= sites
        assert tranches is None or exact <= tranches
    liaison = None if exact is None else lectures[exact - 1]
    return dict(graine=graine, premiere_lecture_exacte=exact, liaison_et_sens=liaison,
                premier_refus_sites=sites, premier_refus_sites_et_tranches=tranches,
                composante_a_extinction=certificat, prediction_avant_lecture=prediction,
                controle_milieu={"observations": rang, "liaison": cible, "sens_admis": permis})


def campagne():
    lignes = []
    for n in (2, 4, 6, 8, 12):
        debut = perf_counter()
        coords, aretes = reseau(n)
        base = tuple(bit_initial(e) for e in range(len(aretes)))
        verifier_orientation(len(coords), aretes, {}, base)
        assert len(set(aretes)) == len(aretes) == 2 * len(coords)
        construits = temoins(coords, aretes)
        paires = {nom: mesurer_paire(coords, aretes, lectures, region)
                  for nom, (region, lectures) in construits.items()}
        paires["arbre"] = mesurer_paire(coords, aretes, lectures_arbre(len(coords), aretes))
        aleatoires = [trajectoire(coords, aretes, 20261128 + 100 * n + i)
                      for i in range(12)]
        lignes.append(dict(periode=n, sites=len(coords), liaisons=len(aretes),
                           clauses_ternaires=8 * len(coords), paires=paires, aleatoires=aleatoires,
                           duree_s=round(perf_counter() - debut, 3)))
        if n == 2:
            controle = controle_symbolique(coords, aretes, construits["anneau"][1])
            assert controle["ecarts"] == controle["temoins_invalides"] == 0
            for essai in controle["controles_directs"]:
                assert not any(essai[k] for k in ("ecarts_cnf", "ecart_flot", "ecart_attendu",
                                                   "temoin_invalide"))
    return dict(cycle="CYC-0016", controle_symbolique=controle, tailles=lignes)


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
