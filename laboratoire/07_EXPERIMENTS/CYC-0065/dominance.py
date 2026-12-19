"""Rejouer deux contre-exemples de dominance du nombre de feuilles sur NON."""

from collections import Counter
from itertools import count, product

from recouvrement import Formule, choisir, enfants, normaliser


def seuil_sigma_un() -> int:
    """Premier M de l'annexe de sparsification pour k=3 et sigma=1."""
    m = 16
    while True:
        c = 4 * (1 + 3 * m)
        if 16 * (4 * c * m - 1).bit_length() <= m:
            return m
        m *= 2


def famille(seuil: int, centrale: bool) -> tuple[Formule, tuple[int, int]]:
    """Variables privées dans l'ordre des étoiles, puis deux variables du noyau."""
    h, c, b, d = 1, 2, 3, 4
    prives = count(5 if centrale else 2)

    def etoile(pivot: int, taille: int) -> list[tuple[int, int]]:
        return [(pivot, next(prives)) for _ in range(taille)]

    clauses = etoile(h, seuil)
    if centrale:
        clauses += [(b, c), (c, d), (c, -h)]
        clauses += etoile(c, seuil - 3)
        clauses += etoile(b, seuil - 1)
        clauses += etoile(d, seuil - 1)
    else:
        clauses += etoile(-h, seuil)

    p, q = next(prives), next(prives)
    clauses += [(i * p, j * q) for i, j in product((-1, 1), repeat=2)]
    return normaliser(clauses), (p, q)


def verifier_non(formule: Formule, noyau: tuple[int, int]) -> int:
    """Trouver dans la feuille la clause fausse sous chaque restriction de p,q."""
    p, q = noyau
    rejets = 0
    for p_vrai, q_vrai in product((False, True), repeat=2):
        faux = frozenset((-p if p_vrai else p, -q if q_vrai else q))
        if faux not in formule:
            raise ValueError("La restriction ne possède plus son certificat de rejet")
        rejets += 1
    return rejets


def rejouer(seuil: int, centrale: bool, partition: bool) -> None:
    racine, noyau = famille(seuil, centrale)
    pile = [("", racine)]
    pivots = {}
    rejets = {}
    stats = Counter()
    visites = 0
    while pile:
        chemin, formule = pile.pop()
        visites += 1
        choix = choisir(formule, seuil, stats)
        if choix is None:
            rejets[chemin] = verifier_non(formule, noyau)
            continue
        largeur, coeur = choix
        assert largeur == 2 and len(coeur) == 1
        pivots[chemin] = next(iter(coeur))
        a, b = enfants(formule, choix, partition, stats)
        pile.extend(((chemin + "B", b), (chemin + "A", a)))

    attendu = {"": 1, "A": 2 if centrale else -1}
    if centrale and partition:
        attendu.update(B=3, BA=4)
    elif centrale:
        attendu.update(B=2)
    elif not partition:
        attendu.update(B=-1)
    assert pivots == attendu
    feuilles_prevues = {
        chemin + fils for chemin in attendu for fils in ("A", "B")
        if chemin + fils not in attendu
    }
    assert set(rejets) == feuilles_prevues
    assert visites == len(attendu) + len(rejets) == 2 * len(rejets) - 1
    variante = "partition" if partition else "recouvrement"
    nom = "étoile centrale" if centrale else "étoiles opposées"
    print(f"M={seuil} | {nom} | {variante} | {visites} nœuds | "
          f"{len(rejets)} feuilles NON ({', '.join(rejets)}) | "
          f"{sum(rejets.values())} restrictions rejetées")


def main() -> None:
    seuil_manuscrit = seuil_sigma_un()
    print(f"Premier seuil du manuscrit pour sigma=1 : M={seuil_manuscrit}")
    for seuil in dict.fromkeys((3, 4, 16, seuil_manuscrit)):
        for centrale in (False, True):
            for partition in (False, True):
                rejouer(seuil, centrale, partition)


if __name__ == "__main__":
    main()
