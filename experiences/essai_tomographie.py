"""Campagne reproductible de projection de blocs OU/ET sur leur bord."""

import argparse
import json
import sys
from itertools import product
from pathlib import Path
from random import Random
from time import perf_counter


HISTORIQUE = (Path(__file__).resolve().parents[1] / "laboratoire"
              / "07_EXPERIMENTS" / "CYC-0012")
sys.path.insert(0, str(HISTORIQUE))
from campagne import portes_ou_et, sat


def bloc_initial(n):
    if n == 3:
        lignes = (HISTORIQUE / "contre-exemple-3-donnees.cnf").read_text().splitlines()
        clauses = []
        for ligne in lignes:
            if ligne.startswith(("c", "p")) or not ligne.strip():
                continue
            litteraux = list(map(int, ligne.split()))
            assert litteraux.pop() == 0
            clauses.append(tuple(litteraux))
        assert len(clauses) == 74
        return clauses[:19], (1, 2, 3, 4)
    clauses, indices, bord, _ = portes_ou_et(n, False)
    return [clauses[i] for i in sorted(indices)], bord


def interdire(clauses, bord, mot):
    """Ajoute la clause fausse sur ce seul mot, avec des variables fraîches."""
    lits = [(-v if bit else v) for v, bit in zip(bord, mot)]
    frais = max((*bord, *(abs(lit) for clause in clauses for lit in clause))) + 1
    premier = lits[0]
    for suivant in lits[1:-2]:
        clauses.append((premier, suivant, frais))
        premier = -frais
        frais += 1
    clauses.append((premier, *lits[-2:]))


def mot_aleatoire(n, garde, parite, rng):
    bits = [rng.randrange(2) for _ in range(n)]
    if parite is not None:
        bits[-1] = (sum(bits[:-1]) % 2) ^ parite
    return (*bits, garde)


def transformer(clauses, bord, melange, rng):
    noms = sorted(set(bord) | {abs(lit) for c in clauses for lit in c})
    images = noms.copy()
    if melange:
        rng.shuffle(images)
        images = [v if rng.randrange(2) else -v for v in images]
    image = dict(zip(noms, images))
    resultat = []
    for c in clauses:
        clause = [image[abs(lit)] * (1 if lit > 0 else -1) for lit in c]
        if melange:
            rng.shuffle(clause)
        resultat.append(tuple(clause))
    frontiere = [abs(image[v]) for v in bord]
    if melange:
        rng.shuffle(resultat)
        rng.shuffle(frontiere)
    return resultat, frontiere, image


def mot_transforme(mot, bord, image, frontiere):
    coords = {abs(image[v]): b ^ int(image[v] < 0) for v, b in zip(bord, mot)}
    return tuple(coords[v] for v in frontiere)


def oracle(clauses, frontiere, attendu):
    """Projette par DPLL puis essaie tous les modèles sur la table intégrale."""
    bord = list(frontiere)
    mots = list(product(range(2), repeat=len(bord)))
    admis = {m for m in mots if sat(clauses, dict(zip(bord, m)))}
    if attendu is not None:
        assert admis == attendu, "Le générateur a modifié la mauvaise relation"
    candidats = []
    for i, garde in enumerate(bord):
        for active, parite in product(range(2), repeat=2):
            modele = {m for m in mots if m[i] != active or (sum(m) - m[i]) % 2 == parite}
            ecart = modele - admis
            if admis <= modele and len(ecart) <= 1:
                candidats.append((garde, active, parite, next(iter(ecart), None)))
    ecarts = [sum(2 * mot[i] - 1 for mot in admis) for i in range(len(bord))]
    return candidats, {"mots": len(mots), "admis": len(admis), "marges": ecarts}


def comparer(sortie, candidats):
    obtenus = [(c["garde"], c["active"], c["parite"],
                None if c["manquant"] is None else tuple(c["manquant"]))
               for c in sortie["candidats"]]
    statut = "hors_modele"
    if len(candidats) > 1:
        statut = "ambigu"
    elif candidats:
        statut = "exact" if candidats[0][-1] is None else "un_manquant"
    assert sortie["statut"] == statut, (statut, sortie["statut"])
    assert set(candidats) == set(obtenus) and len(obtenus) == len(candidats), (candidats, obtenus)


