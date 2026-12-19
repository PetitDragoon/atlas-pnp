"""Banc reproductible de CYC-0037. Exécuter avec python3 -B essai.py."""

import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
import json
from pathlib import Path
from random import Random
import sys
from time import perf_counter

from cercle import compte_bandes, compte_blocs, modele_disjoint, normaliser, resoudre
from emboites import compte_emboites

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "CYC-0035"))
from groupes import compter as reference35


def famille(nom, t):
    def p(j):
        return 2*j + 1

    if nom == "local":
        return [(p(3*i), p(3*i+1), p(3*i+2)) for i in range(t)]
    if nom == "emboite":
        return [(p(i), p(3*t-2*i-2), p(3*t-2*i-1)) for i in range(t)]
    if nom == "bandes":
        return [(p(i), p(t+i), p(2*t+i)) for i in range(t)]
    if nom == "grille":
        q = 4
        assert t == q*q
        return [(p(i), p(t+(i%q)*q+i//q), p(2*t+i)) for i in range(t)]
    raise ValueError(nom)


def satisfait(n, clauses, mot):
    return (len(mot) == n and all(b in (0, 1) for b in mot)
            and all(not mot[i] == mot[(i+1) % n] == mot[(i+2) % n] for i in range(n))
            and all(any(mot[abs(v)-1] == (v > 0) for v in c) for c in clauses))


@lru_cache(maxsize=None)
def mots_circulaires(n):
    return [u for u in product((0, 1), repeat=n) if satisfait(n, (), u)]


def oracle(n, clauses):
    return sum(all(any(u[abs(v)-1] == (v > 0) for v in c) for c in clauses)
               for u in mots_circulaires(n))


def profils(clauses, ports_lus):
    """Énumération des satisfactions partielles projetées au point de coupe.

    Un port de chacune de ces clauses positives et disjointes peut prendre
    librement l'une ou l'autre valeur. Les paires opposées réalisent tout préfixe.
    """
    assert all(v > 0 and v % 2 == 1 for c in clauses for v in c)
    actifs = [set(c) & ports_lus for c in clauses if 0 < len(set(c) & ports_lus) < 3]
    etats = {0}
    for i, presents in enumerate(actifs):
        for _ in presents:
            etats |= {mot | (1 << i) for mot in etats}
    return {"clauses_actives": len(actifs), "profils_distincts_construits": len(etats)}


def controle(n, clauses):
    sorti = resoudre(n, clauses)
    assert sorti["decision"] == "SAT" and satisfait(n, clauses, sorti["modele"])
    return sorti


def cas_reference():
    cas = {}
    t = 8
    attendu = {"local": 5123696419, "emboite": 4224873501, "bandes": 3438121159,
               "bandes_signees": 3714407768}
    for nom, cible in attendu.items():
        clauses = famille(nom if nom != "bandes_signees" else "bandes", t)
        if nom == "bandes_signees":
            clauses = [tuple((-v if (i+j) % 2 else v) for j, v in enumerate(c))
                       for i, c in enumerate(clauses)]
        # Saisie volontairement inversée dans les deux dimensions.
        clauses = [c[::-1] for c in reversed(clauses)]
        s = controle(48, clauses)
        ref = reference35(48, clauses, strategie="fusion")
        assert s["compte"] == cible == ref["modeles"]
        assert ref["developpement"]["cles_finales"] == 256
        cas[nom] = {"n": 48, "t": t, "compte": s["compte"], "methode": s["methode"],
                    "mesures": s["mesures_compte"], "decision": s["mesures_decision"],
                    "modele": "".join(map(str, s["modele"])),
                    "reference35_modeles": ref["modeles"],
                    "reference35_cles_reelles": ref["developpement"]["cles_finales"],
                    "reference35_transitions": ref["transitions_symboliques"],
                    "reference35_appels": ref["appels_fixations"]}
    return cas


def petits_controles():
    rng = Random(370829)
    n_cases = [0, 0, 0]
    for nom, compter in (("local", compte_blocs), ("bandes", compte_bandes),
                          ("emboite", compte_emboites)):
        for t in (1, 2, 3):
            n = 6*t
            # Variantes de signe, de phase, d'ordre de saisie.
            for essai in range(8):
                c_base = famille(nom, t)
                if essai % 2 and nom == "local":
                    c_base = [tuple(6*i+k for k in rng.sample(range(1, 7), 3))
                              for i in range(t)]
                if essai % 2 and nom == "bandes":
                    c_base = [tuple(v+rng.randrange(2) for v in c) for c in c_base]
                decalage = rng.randrange(n)
                clauses = []
                for c in c_base:
                    lits = [((v-1+decalage) % n+1) * rng.choice((-1, 1)) for v in c]
                    rng.shuffle(lits)
                    clauses.append(tuple(lits))
                rng.shuffle(clauses)
                s = controle(n, clauses)
                exact = oracle(n, clauses)
                direct, _ = compter(n, clauses)
                assert exact == s["compte"] == direct
                n_cases[("local", "bandes", "emboite").index(nom)] += 1
    multiplicites = {}
    for ports in product((0, 1), repeat=3):
        multiplicites["".join(map(str, ports))] = sum(m[::2] == ports for m in mots_circulaires(6))
    assert sum(multiplicites.values()) == 20
    cinq = []
    for clauses, chiffre in (([], 10), ([(1, -2, 3)], 7), ([(-1, 3, -5)], 10)):
        s = controle(5, clauses)
        assert oracle(5, clauses) == chiffre
        assert s["compte"] == chiffre
        cinq.append({"clauses": clauses, "oracle": chiffre, "compte_rapide": s["compte"],
                     "modele": s["modele"]})
    # Une enveloppe incluse peut néanmoins traverser le deuxième littéral.
    entrecroise = [(1, 3, 6), (2, 4, 5)]
    refus, mesures = compte_emboites(6, entrecroise)
    assert refus is None and mesures["motif"] == "clauses entrecroisées"
    # Les trois positions d'une clause franchissent ici la coupure physique.
    tourne = [(11, 1, 3), (5, 7, 9)]
    compte_tourne, _ = compte_emboites(12, tourne)
    assert compte_tourne == oracle(12, tourne)
    bandes_couture = [(-1, -5, 9), (-3, 7, -11)]
    compte_couture, _ = compte_bandes(12, bandes_couture)
    assert compte_couture == oracle(12, bandes_couture) == 238
    return {"cas_signes_dephases_par_methode": n_cases, "multiplicites_ports_n6": multiplicites,
            "impairs_n5": cinq, "mediane_traversee": mesures,
            "emboitement_avec_clause_a_la_couture": compte_tourne,
            "sens_de_la_couture_trois_bandes": compte_couture}


def controles_decision():
    par_n = {}
    for n in range(5, 9):
        supports = list(combinations(range(1, n+1), 3))
        tests = [()] + [(c,) for c in supports]
        tests.extend((a, b) for a, b in combinations(supports, 2) if set(a).isdisjoint(b))
        nb = 0
        for choix in tests:
            for signes in product((-1, 1), repeat=3*len(choix)):
                cs = [tuple(signes[3*i+j]*u for j, u in enumerate(c)) for i, c in enumerate(choix)]
                modele, _ = modele_disjoint(n, cs)
                assert satisfait(n, cs, modele)
                nb += 1
        par_n[n] = nb
    rng = Random(3702)
    inversions_supplementaires = 0
    for _ in range(2000):
        n = rng.randrange(5, 151)
        ids = list(range(1, n+1))
        rng.shuffle(ids)
        t = rng.randint(0, n//3)
        cs = [tuple(v*rng.choice((-1, 1)) for v in ids[3*i:3*i+3]) for i in range(t)]
        modele, mesures = modele_disjoint(n, cs)
        assert satisfait(n, cs, modele)
        inversions_supplementaires += mesures["affectations_de_bloc"] - t
    assert inversions_supplementaires > 0
    assert resoudre(8, [(1, 2, 3), (-1, -4, 6)])["decision"] == "INCONNU"
    for n, cs in ((4, []), (8, [(0, 2, 3)]), (8, [(1, -1, 3)]), (8, [(1, 2, 9)])):
        try:
            normaliser(n, cs)
        except ValueError:
            continue
        raise AssertionError("Entrée mal formée acceptée.")
    return {"exhaustifs_par_n": par_n, "aleatoires": 2000, "graine": 3702,
            "reaffectations_au_dela_du_premier_choix": inversions_supplementaires}


def grands_cas():
    t = 4096
    grand = controle(6*t, famille("local", t))
    valeur = grand["compte"]
    # Traces des puissances : récurrence de Cayley-Hamilton de la matrice
    # positive et quatre premières valeurs. Contrôle par boucle scalaire.
    a, b, c, d = 4, 19, 271, 4381
    for _ in range(4, t+1):
        a, b, c, d = b, c, d, 19*d - 45*c + 29*b - 2*a
    assert valeur == d
    octets = valeur.to_bytes((valeur.bit_length()+7)//8, "big")
    grand_local = {"n": 6*t, "t": t, "bits": valeur.bit_length(), "sha256_entier_big_endian": sha256(octets).hexdigest(),
                   "modulo_1000000007": valeur % 1000000007,
                   "recurrence_scalaire_concordante": True,
                   "methode": grand["methode"], "mesures": grand["mesures_compte"],
                   "decision": grand["mesures_decision"]}
    t = 64
    grand = controle(6*t, famille("bandes", t))
    grand_bandes = {"n": 6*t, "t": t, "compte": grand["compte"], "mesures": grand["mesures_compte"]}
    t = 16
    grille = famille("grille", t)
    s = controle(6*t, grille)
    assert s["statut_compte"] == "INCONNU" and s["compte"] is None
    assert all(f(6*t, grille)[0] is None for f in (compte_blocs, compte_bandes, compte_emboites))
    lecture_physique = set(range(1, 2*t, 2))
    lecture_bandes = {2*(j*t+i)+1 for j in range(3) for i in range(t//2)}
    naturel = profils(grille, lecture_physique)
    parallele = profils(grille, lecture_bandes)
    assert naturel["profils_distincts_construits"] == 65536
    assert parallele["profils_distincts_construits"] == 256
    trois = famille("bandes", 8)
    profil_8 = profils(trois, set(range(1, 16, 2)))
    assert profil_8["profils_distincts_construits"] == 256
    return {"local": grand_local, "bandes": grand_bandes, "profils_naturels_bandes_t8": profil_8,
            "grille_q4": {"n": 96, "t": t, "decision": s["decision"], "statut_compte": s["statut_compte"],
                          "compte": s["compte"], "modele": "".join(map(str, s["modele"])),
                          "mesures_decision": s["mesures_decision"],
                          "coupe_physique": naturel, "coupe_trois_bandes": parallele}}


def main():
    if not __debug__:
        raise RuntimeError("Exécuter avec les assertions actives.")
    options = argparse.ArgumentParser(description=__doc__)
    options.add_argument("--temps", action="store_true", help="afficher les durées par lot sur stderr")
    args = options.parse_args()
    mesures = {}
    for nom, fonction in (("temoins_n48", cas_reference), ("petits", petits_controles),
                          ("decision", controles_decision), ("grands", grands_cas)):
        debut = perf_counter()
        mesures[nom] = fonction()
        if args.temps:
            print(f"{nom} {perf_counter()-debut:.6f} s", file=sys.stderr)
    print(json.dumps(mesures, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
