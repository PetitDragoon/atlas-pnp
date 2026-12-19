"""Rejoue les sorties sur les 256 flèches et retrouve leur classe par parcours horizontal."""

from collections import Counter
from csv import DictReader
from itertools import combinations
from math import prod
import json
from pathlib import Path
import sys

DOSSIER = Path(__file__).resolve().parent
RACINE = DOSSIER.parents[2]
sys.path.insert(0, str(RACINE / "experiences"))
from essai_glace import verifier_orientation
from glace_barriere_desaccord import supports_caches
from reseau_glace import reseau


def masques_de_depart(m, jonctions, paire):
    bords = []
    for k in range(4):
        bords.append(m)
        if jonctions & (1 << k):
            m ^= paire
    return tuple(bords)


def extraire_masques(etat):
    return tuple(sum(((etat >> (64*k + 4*i + 3)) & 1) << i for i in range(16))
                 for k in range(4))


def verifier(inventaire, detours):
    sites, aretes = reseau(4)
    catalogue = supports_caches(aretes, len(sites))
    assert Counter(map(len, catalogue)) == {6: 250, 8: 653}
    horizontaux = [[] for _ in range(4)]
    for cycle in catalogue:
        if any(e % 4 == 3 for e in cycle):
            continue
        # Ranger les liaisons autour du support avant d'en prendre une sur deux.
        ordre = [cycle[0]]
        sommet = aretes[cycle[0]][1]
        while len(ordre) < len(cycle):
            suivant, = (e for e in cycle if e != ordre[-1] and sommet in aretes[e])
            ordre.append(suivant)
            a, b = aretes[suivant]
            sommet = b if sommet == a else a
        couche = ordre[0] // 64
        tout = sum(1 << (e % 64) for e in ordre)
        alternes = sum(1 << (e % 64) for e in ordre[::2])
        horizontaux[couche].append((tout, alternes, tout ^ alternes))

    cache = [{} for _ in range(4)]
    def composante(couche, depart):
        if depart in cache[couche]:
            return cache[couche][depart]
        vus = {depart}
        file = [depart]
        for mot in file:
            for support, a, b in horizontaux[couche]:
                if (mot & support) not in (a, b):
                    continue
                suite = mot ^ support
                if suite not in vus:
                    vus.add(suite)
                    file.append(suite)
        rep = min(vus), len(vus)
        for mot in vus:
            cache[couche][mot] = rep
        return rep

    def classe(etat, masques):
        mots = tuple(composante(k, (etat >> (64*k)) & 0x7777777777777777)[0] for k in range(4))
        return masques, mots

    def controle(etat):
        bits = [(etat >> e) & 1 for e in range(256)]
        verifier_orientation(len(sites), aretes, {0: 1}, bits)

    def mot_complet(cle):
        masques, couches = cle
        mot = sum(h << (64*k) for k,h in enumerate(couches))
        for k, masque in enumerate(masques):
            for i in range(16):
                if masque & (1 << i):
                    mot |= 1 << (64*k + 4*i + 3)
        return mot

    def lire_cle(ligne):
        a, b = ligne["colonnes"]
        m = ligne["masque_initial"]
        masques = masques_de_depart(m, ligne["jonctions_bits"], (1 << a) | (1 << b))
        return masques, tuple(int(x, 16) for x in ligne["horizontales_hex"])

    exceptions = {lire_cle(ligne) for ligne in detours}
    assert len(exceptions) == len(detours)
    paires_et_jonctions = {(p,j) for p in combinations(range(16),2)
                          for j in range(16) if j.bit_count() == 2}
    assert len(inventaire) == 720
    assert {(tuple(l["colonnes"]),l["jonctions_bits"]) for l in inventaire} == paires_et_jonctions
    for profil in inventaire:
        a,b = profil["colonnes"]
        autorises = {1 << a, 1 << b}
        if a:
            autorises |= {m | 1 for m in autorises}
        secteurs = profil["secteurs"]
        assert len(secteurs) == len(autorises) and {s["bits_fixes"] for s in secteurs} == autorises
    par_secteur = Counter((tuple(l["colonnes"]), l["jonctions_bits"], l["bits_fixes"])
                          for l in detours)
    attendus = {(tuple(p["colonnes"]), p["jonctions_bits"], s["bits_fixes"]): s["classes_sans_ancre"]
                for p in inventaire for s in p["secteurs"]}
    assert par_secteur == Counter(attendus)
    assert len(attendus) == 2700
    with (DOSSIER / "b_profils.tsv").open() as f:
        mesures = {((int(l["p"]), int(l["q"])), (1 << int(l["j1"])) | (1 << int(l["j2"]))): l
                   for l in DictReader(f, delimiter="\t")}
    assert set(mesures) == paires_et_jonctions
    for profil in inventaire:
        a,b = profil["colonnes"]
        ligne = mesures[((a,b), profil["jonctions_bits"])]
        assert int(ligne["realisables"]) == sum(s["masques_realisables"] for s in profil["secteurs"])
        assert int(ligne["orientations"]) == sum(s["orientations"] for s in profil["secteurs"])
        for s in profil["secteurs"]:
            fixe = s["bits_fixes"]
            colonne = "p" if fixe & (1 << a) else "q"
            assert s["orientations"] == int(ligne[f"M0{colonne}_v0={fixe & 1}"])
    hist = Counter()
    cibles = Counter()
    effectifs = Counter()
    racines = set()
    for ligne in detours:
        cle = lire_cle(ligne)
        etat = mot_complet(cle)
        controle(etat)
        assert cle == classe(etat, extraire_masques(etat))
        assert all(x.bit_count() == 8 for x in cle[0])
        a,b = ligne["colonnes"]
        fixes = ligne["bits_fixes"]
        assert fixes == cle[0][0] & ((1 << a) | (1 << b) | 1)
        secteur = ((a,b), ligne["jonctions_bits"], fixes)
        effectifs[secteur] += prod(composante(k, h)[1] for k,h in enumerate(cle[1]))
        racines.add((secteur, ligne["racine"]))
        for cycle in ligne["cycles"]:
            assert tuple(sorted(cycle)) in catalogue
            queues, tetes = [], []
            for e in cycle:
                bit = (etat >> e) & 1
                queues.append(aretes[e][1-bit])
                tetes.append(aretes[e][bit])
            assert tetes == queues[1:] + queues[:1] or queues == tetes[1:] + tetes[:1]
            etat ^= sum(1 << e for e in cycle)
            controle(etat)
        masques = extraire_masques(etat)
        d = sum((masques[k] ^ masques[(k+1)%4]).bit_count() for k in range(4))
        poids = masques[0].bit_count()
        if d == 0:
            cible = "masques égaux"
        elif poids in (1, 15):
            cible = "poids extrême"
        else:
            assert poids == 8 and d == 4 and classe(etat, masques) not in exceptions
            cible = "classe de préparation avec ancre"
        hist[len(ligne["cycles"])] += 1
        cibles[cible] += 1
    total_racines = Counter(s for s,_ in racines)
    for p in inventaire:
        for s in p["secteurs"]:
            cle = (tuple(p["colonnes"]), p["jonctions_bits"], s["bits_fixes"])
            assert effectifs[cle] == s["orientations_sans_ancre"]
            assert total_racines[cle] == s["composantes_sans_ancre"]
    return {"longueurs_des_sorties": dict(sorted(hist.items())), "cibles": dict(cibles)}


def lire_jsonl(chemin):
    return [json.loads(ligne) for ligne in chemin.read_text().splitlines()]


if __name__ == "__main__":
    sorties = DOSSIER.parent / "RESULTS"
    resultat = verifier(lire_jsonl(sorties / "CYC-0070-profils.jsonl"),
                        lire_jsonl(sorties / "CYC-0070-detours.jsonl"))
    print(json.dumps(resultat, ensure_ascii=False, indent=2))
