"""Rejouer les contrôles indépendants de CYC-0024 sur les clauses brutes."""

from collections import Counter
from itertools import combinations, product
import json
from random import Random

from contraintes_quotas import Quota
from elimination_deux_voisins import essayer_elimination
from solveur_quotas import resoudre


def noms(clauses):
    return {abs(lit) for clause in clauses for lit in clause}


def satisfait(clauses, modele):
    return all(any(modele[abs(lit)] == (lit > 0) for lit in clause) for clause in clauses)


def oracle(clauses):
    variables = sorted(noms(clauses))
    return sum(
        satisfait(clauses, dict(zip(variables, valeurs)))
        for valeurs in product((False, True), repeat=len(variables))
    )


def direct(clauses, attendu):
    # Chaque clause devient son propre quota. Aucun regroupement issu du solveur.
    quotas = [Quota(tuple(clause), 1, len(clause)) for clause in clauses]
    statut, modele, bilan = essayer_elimination(quotas)
    assert statut == attendu, (clauses, attendu, statut)
    if statut == "SAT":
        assert set(modele) == noms(clauses) and satisfait(clauses, modele)
    else:
        assert modele is None
    if statut != "HORS_CLASSE":
        assert bilan["max_voisins"] <= 2
        assert bilan["affectations_ancres"] <= 4
    return bilan


def public(clauses, attendu, **options):
    sortie = resoudre(clauses, **options)
    assert sortie["statut"] == attendu, (clauses, attendu, sortie)
    if attendu == "SAT":
        mot = sortie["modele"]
        modele = {abs(lit): lit > 0 for lit in mot}
        assert len(mot) == len(modele) and set(modele) == noms(clauses)
        assert satisfait(clauses, modele), (clauses, mot)
    return sortie


def cercle(n):
    return [tuple((i + j) % n + 1 for j in range(3)) for i in range(n)]


def exactement_une(n):
    clauses = []
    for fenetre in cercle(n):
        clauses.append(fenetre)
        clauses.extend((-a, -b) for a, b in combinations(fenetre, 2))
    return clauses


def recabler(clauses, rng):
    variables = sorted(noms(clauses))
    images = rng.sample(range(100, 100 + 11 * len(variables)), len(variables))
    permutation = {v: image * rng.choice((-1, 1)) for v, image in zip(variables, images)}
    resultat = []
    for clause in clauses:
        ligne = [permutation[abs(lit)] if lit > 0 else -permutation[abs(lit)] for lit in clause]
        rng.shuffle(ligne)
        resultat.append(tuple(ligne))
    rng.shuffle(resultat)
    return resultat


def campagne_petites():
    rng = Random(240017)
    signes = tuple(product((1, -1), (2, -2), (3, -3)))
    ternaires = Counter()
    for masque in range(256):
        clauses = [c for i, c in enumerate(signes) if masque & (1 << i)]
        nombre = oracle(clauses)
        attendu = "SAT" if nombre else "UNSAT"
        direct(clauses, attendu)
        public(clauses, attendu, exposant=0)
        ternaires[attendu] += 1

    aleatoires = Counter()
    for i in range(180):
        supports = cercle(rng.randrange(4, 10))
        clauses = []
        for _ in range(rng.randrange(3, 24)):
            clauses.append(tuple(v * rng.choice((-1, 1)) for v in rng.choice(supports)))
        if i % 5 == 0:
            clauses.extend(product(*[(v, -v) for v in rng.choice(supports)]))
        clauses = recabler(clauses, rng)
        attendu = "SAT" if oracle(clauses) else "UNSAT"
        direct(clauses, attendu)
        public(clauses, attendu, exposant=0)
        aleatoires[attendu] += 1
    return {"sous_ensembles": dict(ternaires), "aleatoires_graine_240017": dict(aleatoires)}


