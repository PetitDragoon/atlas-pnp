"""Entrées normalisées pour le test du résumé 2-adique de CYC-0057."""
from itertools import product
from pathlib import Path


def coeur(oui):
    return ((1,), (-1, -2 if oui else 2), (-2, 3), (-3,))


def formule(t, oui):
    if t < 0:
        raise ValueError("Le nombre de sélecteurs doit être positif ou nul.")
    clauses = list(coeur(oui))
    for i in range(t):
        s = 4 + 3*i
        x, y = s + 1, s + 2
        clauses.extend(((s, x), (-s, y)))
        precedent = 1 if i == 0 else s - 3
        clauses.append((-precedent, s))
    return 3*t + 3, tuple(clauses)


def stricte(n, clauses):
    """Remplacer chaque clause courte par toutes les polarités de ses bourrages privés."""
    sortie = []
    for clause in clauses:
        k = 3 - len(clause)
        auxiliaires = tuple(range(n + 1, n + 1 + k))
        n += k
        for signes in product((1, -1), repeat=k):
            sortie.append(clause + tuple(s*v for s, v in zip(signes, auxiliaires)))
    return n, tuple(sortie)


def dimacs(n, clauses):
    lignes = [f"p cnf {n} {len(clauses)}"]
    lignes.extend(" ".join(map(str, (*clause, 0))) for clause in clauses)
    return "\n".join(lignes) + "\n"


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parent
    for nom, oui in (("zero", False), ("multiple", True)):
        n, cs = stricte(*formule(1, oui))
        (dossier / f"triplets-{nom}.cnf").write_text(dimacs(n, cs))
    n, cs = formule(0, True)
    (dossier / "unique.cnf").write_text(dimacs(n, cs))
