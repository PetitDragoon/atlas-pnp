"""Rejouer le classement hybride et sa décision sur des feuilles finies."""

import argparse
import json
from collections import Counter
from itertools import combinations_with_replacement, product
from pathlib import Path

from precision_exacte import residu
from relevement import anf_violation


ARCHIVE = Path(__file__).with_name("hybrides.json")


def borne(n, j):
    return ((1 << n) * 3**j) // 4**j


def reconstruire(plafond, reste, bits):
    return plafond - ((plafond - reste) % (1 << bits))


def preparer(n, clauses):
    # Comptes de référence obtenus à partir des littéraux, avant toute ANF.
    violations = []
    for x in range(1 << n):
        v = 0
        for i, clause in enumerate(clauses):
            if not any(bool(x & (1 << (abs(t) - 1))) == (t > 0) for t in clause):
                v |= 1 << i
        violations.append(v)
    polynomes = [sum(1 << m for m in anf_violation(c)) for c in clauses]
    equations = []
    for h in range(1 << len(clauses)):
        p = 0
        for i, polynome in enumerate(polynomes):
            if h >> i & 1:
                p ^= polynome
        equations.append(p)
    return violations, equations


def parcours(n, clauses, bilan):
    survivants, equations = preparer(n, clauses)
    solutions = survivants.count(0)
    lignes = range(len(equations))
    prefixe = ()
    tours = []
    arret = None
    scores_decision = 0
    j = 0
    u = 1 << n
    while True:
        b = borne(n, j)
        assert len(survivants) == u and 0 <= u - solutions <= b
        if j and arret is None:
            motif = None
            if not b:
                motif = "B=0"
            elif not u:
                motif = "U=0"
            elif u > b:
                motif = "U>B"
            if motif:
                arret = {"apres_tours": j, "U": u, "B": b, "motif": motif,
                         "decision": bool(u), "scores_calcules": scores_decision}
                assert arret["decision"] == bool(solutions)
        if j and min(u, b) == 0:
            assert u == solutions and arret is not None
            break
        assert j < 3 * n
        scores = [sum((v & h).bit_count() % 2 == 0 for v in survivants) for h in lignes]
        anciens = [residu(n, prefixe + (e,), n + 1) for e in equations]
        assert anciens == scores
        bits_b = b.bit_length() if j else n + 1
        bits_w = min(u, b).bit_length() if j else n + 1
        if j:
            restes_b = [residu(n, prefixe + (e,), bits_b) for e in equations]
            restes_w = restes_b if bits_b == bits_w else [
                residu(n, prefixe + (e,), bits_w) for e in equations
            ]
            comptes_b = [reconstruire(u, r, bits_b) for r in restes_b]
            comptes_w = [reconstruire(u, r, bits_w) for r in restes_w]
            assert comptes_b == comptes_w == scores
            assert all(0 <= u - score <= min(u, b) for score in scores)
            bilan["scores_reconstruits_par_variante"] += len(scores)
            bilan["scores_a_precision_W_plus_faible"] += len(scores) * (bits_w < bits_b)
        else:
            comptes_w = anciens
            restes_w = anciens
        choix = min(lignes, key=comptes_w.__getitem__)
        choix_brut = min(lignes, key=restes_w.__getitem__)
        assert choix == min(lignes, key=scores.__getitem__)
        enroules = sum(s >= (1 << bits_w) for s in scores)
        bilan["scores_enroules_apres_le_premier_tour"] += enroules
        bilan["tours_avec_mauvais_minimum_brut"] += scores[choix_brut] > scores[choix]
        if arret is None:
            assert enroules == 0
            scores_decision += len(scores)
        tours.append({
            "j_avant_le_tour": j, "U_avant": u, "B": b,
            "bits_selon_B": bits_b, "bits_selon_W": bits_w,
            "scores": len(scores), "scores_enroules": enroules,
            "plus_grand_score": max(scores), "ligne_retenue": choix,
            "residu_retenu": restes_w[choix], "minimum_exact": scores[choix],
        })
        precedent = u
        u = comptes_w[choix]
        assert 4 * (u - solutions) <= 3 * (precedent - solutions)
        prefixe += (equations[choix],)
        survivants = [v for v in survivants if (v & choix).bit_count() % 2 == 0]
        j += 1
    bilan["formules"] += 1
    bilan["scores_parcours_exact"] += sum(t["scores"] for t in tours)
    bilan["scores_parcours_decision"] += scores_decision
    bilan["tours_parcours_exact"] += len(tours)
    bilan["arrets_NON_U_nul"] += arret["motif"] == "U=0"
    bilan["arrets_OUI_U_superieur_a_B"] += arret["motif"] == "U>B"
    bilan["arrets_compte_exact_B_nul"] += arret["motif"] == "B=0"
    bilan["decisions_OUI"] += arret["decision"]
    bilan["decisions_NON"] += not arret["decision"]
    bilan["OUI_decides_avant_la_fin_du_classement"] += bool(u) and arret["apres_tours"] < j
    return {
        "n": n, "clauses": clauses, "solutions": solutions, "arret_decision": arret,
        "premier_tour": tours[0], "dernier_tour_de_classement": tours[-1],
        "arret_classement": {"apres_tours": j, "U": u, "B": borne(n, j)},
        "premier_enroulement": next((t for t in tours if t["scores_enroules"]), None),
    }


