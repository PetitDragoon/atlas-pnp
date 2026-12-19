"""Confronter les trois méthodes à des oracles sur les mots ou sur les blocs."""

import argparse
from itertools import combinations, product
import json
from random import Random
import sys
from time import perf_counter

from groupes import compter, compter_quota


def oracle(n, clauses, quartets=False):
    modeles = population = 0
    familles = list(combinations(range(len(clauses)), 4)) if quartets else []
    triples = list(combinations(range(len(clauses)), 3)) if quartets else []
    quatre = [0] * len(familles)
    trois = [0] * len(triples)
    tous_doubles = set()
    for bits in product("01", repeat=n):
        mot = "".join(bits)
        cycle = mot + mot[:2]
        if "000" in cycle or "111" in cycle:
            continue
        population += 1
        actifs = {i for i, c in enumerate(clauses)
                  if all(mot[abs(v)-1] == ("0" if v > 0 else "1") for v in c)}
        modeles += not actifs
        if quartets:
            tous_doubles.update(combinations(sorted(actifs), 2))
            for i, g in enumerate(familles):
                quatre[i] += actifs.issuperset(g)
            for i, g in enumerate(triples):
                trois[i] += actifs.issuperset(g)
    resultat = {"valuations_essayees": 1 << n, "population": population, "modeles": modeles}
    if quartets:
        resultat["triples_lex"] = trois
        resultat["quartets_lex"] = quatre
        resultat["cliques_quatre"] = [list(i+1 for i in g) for g in familles
                                      if set(combinations(g, 2)) <= tous_doubles]
    return resultat


def trace_par_blocs(blocs):
    """Trace du produit de transitions, indépendamment de la DP à deux bits initiaux."""
    precedente = {(i, i): 1 for i in range(4)}
    for mots in blocs:
        matrice = {}
        for etat in range(4):
            paire = format(etat, "02b")
            for mot in mots:
                chaine = paire + mot
                if "000" in chaine or "111" in chaine:
                    continue
                cle = (etat, int(chaine[-2:], 2))
                matrice[cle] = matrice.get(cle, 0) + 1
        precedente = {(i, k): sum(precedente.get((i, j), 0) * matrice.get((j, k), 0)
                                  for j in range(4)) for i in range(4) for k in range(4)}
    return sum(precedente[i, i] for i in range(4))


def trace_fixations(n, condition):
    return trace_par_blocs([[condition[i]] if i in condition else ["0", "1"] for i in range(1, n+1)])


def tirer_bilan(n, clauses, budget=2, *, quartets=False, exhaustif=True, fusion=True):
    resultat = compter(n, clauses, budget)
    bilan = {"procedure": resultat}
    if exhaustif:
        temoin = oracle(n, clauses, quartets)
        assert temoin["modeles"] == resultat["modeles"]
        bilan["oracle"] = temoin
    if fusion:
        reference = compter(n, clauses, strategie="fusion")
        assert resultat["modeles"] == reference["modeles"]
        bilan["reference_fusion"] = reference
    return bilan


