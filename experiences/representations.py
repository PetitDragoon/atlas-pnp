"""Deux contrôles exacts sur des représentations de formules booléennes."""

import json
from itertools import product
from pathlib import Path


def rang_binaire(lignes: list[int]) -> int:
    """Élimination de Gauss sur F₂, une ligne par entier."""
    pivots = {}
    for ligne in lignes:
        while ligne:
            colonne = ligne.bit_length() - 1
            if colonne not in pivots:
                pivots[colonne] = ligne
                break
            ligne ^= pivots[colonne]
    return len(pivots)


def profil_egalites(paires: int, ordre: list[int]) -> list[int]:
    # Les variables numérotées i et i+paires doivent avoir la même valeur.
    mots_valides = [
        tuple(bits[i % paires] for i in ordre)
        for bits in product((0, 1), repeat=paires)
    ]
    profil = []
    for coupe in range(len(ordre) + 1):
        lignes = [0] * (1 << coupe)
        for mot in mots_valides:
            ligne = entier(mot[:coupe])
            colonne = entier(mot[coupe:])
            lignes[ligne] |= 1 << colonne
        profil.append(rang_binaire(lignes))
    return profil


def entier(bits: tuple[int, ...]) -> int:
    valeur = 0
    for bit in bits:
        valeur = 2 * valeur + bit
    return valeur


def clause_interdite(variables, valeurs) -> tuple[int, ...]:
    """Seule l'affectation indiquée rend la clause fausse."""
    return tuple(-v if b else v for v, b in zip(variables, valeurs, strict=True))


def chaine_parite(taille: int) -> list[tuple[int, ...]]:
    # Le premier bit sert d'accumulateur. Chaque autre bit a une sortie auxiliaire.
    clauses = []
    precedent = 1
    for variable in range(2, taille + 1):
        sortie = taille + variable - 1
        for a, b in product((0, 1), repeat=2):
            clauses.append(clause_interdite((precedent, variable, sortie),
                                            (a, b, 1 ^ a ^ b)))
        precedent = sortie
    clauses.append((precedent,))
    return clauses


def satisfait(clauses: list[tuple[int, ...]], bits: tuple[int, ...]) -> bool:
    return all(any(bits[abs(lit) - 1] == (lit > 0) for lit in clause)
               for clause in clauses)


def controle_parite(taille: int) -> dict:
    entrees = list(product((0, 1), repeat=taille))
    directe = [clause_interdite(range(1, taille + 1), bits)
               for bits in entrees if sum(bits) % 2 == 0]
    chaine = chaine_parite(taille)
    solutions = 0
    for bits in entrees:
        extensions = sum(
            satisfait(chaine, bits + auxiliaires)
            for auxiliaires in product((0, 1), repeat=taille - 1)
        )
        parite = sum(bits) % 2
        assert extensions == parite and satisfait(directe, bits) == bool(parite)
        solutions += extensions
    return {"entrees": taille, "auxiliaires_chaine": taille - 1,
            "clauses_chaine": len(chaine), "clauses_directes": len(directe),
            "solutions": solutions}


def main() -> None:
    egalites = []
    for paires in range(1, 7):
        blocs = list(range(2 * paires))
        entrelace = [v for paire in zip(range(paires), range(paires, 2 * paires))
                     for v in paire]
        profils = {}
        for nom, ordre in (("blocs", blocs), ("entrelace", entrelace)):
            rangs = profil_egalites(paires, ordre)
            for i, rang in enumerate(rangs):
                prefixe = set(ordre[:i])
                traversees = sum((v in prefixe) != (v + paires in prefixe)
                                 for v in range(paires))
                assert rang == 2 ** traversees
            profils[nom] = rangs
        egalites.append({"paires": paires, "rangs_par_coupe": profils})
    resultat = {"corps_des_rangs": "F2", "egalites": egalites,
                "parite": [controle_parite(n) for n in range(2, 9)]}
    chemin = Path(__file__).with_name("resultats.json")
    chemin.write_text(json.dumps(resultat, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(egalites)} tailles d'égalités et {len(resultat['parite'])} tailles de parité vérifiées.")


if __name__ == "__main__":
    main()
