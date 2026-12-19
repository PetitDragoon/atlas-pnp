"""Comparer des décisions par feuille et vérifier chaque préfixe depuis le DIMACS."""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import product
import json
from math import comb
from pathlib import Path
import sys

from selection import budget, choisir, taux_certifie

ICI = Path(__file__).resolve().parent
PRECEDENT = ICI.parent / "CYC-0057"
sys.path.insert(0, str(PRECEDENT))
from oracle import Table, dimacs


def masque(indices):
    return sum(1 << i for i in indices)


def parite_table(colonnes, indices):
    impair = 0
    for i in indices:
        impair ^= colonnes[i]
    return impair


def controle_direct(n, clauses, lignes):
    """Repartir des littéraux, sur des tuples de booléens, sans tables ni oracle."""
    vrais = faux = 0
    for x in product((False, True), repeat=n):
        violees = [
            not any(x[abs(lit) - 1] == (lit > 0) for lit in clause)
            for clause in clauses
        ]
        if not any(violees):
            vrais += 1
        elif all(
            sum(v for i, v in enumerate(violees) if ligne & (1 << i)) % 2 == 0
            for ligne in lignes
        ):
            faux += 1
    return vrais, faux


def distance(m, initiales):
    return min(
        z.bit_count() for z in range(1, 1 << m)
        if all((z & h).bit_count() % 2 == 0 for h in initiales)
    )