def campagne_cercles():
    positif = cercle(10)
    modeles = oracle(positif)
    assert modeles == 443
    direct(positif, "SAT")
    sortie = public(positif, "SAT")
    assert [b["statut"] for b in sortie["eliminations"]] == ["SAT"]
    assert not sortie["plan"]["dans_budget"]
    ancienne = public(positif, "INCONNU", quotas_seuls=True)
    avant = {cle: ancienne["plan"][cle] for cle in ("k", "limite_k", "taille")}
    avant["statut"] = ancienne["statut"]
    assert avant == {"statut": "INCONNU", "k": 10, "limite_k": 7, "taille": 129}
    assert all(sortie["plan"][k] == avant[k] for k in ("k", "limite_k", "taille"))
    essais = {}
    for n, attendu, nombre in ((9, "SAT", 3), (10, "UNSAT", 0)):
        clauses = exactement_une(n)
        assert oracle(clauses) == nombre
        bilan = direct(clauses, attendu)
        public(clauses, attendu, exposant=0)
        essais[n] = {"statut": attendu, "modeles": nombre, "elimination_directe": bilan}

    motif = [(a, -b, c) for a, b, c in cercle(10)]
    assert oracle(motif) == 277
    direct(motif, "SAT")
    public(motif, "SAT", exposant=0)
    grand = recabler([(a, -b, c) for a, b, c in cercle(80)], Random(240080))
    direct(grand, "SAT")
    grand_public = public(grand, "SAT")
    assert [b["statut"] for b in grand_public["eliminations"]] == ["SAT"]
    return {
        "positif_10": {"avant_integration_releve": avant, "apres": sortie["eliminations"],
                       "modeles": modeles},
        "exactement_une": essais,
        "motif_signe_10_modeles": 277,
        "motif_signe_80_recable": grand_public["eliminations"],
    }


def campagne_limites():
    # K6 privé d'une arête, puis K6 après l'ajout d'une seule clause.
    proche = [t for t in combinations(range(1, 7), 3) if not {1, 2}.issubset(t)]
    dense = proche + [(1, 2, 3)]
    direct(proche, "SAT")
    assert oracle(dense) > 0
    direct(dense, "HORS_CLASSE")
    constant = public(dense, "SAT", exposant=0)
    assert constant["eliminations"][0]["statut"] == "HORS_CLASSE"

    purs = [tuple(v if v <= 3 else -v for v in c) for c in dense]
    assert not any(satisfait(purs, dict.fromkeys(noms(purs), valeur)) for valeur in (False, True))
    pur = public(purs, "SAT", exposant=0)
    assert pur["eliminations"][0]["temoin_direct"] == "polarites"

    # Les dix rotations de la corde 1,4,7 sont les rejets prédits en exploration.
    rejets = {tuple(sorted((i + j) % 10 + 1 for j in (0, 3, 6))) for i in range(10)}
    supports = cercle(10)
    avec_corde = supports + [(1, 4, 7)]
    assert satisfait(avec_corde, dict.fromkeys(range(1, 11), True))
    limite = public(avec_corde, "SAT")
    assert limite["eliminations"][0]["statut"] == "HORS_CLASSE"

    opposees = avec_corde + [tuple(-v for v in c) for c in supports]
    alternance = {v: v % 2 == 1 for v in noms(opposees)}
    assert satisfait(opposees, alternance)
    assert not any(satisfait(opposees, dict.fromkeys(alternance, b)) for b in (False, True))
    direct(opposees, "HORS_CLASSE")
    indecise = public(opposees, "INCONNU")
    public(opposees, "SAT", exact=True)
    compte = oracle(opposees)

    seconde = [tuple((abs(v) + 100) * (1 if v > 0 else -1) for v in c)
               for c in exactement_une(11)]
    assert oracle(seconde) == 0
    mixte = public(opposees + seconde, "UNSAT", exposant=0)
    bilans_mixtes = [b["statut"] for b in mixte["eliminations"]]
    assert bilans_mixtes == ["HORS_CLASSE", "UNSAT"]
    assert "temoin_direct" not in mixte["eliminations"][0]

    for triplet in combinations(range(1, 11), 3):
        attendu = "HORS_CLASSE" if triplet in rejets else "SAT"
        direct(supports + [triplet], attendu)
    return {"K6": constant["eliminations"], "K6_signes_purs": pur["eliminations"],
            "composantes_mixtes": bilans_mixtes, "corde_1_4_7_positive": limite["eliminations"],
            "corde_1_4_7_signee": {"borne": indecise["statut"], "exact": "SAT", "modeles": compte,
                                   "eliminations": indecise["eliminations"]},
            "triplets_ajoutes": 120, "cordes_rejetees": sorted(rejets)}


if __name__ == "__main__":
    print(json.dumps({**campagne_petites(), **campagne_cercles(), **campagne_limites()},
                     indent=2, ensure_ascii=False))
