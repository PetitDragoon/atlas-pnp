"""Rejouer deux arrêts anticipés pendant le balayage numérique des masques."""

from fractions import Fraction
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0057"))
from oracle import dimacs


def violations(clauses, affectation):
    def violee(clause):
        return all(bool(affectation & (1 << (abs(lit) - 1))) != (lit > 0)
                   for lit in clause)

    return sum(1 << i for i, clause in enumerate(clauses) if violee(clause))


def accepte(vecteur, masque):
    return (vecteur & masque).bit_count() % 2 == 0


def parcours(n, clauses, p, initiales, taux, arret_contraction):
    vecteurs = [violations(clauses, x) for x in range(1 << n)]
    survivants = [v for v in vecteurs if all(accepte(v, h) for h in initiales)]
    catalogue = [h for h in range(1 << len(clauses)) if h.bit_count() <= p]
    compte_precedent = None
    appels = 0
    for tour in range(1, 3 * n + 1):
        minimum = None
        borne = int((1 << n) * taux ** (tour - 1))
        for masque in catalogue:
            score = sum(accepte(v, masque) for v in survivants)
            appels += 1
            if minimum is None or score < minimum[0]:
                minimum = (score, masque)
            # Le masque zéro est le premier de l'ordre numérique. Il fournit U
            # au premier tour, sans appel supplémentaire pour le préfixe.
            if compte_precedent is None:
                assert masque == 0
                compte_precedent = score
            minorant = max(0, compte_precedent - borne)
            if score == 0 or (arret_contraction and
                              score <= taux * compte_precedent + (1 - taux) * minorant):
                break
        compte, choisi = minimum
        faux_avant = sum(v != 0 for v in survivants)
        survivants = [v for v in survivants if accepte(v, choisi)]
        assert compte == len(survivants)
        assert sum(v != 0 for v in survivants) <= taux * faux_avant
        if compte == 0 or compte > int((1 << n) * taux ** tour):
            assert (compte > 0) == (0 in vecteurs)
            return appels, tour
        compte_precedent = compte
    raise AssertionError("Aucune décision après 3n tours")


def main():
    cas = json.loads((ICI / "mesures.json").read_text(encoding="utf-8"))
    for politique, seuil in (("score nul", False), ("contraction certifiée", True)):
        for regime in ("historique", "commun"):
            total_appels = total_tours = 0
            for ligne in cas:
                fichier = ICI.parent / ligne["fichier"]
                n, clauses = dimacs(fichier)
                m, p = len(clauses), ligne["P"]
                assert (n, m) == (ligne["n"], ligne["m"])
                taux = Fraction(3, 4) if regime == "historique" else (
                    Fraction(1, 2) if p >= m else Fraction(11, 16)
                )
                appels, tours = parcours(n, clauses, p, ligne["initiales"], taux, seuil)
                total_appels += appels
                total_tours += tours
                print(f"{politique}, taux {regime}, {fichier.name} {ligne['branche']} "
                      f"— {appels} appels, {tours} tours")
            print(f"Total {politique}, taux {regime} — {total_appels} appels, {total_tours} tours")


if __name__ == "__main__":
    main()
