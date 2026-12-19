"""Exercer sur une formule le chemin du sélecteur qui consulte le secours."""

from itertools import combinations

from regle import selectionner


def verifier() -> None:
    # Dans K_41, subdiviser les vingt arêtes d'un couplage. Le sous-graphe
    # des sommets publics a degré minimum 39. Le remplissage recrée K_41.
    clauses = []
    for a, b in combinations(range(1, 42), 2):
        if a % 2 and b == a + 1:
            h = 41 + (a + 1) // 2
            clauses.extend(((a, h), (h, b)))
        else:
            clauses.append((a, b))
    clauses.append((1, 3, 5))  # une ternaire dont les trois arêtes sont présentes
    plan = selectionner(clauses)
    assert len(clauses) == 841 and len(plan.ordre) == 61
    assert plan.seuil == 39 and plan.taille_coeur == 0
    assert plan.methode == "degre_apres_separateur" and plan.largeur_induite == 40
    print("841 clauses, k=39, cœur vide, secours consulté, largeur retenue 40.")


if __name__ == "__main__":
    verifier()
