"""Compare les déductions locales à stabilisation aux mesures archivées de CYC-0016."""

import json
from hashlib import sha256
from pathlib import Path
from random import Random

from essai_glace import lectures_arbre, premiere_extinction, verifier_orientation
from flot_glace import prolongement
from propagation_glace import fermeture, incidences_sites
from reseau_glace import projections, reseau, temoins
from temoin_glace_periode_deux import temoin_periode_deux


ARCHIVE = (Path(__file__).resolve().parents[1] / "laboratoire/07_EXPERIMENTS"
           / "RESULTS/CYC-0016-glace.json")


def verifier_controle_positif(coords, aretes, incidences, observations):
    solution = prolongement(len(coords), aretes, observations)
    deductions = fermeture(aretes, incidences, observations)
    assert solution is not None and deductions is not None
    verifier_orientation(len(coords), aretes, observations, solution)
    assert all(solution[e] == b for e, b in deductions.items())
    assert projections(coords, aretes, deductions)[1]
    return deductions


def rejouer_trajectoire(coords, aretes, incidences, archive):
    alea = Random(archive["graine"])
    ordre = list(range(len(aretes)))
    alea.shuffle(ordre)
    lectures = [(e, alea.randrange(2)) for e in ordre]

    def local(obs):
        return fermeture(aretes, incidences, obs) is not None

    def local_et_tranches(obs):
        deductions = fermeture(aretes, incidences, obs)
        return deductions is not None and projections(coords, aretes, deductions)[1]

    # Aucune des deux recherches ne reçoit le rang de l'archive ni un verdict du flot.
    rang_local = premiere_extinction(lectures, local, len(lectures))
    rang_combine = premiere_extinction(lectures, local_et_tranches, rang_local or len(lectures))
    exact = archive["premiere_lecture_exacte"]
    e, b = lectures[exact - 1]
    assert [e, b] == archive["liaison_et_sens"]
    avant = dict(lectures[:exact - 1])
    deductions = verifier_controle_positif(coords, aretes, incidences, avant)
    verifier_controle_positif(coords, aretes, incidences, {**avant, e: 1 - b})
    assert prolongement(len(coords), aretes, dict(lectures[:exact])) is None

    # Le rang d'un filtre monotone est certifié par les deux préfixes adjacents.
    for i, cle in enumerate(("premier_refus_sites", "premier_refus_sites_et_tranches")):
        rang = archive[cle]
        assert projections(coords, aretes, dict(lectures[:rang - 1]))[i]
        assert not projections(coords, aretes, dict(lectures[:rang]))[i]
    return dict(graine=archive["graine"], lecture_terminale=lectures[exact - 1],
                deductions_avant=len(deductions) - len(avant), sens_deduit_avant=deductions.get(e),
                flot=exact, sites_un_passage=archive["premier_refus_sites"],
                sites_tranches_un_passage=archive["premier_refus_sites_et_tranches"],
                propagation=rang_local, propagation_et_tranches=rang_combine)


def rejouer_paire(coords, aretes, incidences, lectures, archive):
    avant = dict(lectures[:-1])
    e, b = lectures[-1]
    assert e not in avant and len(avant) == archive["lues_avant"]
    assert (e, b) == (archive["derniere_liaison"], archive["sens_lu"])
    apres = {**avant, e: b}
    verifier_controle_positif(coords, aretes, incidences, avant)
    verifier_controle_positif(coords, aretes, incidences, {**avant, e: 1 - b})
    assert prolongement(len(coords), aretes, apres) is None
    sites, tranches = projections(coords, aretes, apres)
    assert (not sites, not tranches) == (archive["refus_sites"], archive["refus_sites_et_tranches"])
    deductions = fermeture(aretes, incidences, apres)
    return dict(rang=len(lectures), lecture_terminale=(e, b), avant_possible=True,
                sens_oppose_possible=True, refus_flot=True,
                refus_sites_un_passage=not sites, refus_sites_tranches_un_passage=not tranches,
                refus_propagation=deductions is None,
                refus_propagation_et_tranches=(deductions is None
                                               or not projections(coords, aretes, deductions)[1]))


def campagne():
    donnees = ARCHIVE.read_bytes()
    archive = json.loads(donnees)
    tailles = []
    for taille in archive["tailles"]:
        coords, aretes = reseau(taille["periode"])
        assert (len(coords), len(aretes)) == (taille["sites"], taille["liaisons"])
        incidences = incidences_sites(len(coords), aretes)
        trajectoires = [rejouer_trajectoire(coords, aretes, incidences, t)
                        for t in taille["aleatoires"]]
        scenarios = {nom: lectures for nom, (_, lectures) in temoins(coords, aretes).items()}
        scenarios["arbre"] = lectures_arbre(len(coords), aretes)
        paires = {nom: rejouer_paire(coords, aretes, incidences, lectures, taille["paires"][nom])
                  for nom, lectures in scenarios.items()}
        tailles.append(dict(periode=taille["periode"], trajectoires=trajectoires, paires=paires))

    trajectoires = [t for taille in tailles for t in taille["trajectoires"]]
    paires = [p for taille in tailles for p in taille["paires"].values()]
    methodes = ("sites_un_passage", "sites_tranches_un_passage",
                "propagation", "propagation_et_tranches")
    rangs_exacts = {m: sum(t[m] == t["flot"] for t in trajectoires) for m in methodes}
    refus_construits = {m: sum(p["refus_" + m] for p in paires) for m in methodes}
    return dict(archive=ARCHIVE.name, sha256_archive=sha256(donnees).hexdigest(),
                tailles=tailles, trajectoires=len(trajectoires), rangs_exacts=rangs_exacts,
                paires=len(paires), refus_construits=refus_construits,
                temoin_periode_deux=temoin_periode_deux())


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