def familles():
    k6 = [(1,-2,3), (1,-2,4), (-2,5,-6), (1,-2,-6)]
    k5 = [(1,2,-3), (1,-3,4), (1,4,-5), (2,-3,4)]
    piege = [(1,8,-10), (2,8,-10), (-4,8,-10), (-5,8,-10)]
    cas = {}
    for nom, n, cs in (("reference_6",6,k6), ("reference_5",5,k5),
                        ("deux_cliques",6,k6+[(-2,-3,4)]),
                        ("quatre_triples",10,piege),
                        ("quatre_triples_signe_inverse",10,piege[:-1]+[(5,8,-10)])):
        cas[nom] = tirer_bilan(n, cs, quartets=True)
    assert cas["reference_6"]["oracle"]["quartets_lex"] == [0]
    assert cas["reference_5"]["oracle"]["quartets_lex"] == [1]
    assert len(cas["deux_cliques"]["oracle"]["cliques_quatre"]) == 2
    for nom, q in (("quatre_triples", 0), ("quatre_triples_signe_inverse", 5)):
        assert min(cas[nom]["oracle"]["triples_lex"]) > 0
        assert cas[nom]["oracle"]["quartets_lex"] == [q]
        assert cas[nom]["procedure"]["modeles"] == 88

    for m in (4, 20):
        n = 2 * (m+2)
        cs = [(1,3,i) for i in range(5,n,2)]
        b = tirer_bilan(n, cs, budget=1, exhaustif=m == 4, fusion=m == 4)
        assert b["procedure"]["appels_fixations"] == 3
        comptes = [trace_fixations(n, fixe) for fixe in ({}, {1:"0",3:"0"},
                   {**{1:"0",3:"0"}, **{i:"1" for i in range(5,n,2)}})]
        assert [x["compte"] for x in b["procedure"]["petite_trace"]] == comptes
        assert comptes[0]-comptes[1]+comptes[2] == b["procedure"]["modeles"]
        b["oracle_transferts"] = comptes
        b["quartets_tous_realises_par"] = "01"*(n//2)
        cas["faisceau_"+str(m)] = b

    complet = list(combinations(range(1,16,2),3))
    cs_polarites = [(-a,b,c) for a,b,c in complet[:1]] + complet[1:]
    coherent = [tuple(-v if v in {3,9} else v for v in c) for c in complet]
    for nom, cs, valide in (("complet",complet,True), ("coherent_signe",coherent,True),
                            ("manquante",complet[1:],False),
                            ("manquante_avec_doublon",complet[1:]+[complet[1]],False),
                            ("complete_avec_doublon",complet+[complet[0]],True),
                            ("polarites_incoherentes",cs_polarites,False),
                            ("meme_support_deux_signatures",complet+[(-1,3,5)],False)):
        b = tirer_bilan(16, cs, budget=1, fusion=nom=="complet")
        assert b["procedure"]["reconnaissance_quota"]["reconnu"] == valide
        cas[nom] = b
    assert cas["complet"]["procedure"]["modeles"] == 205
    assert cas["manquante_avec_doublon"]["procedure"]["modeles"] == 209
    assert cas["manquante"]["procedure"]["modeles"] == 209
    assert cas["complet"]["reference_fusion"]["transitions_symboliques"] == 7801
    assert cas["complet"]["reference_fusion"]["appels_fixations"] == 220
    assert cas["complete_avec_doublon"]["procedure"]["lecture"]["doublons"] == 1
    # Une inversion globale de la cible est invisible sur le compte sans
    # condition. La référence par mots tranche sous chacune des valeurs de x1.
    signature = {1: 1, 3: -3, 5: -5, 7: 7}
    clauses_signees = list(combinations(signature.values(), 3))
    conditionnels = []
    for bit in (0, 1):
        vrais = 0
        for reste in product("01", repeat=7):
            mot = str(bit) + "".join(reste)
            anneau = mot + mot[:2]
            if "000" in anneau or "111" in anneau:
                continue
            vrais += all(any(mot[abs(v)-1] == ("1" if v > 0 else "0") for v in c)
                         for c in clauses_signees)
        compte, _ = compter_quota(8, signature, {1: bit})
        assert vrais == compte
        conditionnels.append(compte)
    assert conditionnels == [10, 20]
    cas["quota_sous_fixation"] = {"n": 8, "clauses": clauses_signees,
                                  "modeles_sous_x1_0_et_1": conditionnels}

    # Chacun des quatre centres sur les deux premières variables a deux
    # orientations opposées du pétale 5. Aucun W ne peut se réaliser.
    signes = [(a,b,z) for a in (1,-1) for b in (3,-3) for z in (5,7,9,11,-5)]
    cas["petales_opposes_unsat"] = tirer_bilan(12, signes, budget=4)
    assert cas["petales_opposes_unsat"]["procedure"]["modeles"] == 0
    for t in (4, 8):
        n = 6*t
        cs = [(i,i+2,i+4) for i in range(1,n,6)]
        b = tirer_bilan(n, cs, budget=1, exhaustif=False, fusion=False)
        blocs = ["".join(w) for w in product("01",repeat=6) if "".join(w)[::2] != "000"]
        b["oracle_transferts"] = trace_par_blocs([blocs] * t)
        assert b["procedure"]["modeles"] == b["oracle_transferts"]
        assert b["procedure"]["appels_fixations"] == 2**t
        assert b["procedure"]["transitions_symboliques"] == 2**t-1
        cas["adverse_"+str(t)] = b
    return cas


def exemples_aleatoires():
    rng = Random(350629)
    total = appels = mots = 0
    for n in range(5, 10):
        for t in range(9):
            cs = [tuple(i*rng.choice((-1,1)) for i in rng.sample(range(1,n+1),3)) for _ in range(t)]
            c = tirer_bilan(n, cs, budget=2)
            total += 1
            mots += c["oracle"]["valuations_essayees"]
            appels += c["procedure"].get("appels_fixations", 0)
    return {"graine": 350629, "formules": total, "valuations_essayees": mots, "appels_fixations": appels}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les contrôles exigent les assertions actives.")
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--temps", action="store_true", help="afficher aussi la durée totale sur stderr")
    debut = perf_counter()
    args = options.parse_args()
    print(json.dumps({"cas": familles(), "controles": exemples_aleatoires()}, indent=2,
                     sort_keys=True, ensure_ascii=False))
    if args.temps:
        print(f"Calcul et génération JSON : {perf_counter()-debut:.6f} s.", file=sys.stderr)