def parcours(n, clauses, p, initiales, methode, taux):
    m = len(clauses)
    table = Table(n)
    colonnes = tuple(table.violation(c) for c in clauses)
    acceptes = table.univers
    lignes = list(initiales)
    for h in initiales:
        indices = tuple(i for i in range(m) if h & (1 << i))
        acceptes &= ~parite_table(colonnes, indices)
    c, faux_avant = controle_direct(n, clauses, lignes)
    assert acceptes.bit_count() == c + faux_avant
    avant = None
    journal = []
    for j in range(1, 3 * n + 1):
        ell = avant.bit_length() if avant is not None else None
        appels = 0

        def score(unites, ligne):
            nonlocal appels
            appels += 1
            cubes = acceptes & ~parite_table(colonnes, ligne)
            for i in unites:
                cubes &= ~colonnes[i]
            exact = cubes.bit_count()
            if ell is None:
                return exact
            residu = exact % (1 << ell)
            # Les systèmes auxiliaires contiennent tous le préfixe courant.
            assert exact <= avant and residu == exact
            return residu

        if methode == "selection":
            choix = choisir(m, p, score)
            h, u = masque(choix.ligne), choix.survivants
            couverture = choix.appels_couverture
            k = min(m, p)
            assert len(choix.indices) == len(set(choix.indices)) == k
            assert couverture == (0 if p >= m else m * k - k * (k - 1) // 2)
            # Un indice donne un unique score complet. Sinon les deux choix
            # du dernier bit ont un suffixe vide et donnent les scores complets.
            candidats = 1 if len(choix.indices) == 1 else 2
            auxiliaires_parite = choix.appels_coefficients - candidats
            assert appels == couverture + auxiliaires_parite + candidats
            assert h.bit_count() <= min(p, m)
        else:
            meilleur = None
            for candidat in range(1 << m):
                if candidat.bit_count() > p:
                    continue
                indices = tuple(i for i in range(m) if candidat & (1 << i))
                valeur = score((), indices)
                if meilleur is None or valeur < meilleur[1]:
                    meilleur = (candidat, valeur)
            h, u = meilleur
            couverture = auxiliaires_parite = 0
            candidats = appels
            assert candidats == sum(comb(m, i) for i in range(min(p, m) + 1))

        indices = tuple(i for i in range(m) if h & (1 << i))
        acceptes &= ~parite_table(colonnes, indices)
        lignes.append(h)
        vrais, faux = controle_direct(n, clauses, lignes)
        assert vrais == c and u == acceptes.bit_count() == c + faux
        assert faux * taux.denominator <= faux_avant * taux.numerator
        borne = budget(n, j, taux)
        assert faux <= borne
        motif = "U=0" if u == 0 else "U>B_j" if u > borne else None
        journal.append(dict(
            j=j, masque=h, U=u, B=borne, D_avant=faux_avant, D_apres=faux,
            couverture=couverture, coefficients_auxiliaires=auxiliaires_parite,
            scores_candidats=candidats, appels=appels, ell_residuelle=ell, arret=motif,
        ))
        if methode == "selection":
            journal[-1]["indices_selectionnes"] = choix.indices
        if motif:
            oui = u > 0
            assert oui == (c > 0)
            break
        faux_avant, avant = faux, u
    else:
        raise AssertionError("Aucun arrêt certifié sur 3n tours")
    return dict(
        taux=str(taux), compte_externe=c, decision="OUI" if oui else "NON",
        tours=len(journal), nombre_appels=sum(t["appels"] for t in journal),
        appels_exacts_initiaux=journal[0]["appels"],
        appels_residuels=sum(t["appels"] for t in journal[1:]),
        couverture=sum(t["couverture"] for t in journal),
        coefficients_auxiliaires=sum(t["coefficients_auxiliaires"] for t in journal),
        scores_candidats=sum(t["scores_candidats"] for t in journal),
        journal=journal,
    )


def experience():
    cas = []
    for chemin, attendu in (
        (ICI / "non.cnf", 0),
        (PRECEDENT / "unique.cnf", 1),
        (ICI / "multiple.cnf", None),
    ):
        n, clauses = dimacs(chemin)
        m = len(clauses)
        b = max(sum(any(abs(lit) == i for lit in c) for c in clauses)
                for i in range(1, n + 1))
        p_publie = 20000 * b**2 * m.bit_length()**2
        for branche, p, initiales in (
            ("dense", p_publie, ()),
            ("calibree", (m + 1) // 2, ((1 << m) - 1,)),
        ):
            d = distance(m, initiales)
            assert d * p >= m
            taux = taux_certifie(m, p)
            essais = {
                nom: parcours(n, clauses, p, initiales, nom, facteur)
                for nom, facteur in (
                    ("cyc57", Fraction(3, 4)), ("min_meme_taux", taux), ("selection", taux),
                )
            }
            ref = essais["min_meme_taux"]["journal"]
            ancien = essais["cyc57"]["journal"]
            local = essais["selection"]["journal"]
            assert all(a["masque"] == b["masque"] for a, b in zip(ref, ancien))
            divergence = next(
                (a["j"] for a, b in zip(ref, local) if a["masque"] != b["masque"]), None
            )
            c = essais["selection"]["compte_externe"]
            if attendu is None:
                assert c > 1
            else:
                assert c == attendu
            cas.append(dict(
                fichier=f"{chemin.parent.name}/{chemin.name}",
                sha256=sha256(chemin.read_bytes()).hexdigest(), n=n, m=m, B_occurrences=b,
                P_publie=p_publie, branche=branche, P=p, initiales=initiales,
                distance_noyau=d, masques_admissibles=sum(comb(m, i) for i in range(min(m, p) + 1)),
                listes_publiees_par_tour=f"{2*m}^{p}", premier_masque_divergent=divergence,
                methodes=essais,
            ))
    return cas


def verifier_indice_unique():
    for clauses, initiales, couverture in ((((1,),), (), 0), (((1,), (2,)), (3,), 2)):
        taux = taux_certifie(len(clauses), 1)
        essai = parcours(3, clauses, 1, initiales, "selection", taux)
        for tour in essai["journal"]:
            assert tour["couverture"] == couverture
            assert tour["coefficients_auxiliaires"] == 0
            assert tour["scores_candidats"] == 1


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archiver", action="store_true")
    args = p.parse_args()
    verifier_indice_unique()
    cas = experience()
    archive = ICI / "mesures.json"
    contenu = json.dumps(cas, indent=2, ensure_ascii=False) + "\n"
    if args.archiver:
        archive.write_text(contenu, encoding="utf-8")
    if contenu != archive.read_text(encoding="utf-8"):
        raise SystemExit("L'archive diffère du calcul.")
    for ligne in cas:
        details = ", ".join(
            f"{nom} {v['tours']} tours/{v['nombre_appels']} appels"
            for nom, v in ligne["methodes"].items()
        )
        print(f"{ligne['fichier']} ({ligne['branche']}) — {details}")
