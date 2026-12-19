"""Vérifier les témoins par tables de vérité compactées, sur toutes les affectations."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

from temoins import formule, stricte


ICI = Path(__file__).resolve().parent


def dimacs(chemin):
    n = m = None
    clauses = []
    courante = []
    for ligne in chemin.read_text().splitlines():
        mots = ligne.split()
        if not mots or mots[0] == "c":
            continue
        if mots[0] == "p":
            assert n is None and mots[:2] == ["p", "cnf"] and len(mots) == 4
            n, m = map(int, mots[2:])
            continue
        for mot in mots:
            valeur = int(mot)
            assert n is not None and abs(valeur) <= n
            if valeur:
                courante.append(valeur)
            else:
                clauses.append(tuple(courante))
                courante = []
    assert not courante and len(clauses) == m
    return n, clauses


def normaliser(clauses):
    candidates = {frozenset(c) for c in clauses}
    candidates = {c for c in candidates if all(-v not in c for v in c)}
    return frozenset(c for c in candidates if not any(d < c for d in candidates))


class Table:
    """Le bit d'indice a contient la valeur du prédicat pour l'affectation a."""

    def __init__(self, n):
        assert n >= 3
        nb_octets = (1 << n) // 8
        self.univers = (1 << (1 << n)) - 1
        self.colonnes = {}
        for bit in range(n):
            if bit < 3:
                motif = bytes([(0xAA, 0xCC, 0xF0)[bit]])
            else:
                longueur = 1 << (bit - 3)
                motif = bytes(longueur) + b"\xff" * longueur
            positive = int.from_bytes(motif * (nb_octets // len(motif)), "little")
            self.colonnes[bit + 1] = positive
            self.colonnes[-(bit + 1)] = self.univers ^ positive

    def violation(self, clause):
        faux = self.univers
        for v in clause:
            faux &= self.colonnes[-v]
        return faux

    def solutions(self, clauses):
        echec = 0
        for clause in clauses:
            echec |= self.violation(clause)
        return self.univers ^ echec

    def cartes_variables(self, colonnes_violations, selecteur, variable, sens):
        """Compter les arêtes où le vecteur change, avec le sélecteur fixé."""
        depart = self.colonnes[sens * selecteur] & self.colonnes[-variable]
        changement = 0
        deplacement = 1 << (variable - 1)
        for colonne in colonnes_violations:
            changement |= colonne ^ (colonne >> deplacement)
        return (changement & depart).bit_count()


def verifier(n, clauses, t, satisfiable, strict):
    assert {abs(v) for c in clauses for v in c} == set(range(1, n + 1))
    assert all(len(set(map(abs, c))) == len(c) for c in clauses)
    assert all(1 <= len(c) <= 3 for c in clauses)
    assert not strict or all(len(c) == 3 for c in clauses)
    propres = normaliser(clauses)
    assert len(propres) == len(clauses)

    table = Table(n)
    solutions = table.solutions(clauses)
    assert solutions == table.solutions(propres)
    # Injecter les quatre formes de redondance autorisées par la normalisation.
    # Dans les fichiers ternaires on teste la subsomption sur une clause courte
    # auxiliaire, pour que l'entrée perturbée reste de largeur au plus trois.
    u = tuple(clauses[0][:1])
    v = next(i for i in range(1, n + 1) if i != abs(u[0]))
    variantes = [*clauses, u, (u[0], u[0]), (v, -v), u, (*u, v)]
    assert solutions == table.solutions(variantes) == table.solutions(normaliser(variantes))
    colonnes = [table.violation(c) for c in clauses]
    for i in range(t):
        selecteur = 4 + 3 * i
        x, y = selecteur + 1, selecteur + 2
        assert table.cartes_variables(colonnes, selecteur, x, 1) == 0
        assert table.cartes_variables(colonnes, selecteur, y, -1) == 0
        # Contrôle de sensibilité avec le choix opposé.
        assert table.cartes_variables(colonnes, selecteur, y, 1) > 0
        assert table.cartes_variables(colonnes, selecteur, x, -1) > 0
    auxiliaires = n - (3 + 3 * t)
    attendu = (1 << (t + auxiliaires)) if satisfiable else 0
    assert solutions.bit_count() == attendu
    return {
        "t": t,
        "strict": strict,
        "satisfiable": satisfiable,
        "n": n,
        "m": len(clauses),
        "affectations": 1 << n,
        "solutions_apres_normalisation": solutions.bit_count(),
        "auxiliaires_prives": auxiliaires,
        "residu_modulo_2": attendu % 2,
        "residu_modulo_2_puissance_t": attendu % (1 << t),
        "bascules_conditionnelles_aretes_verifiees": t * (1 << (n - 1)),
        "aretes_modifiant_le_vecteur": 0,
    }


def oracle():
    fichiers = {}
    for nom, t, oui, strict in (
        ("unique.cnf", 0, True, False),
        ("triplets-zero.cnf", 1, False, True),
        ("triplets-multiple.cnf", 1, True, True),
    ):
        chemin = ICI / nom
        n, clauses = dimacs(chemin)
        genere = formule(t, oui)
        if strict:
            genere = stricte(*genere)
        assert (n, tuple(clauses)) == genere
        fichiers[nom] = {
            "sha256": sha256(chemin.read_bytes()).hexdigest(),
            **verifier(n, clauses, t, oui, strict),
        }
    familles = []
    for strict, maximum in ((False, 5), (True, 2)):
        for t in range(maximum + 1):
            for oui in (False, True):
                exemple = formule(t, oui)
                if strict:
                    exemple = stricte(*exemple)
                familles.append(verifier(*exemple, t, oui, strict))
    # Exclure sept des huit mots par sept clauses ternaires strictes.
    unique_strict = [
        tuple((-i if bit else i) for i, bit in enumerate(mot, 1))
        for mot in product((0, 1), repeat=3)
        if mot != (1, 1, 1)
    ]
    return {
        "methode": "Tables de vérité par colonnes. Comparaison de chaque vecteur avec celui du voisin par décalage de bits.",
        "fichiers_dimacs": fichiers,
        "familles_generees": familles,
        "temoin_de_controle_unique_strict": verifier(3, unique_strict, 0, True, True),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archiver", action="store_true")
    args = parser.parse_args()
    contenu = json.dumps(oracle(), indent=2, ensure_ascii=False) + "\n"
    archive = ICI / "oracle.json"
    if args.archiver:
        archive.write_text(contenu)
    assert archive.read_text() == contenu
    print("Oracle concordant sur trois fichiers DIMACS, dix-huit instances générées et un témoin unique strict.")