def preparer(n, cas, melange):
    clauses, bord = bloc_initial(n)
    rng = Random(81019 + 97 * n + int(melange))
    actif = mot_aleatoire(n, 0, 0, rng)
    libre = mot_aleatoire(n, 1, None, rng)
    intrus = mot_aleatoire(n, 0, 1, rng)
    retraits = {
        "intact": (), "trou_actif": (actif,), "trou_libre": (libre,),
        "deux_trous": (actif, libre), "echange": (libre,),
        "deux_trous_et_intrus": (actif, libre), "temoins_multiples": (),
        "bord_libre": (), "zero_historique": ((0, 0, 0, 0),),
    }[cas]
    avec_intrus = cas in {"echange", "deux_trous_et_intrus"}
    frais = max(abs(lit) for clause in clauses for lit in clause) + 1
    if avec_intrus:
        # z ne peut assouplir la dernière clause que sur l'intrus désigné.
        clauses[-1] = (*clauses[-1], frais)
        clauses.extend((-frais, v if b else -v) for v, b in zip(bord, intrus))
    if cas == "temoins_multiples":
        clauses.append((frais, frais + 1))
    if cas == "bord_libre":
        clauses = []
    if cas == "zero_historique":
        # 18 est frais même dans la formule historique entière, à 17 variables.
        assert n == 3 and not melange
        clauses.extend(((1, 2, 18), (-18, 3, 4)))
    else:
        for mot in retraits:
            interdire(clauses, bord, mot)
    clauses, frontiere, image = transformer(clauses, bord, melange, rng)
    candidat = (abs(image[bord[-1]]), int(image[bord[-1]] < 0),
                sum(image[v] < 0 for v in bord[:-1]) % 2,
                mot_transforme(retraits[0], bord, image, frontiere) if len(retraits) == 1 else None)
    return clauses, frontiere, candidat, (bord, image, retraits, intrus, avec_intrus)


def mesurer(n, cas, melange, limite_oracle):
    from tomographie_parite import analyser

    debut = perf_counter()
    clauses, frontiere, candidat, spec = preparer(n, cas, melange)
    fin_preparation = perf_counter()
    # Aucun indice sur la garde, la branche, la phase ou le défaut ne franchit cette ligne.
    sortie = analyser(clauses, frontiere)
    fin_analyse = perf_counter()
    assert sortie["ordre_bord"] == frontiere
    attendus = [candidat] if cas in (
        "intact", "trou_actif", "trou_libre", "temoins_multiples", "zero_historique") else []
    detail = None
    if n <= limite_oracle:
        bord, image, retraits, intrus, avec_intrus = spec
        attendue = {mot_transforme(m, bord, image, frontiere)
                    for m in product(range(2), repeat=len(bord))
                    if (cas == "bord_libre" or m[-1] or sum(m[:-1]) % 2 == 0
                        or (avec_intrus and m == intrus)) and m not in retraits}
        verifies, detail = oracle(clauses, frontiere, attendue)
        assert set(verifies) == set(attendus)
        assert (detail["admis"], detail["marges"]) == (sortie["compte"], sortie["marges"])
    comparer(sortie, attendus)
    return {"donnees": n, "melange_signe": melange, "cas": cas, "clauses": len(clauses),
            "bord": len(frontiere), "ordre_bord": frontiere, "compte": sortie["compte"],
            "statut": sortie["statut"], "candidats": sortie["candidats"],
            "stats": sortie["stats"], "oracle": detail,
            "secondes_preparation": round(fin_preparation - debut, 6),
            "secondes_analyse": round(fin_analyse - fin_preparation, 6)}


def verifier_ambiguite():
    from tomographie_parite import analyser

    # Intersection de deux modèles sur trois bits, à une suppression de chacun.
    bord = (71, 3, 11)
    mots = list(product(range(2), repeat=3))
    attendus = {m for m in mots if (m[0] or m[1] == m[2]) and (m[1] or m[0] == m[2])}
    clauses = [tuple(-v if b else v for v, b in zip(bord, m))
               for m in mots if m not in attendus]
    candidats, detail = oracle(clauses, bord, attendus)
    assert len(candidats) == 3
    sortie = analyser(clauses, bord)
    comparer(sortie, candidats)
    assert sortie["ordre_bord"] == list(bord)
    assert (detail["admis"], detail["marges"]) == (sortie["compte"], sortie["marges"])
    return {"cas": "ambiguite", "oracle": detail, **sortie}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tailles", type=int, nargs="+", default=[3, 4, 8, 16, 32, 64, 128])
    parser.add_argument("--oracle-jusqua", type=int, default=8)
    parser.add_argument("--variantes", choices=["origine", "melange", "deux"], default="deux")
    parser.add_argument("--cas", choices=["intact", "trou_actif", "trou_libre"], nargs="+",
                        default=["intact", "trou_actif", "trou_libre"])
    args = parser.parse_args()
    if min(args.tailles) < 3:
        parser.error("La chaîne historique exige au moins trois données.")
    variantes = {"origine": (False,), "melange": (True,), "deux": (False, True)}
    mesures = [mesurer(n, cas, melange, args.oracle_jusqua)
               for n in args.tailles for melange in variantes[args.variantes] for cas in args.cas]
    controles = [mesurer(3, cas, True, 3) for cas in (
        "deux_trous", "echange", "deux_trous_et_intrus", "temoins_multiples", "bord_libre")]
    controles.append(mesurer(3, "zero_historique", False, 3))
    controles.append(verifier_ambiguite())
    print(json.dumps({"mesures": mesures, "controles": controles}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