def inversion_sur_prefixe():
    # Préfixe fourni indépendamment des trajectoires depuis le préfixe vide.
    n, j = 5, 3
    clauses = [(1,), (2,)]
    violations, equations = preparer(n, clauses)
    lignes_prefixe = (1, 1, 1)
    prefixe = tuple(equations[h] for h in lignes_prefixe)
    survivants = [v for v in violations if all((v & h).bit_count() % 2 == 0 for h in lignes_prefixe)]
    u = len(survivants)
    b = borne(n, j)
    bits = min(u, b).bit_length()
    assert u - violations.count(0) <= b < u
    lignes = range(len(equations))
    scores = [sum((v & h).bit_count() % 2 == 0 for v in survivants) for h in lignes]
    restes = [residu(n, prefixe + (e,), bits) for e in equations]
    recouvres = [reconstruire(u, r, bits) for r in restes]
    assert scores == recouvres == [16, 16, 8, 8] and restes == [0, 0, 8, 8]
    return {
        "portee": "Préfixe concret satisfaisant l'invariant. Les trois lignes répétées ne sont pas les choix gloutons depuis le préfixe vide.",
        "n": n, "clauses": clauses, "prefixe": lignes_prefixe, "solutions": violations.count(0),
        "j": j, "U": u, "B": b, "bits": bits, "scores_exacts": scores,
        "residus": restes, "scores_reconstruits": recouvres,
        "premiere_ligne_minimisant_le_residu": restes.index(min(restes)),
        "premiere_ligne_minimisant_le_compte": scores.index(min(scores)),
    }


def experience():
    bilan = Counter()
    distribution = Counter()
    catalogue = [(), (-1,), (1,), (-2,), (2,), *product((-1, 1), (-2, 2))]
    for taille in range(4):
        for formule in combinations_with_replacement(catalogue, taille):
            resultat = parcours(2, formule, bilan)
            distribution[resultat["solutions"]] += 1
    temoins = {
        "zero": (3, [(1,), (-1,)]),
        "unique": (3, [(1,), (2,), (3,)]),
        "multiple": (5, [(1, i) for i in range(2, 6)] + [(2, 3, 4)]),
        "cube_entier": (3, []),
    }
    exemples = {nom: parcours(n, clauses, bilan) for nom, (n, clauses) in temoins.items()}
    assert [x["solutions"] for x in exemples.values()] == [0, 1, 15, 8]
    assert exemples["multiple"]["premier_enroulement"] is not None
    return {
        "portee": "Feuilles à préfixe initial vide, toutes les lignes binaires distinctes, départage par masque croissant. Les résidus proviennent du relèvement tronqué spécialisé sur le cube. Les scores de référence proviennent des littéraux et sont aussi vérifiés à n+1 bits. Les comptes d’opérations ci-dessous sont des nombres de scores ou de tours des petits tests, hors construction des contrôles et interpolation.",
        "corpus_2_variables_selon_le_compte": dict(sorted(distribution.items())),
        "mesures_corpus_et_quatre_temoins": dict(sorted(bilan.items())),
        "temoins": exemples,
        "inversion_sur_prefixe_fourni": inversion_sur_prefixe(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiver", action="store_true", help="écrire les résultats vérifiés")
    args = parser.parse_args()
    resultat = experience()
    texte = json.dumps(resultat, indent=2, ensure_ascii=False) + "\n"
    if args.archiver:
        ARCHIVE.write_text(texte, encoding="utf-8")
    if ARCHIVE.read_text(encoding="utf-8") != texte:
        raise SystemExit("Le résultat diffère de l’archive.")
    print(json.dumps(resultat["mesures_corpus_et_quatre_temoins"], ensure_ascii=False))
