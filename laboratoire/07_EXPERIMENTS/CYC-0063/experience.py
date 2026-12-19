"""Contrôles indépendants de la couverture par des arbres de parités, et des échelles."""
from functools import lru_cache
from math import comb, isqrt


def optimum(r: int, h: int) -> list[int]:
    """Nombre minimal de mots acceptés quand la boule de Hamming doit être couverte."""
    plein = (1 << (1 << r)) - 1
    boule = sum(1 << x for x in range(1 << r) if x.bit_count() <= h)
    parites = [sum(1 << x for x in range(1 << r) if (a & x).bit_count() % 2)
               for a in range(1, 1 << r)]

    @lru_cache(None)
    def minimum(cellule: int, profondeur: int) -> int:
        occupes = cellule & boule
        if not occupes:
            return 0
        if profondeur == 0 or occupes == cellule:
            return cellule.bit_count()
        prix = cellule.bit_count()
        for forme in parites:
            gauche = cellule & forme
            droite = cellule ^ gauche
            if gauche and droite:
                prix = min(prix, minimum(gauche, profondeur - 1)
                           + minimum(droite, profondeur - 1))
        return prix

    resultats = [minimum(plein, d) for d in range(r + 1)]
    assert all(v >= 1 << (r - max(0, d - h))
               for d, v in enumerate(resultats))
    assert resultats[-1] == sum(comb(r, j) for j in range(h + 1))
    return resultats


def puissance_racine(n: int, hauteur: int) -> int:
    v = 1 << n
    for _ in range(hauteur):
        v = isqrt(v)
    return v


def log_majorant(d: int, j: int) -> int:
    """Exposant entier qui majore strictement log₂|E_j^(d)|."""
    a = d + j + 2
    return (j + 1).bit_length() + a.bit_length() + j * (4 + 2 * a.bit_length())


def reperes(n: int) -> None:
    k = (n + 1) // 2
    m = puissance_racine(n, 3) // (10 * n) - n - 1
    b = puissance_racine(k, 2)
    plafond_tirages = log_majorant(n, m) + comb(n, 2)
    plafond_court = log_majorant(k, b)
    longueur_bloc = n // 16
    blocs = (n + longueur_bloc - 1) // longueur_bloc
    cout_blocs = blocs * ((1 << (longueur_bloc + 1)) - 2)
    h = (m - cout_blocs) // blocs
    assert h >= 1 and m >= n and plafond_tirages + plafond_court < 1 << k
    # Un arbre de J−1 multiplexeurs produit n'importe laquelle des 2^J tables.
    capacite = 1 << ((b // 3 + 1).bit_length() - 1)
    assert plafond_tirages + 1 < capacite
    # Paramètres de l'amplification, sans postuler l'existence du lecteur local.
    j = n // 4
    longueur = 1 << j
    copies = 1 << k
    assert copies * longueur <= 1 << (n - 2)
    assert copies * (3 * longueur ** 2 + 1) <= n * (1 << n)
    assert log_majorant(j, m + j * j + 1) < longueur - 1
    print(f"n={n}, k={k}, m={m}, b={b}, rayon sparse certifié={h}, "
          f"log₂(tirages) + log₂(volume court) < K : vrai")


if __name__ == '__main__':
    for rayon in (0, 1, 2):
        print(f"r=4, h={rayon} : {optimum(4, rayon)} / 16")
    for n_repere in (320, 321):
        reperes(n_repere)
