"""Oracle par mots binaires, contrôle des certificats et mesures de CYC-0032."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from random import Random

from recouvrements import analyser


def mots_legaux(n):
    mots = []
    for bits in product("01", repeat=n):
        mot = "".join(bits)
        fermee = mot + mot[:2]
        if "000" not in fermee and "111" not in fermee:
            mots.append(mot)
    return mots


def faux(clause, mot):
    return all(mot[abs(lit)-1] == ("0" if lit > 0 else "1") for lit in clause)


def verifier(n, clauses):
    dossier = analyser(n, clauses)
    population = mots_legaux(n)
    ensembles = [{w for w in population if faux(c, w)} for c in clauses]
    t = len(ensembles)
    survivants = sorted(set(population).difference(*ensembles))
    histogramme = [0] * (t+1)
    for w in population:
        histogramme[sum(w in e for e in ensembles)] += 1
    b = list(map(len, ensembles))
    g = [[len(e & f) for f in ensembles] for e in ensembles]
    assert (len(population), b, g) == (dossier["population"], dossier["tailles"], dossier["gram"])
    assert dossier["couts_moments"]["appels"] == 1 + t + t*(t-1)//2

    a = list(map(Fraction, dossier["coefficients"]))
    for ligne, taille in zip(g, b):
        assert sum(x*y for x, y in zip(ligne, a)) == taille
    residu = sum((1-sum(x for x, e in zip(a, ensembles) if w in e))**2 for w in population)
    assert residu == Fraction(dossier["residu"]) and len(survivants) <= residu
    arbre = dossier["arbre"]
    assert len(arbre) == max(0, t-1)
    connexes = set() if t == 0 else {1}
    for i, j, poids in arbre:
        assert i in connexes and j not in connexes and g[i-1][j-1] == poids
        connexes.add(j)
    assert len(connexes) == t
    modele_arbre = dossier["modele_arbre"]
    assert dossier["score_arbre"] <= len(survivants)
    if dossier["score_arbre"] > 0:
        assert modele_arbre in survivants
    else:
        assert modele_arbre is None

    cliques = [tuple(i+1 for i in quatre) for quatre in combinations(range(t), 4)
               if all(ensembles[i] & ensembles[j] for i, j in combinations(quatre, 2))]
    if cliques:
        assert tuple(dossier["clique_quatre"]) in cliques
        assert dossier["statut_triples"] == "INCONNU" and dossier["survivants_triples"] is None
        assert dossier["couts_certificats"] == dossier["couts_moments"]
    else:
        assert dossier["clique_quatre"] is None and dossier["survivants_triples"] == len(survivants)
        triangles = [(i+1, j+1, k+1, len(ensembles[i] & ensembles[j] & ensembles[k]))
                     for i, j, k in combinations(range(t), 3)
                     if ensembles[i] & ensembles[j] and ensembles[i] & ensembles[k]
                     and ensembles[j] & ensembles[k]]
        assert triangles == dossier["triangles"]
        assert dossier["couts_certificats"]["appels"] == dossier["couts_moments"]["appels"] + len(triangles)
    vrai = "SAT" if survivants else "UNSAT"
    for cle in ("statut_paires", "statut_triples"):
        assert dossier[cle] in (vrai, "INCONNU")
    dossier["oracle"] = {"valuations_essayees": 2**n, "survivants": len(survivants),
                         "histogramme": histogramme, "premier_modele": next(iter(survivants), None)}
    return dossier


def orientations(variables):
    return [tuple(i*s for i, s in zip(variables, signes)) for signes in product((1, -1), repeat=3)]


def cas_controles():
    communes = [(1,-2,4), (-1,3,6), (-1,-3,5), (2,-3,-5), (1,-2,-5), (1,-4,5), (2,-4,5)]
    formules = {
        "deux_evenements": (10, [(1,4,7), (2,5,8)]),
        "arbre_quatre": (6, [(1,-2,4), (1,-2,-5), (1,-3,4), (1,-3,-6)]),
        "jumeau_unsat": (6, communes + [(1,2,5)]),
        "jumeau_sat": (6, communes + [(3,-4,-6)]),
        "partition": (6, orientations((1,3,5))),
        "residu_strictement_fractionnaire": (5, [(-3,4,-5), (1,-2,-5), (1,-2,-4), (-1,-3,-4),
                                                 (1,2,-3), (-2,3,-4), (-1,2,5), (3,-4,5)]),
        "seuil_un": (6, [c for c in orientations((1,2,4)) if c != (1,2,-4)]),
        "k4_intersection_vide": (6, [(1,-2,3), (1,-2,4), (-2,5,-6), (1,-2,-6)]),
        "k4_intersection_non_vide": (5, [(1,2,-3), (1,-3,4), (1,4,-5), (2,-3,4)]),
        "singuliere_et_vide": (6, [(1,3,5), (1,3,5), (1,2,3)]),
        "aucune_clause": (5, []),
    }
    cas = {nom: verifier(n, clauses) for nom, (n, clauses) in formules.items()}
    temoin = cas["deux_evenements"]
    assert (temoin["population"], temoin["gram"], temoin["score_arbre"]) == (122, [[21,1],[1,21]], 81)
    assert cas["arbre_quatre"]["score_arbre"] == cas["arbre_quatre"]["oracle"]["survivants"] == 11
    assert sum(cas["arbre_quatre"]["tailles"]) == cas["arbre_quatre"]["population"]
    u, s = cas["jumeau_unsat"], cas["jumeau_sat"]
    assert (u["gram"], u["residu"], u["score_arbre"]) == (s["gram"], s["residu"], s["score_arbre"])
    assert u["triangles"] == [(6,7,8,1)] and s["triangles"] == [(6,7,8,0)]
    assert u["statut_paires"] == s["statut_paires"] == "INCONNU"
    assert u["oracle"]["histogramme"][:4] == [0,12,7,1] and s["oracle"]["histogramme"][:4] == [1,9,10,0]
    assert s["oracle"]["premier_modele"] == "001001"
    seuls_triples = [w for w in mots_legaux(6) if all(faux(u["clauses"][i], w) for i in (5,6,7))]
    assert seuls_triples == ["001101"]
    u["temoin_triangle"] = seuls_triples[0]
    fenetres = {frozenset(1+(i+j)%6 for j in range(3)) for i in range(6)}
    assert all(frozenset(map(abs, c)) not in fenetres for cas_jumeau in (s,u) for c in cas_jumeau["clauses"])
    for original in (u, s):
        # Rotation d'une position et renversement de l'ordre des événements et des littéraux.
        images = [tuple((1 + abs(v) % 6) * (1 if v > 0 else -1) for v in reversed(c))
                  for c in reversed(original["clauses"])]
        image = verifier(6, images)
        assert image["gram"] == [list(reversed(r)) for r in reversed(original["gram"])]
        assert (image["residu"], image["score_arbre"], image["survivants_triples"]) == (
            original["residu"], original["score_arbre"], original["survivants_triples"])
        original["permutation_verifiee"] = True
    assert cas["partition"]["residu"] == "0" and cas["partition"]["statut_paires"] == "UNSAT"
    assert cas["residu_strictement_fractionnaire"]["residu"] == "3/7"
    assert cas["seuil_un"]["residu"] == "1" and cas["seuil_un"]["oracle"]["survivants"] == 1
    assert cas["k4_intersection_vide"]["oracle"]["histogramme"][4] == 0
    assert cas["k4_intersection_non_vide"]["oracle"]["histogramme"][4] > 0
    assert cas["singuliere_et_vide"]["rang_gram"] == 1
    return cas


def echantillon():
    rng = Random(320629)
    statuts_paires = Counter()
    statuts_triples = Counter()
    mesures = Counter()
    for n in range(5, 11):
        for taille in range(11):
            clauses = [tuple(v * rng.choice((1,-1)) for v in rng.sample(range(1,n+1), 3))
                       for _ in range(taille)]
            cas = verifier(n, clauses)
            statuts_paires[cas["statut_paires"]] += 1
            statuts_triples[cas["statut_triples"]] += 1
            mesures["valuations_essayees"] += cas["oracle"]["valuations_essayees"]
            mesures["appels_certificats"] += cas["couts_certificats"]["appels"]
            mesures["additions_dp_certificats"] += cas["couts_certificats"]["additions_dp"]
    return {"graine": 320629, "n_de_5_a_10": True, "t_de_0_a_10": True, "cas": 66,
            "statuts_paires": statuts_paires, "statuts_triples": statuts_triples, "mesures": mesures}


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("L’oracle exige les assertions actives.")
    print(json.dumps({"cas": cas_controles(), "controles_independants": echantillon()},
                     ensure_ascii=False, indent=2, sort_keys=True))
