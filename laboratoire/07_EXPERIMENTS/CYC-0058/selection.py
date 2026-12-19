"""Sélection déterministe d'une ligne, via un compteur de systèmes de zéros communs."""
from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction

# L'oracle du préfixe renvoie N(A, v_i=0 pour i dans unites, parite(ligne)=0).
# Une ligne vide exprime 0=0. Les indices de clause sont en base zéro.
Score = Callable[[tuple[int, ...], tuple[int, ...]], int]


@dataclass(frozen=True)
class Choix:
    ligne: tuple[int, ...]
    survivants: int
    indices: tuple[int, ...]
    appels_couverture: int
    appels_coefficients: int


def choisir(m: int, p: int, score: Score) -> Choix:
    if m < 1 or p < 1:
        raise ValueError("Une feuille non vide et une longueur positive sont requises.")
    couverture = 0
    if p >= m:
        indices = tuple(range(m))
    else:
        # Un indice par pas. Les coordonnées déjà fixées sont nulles sur les non-couverts.
        selection = ()
        libres = dict.fromkeys(range(m))
        for _ in range(p):
            def reste(i):
                return score(selection + (i,), ())
            meilleur = min(libres, key=reste)
            couverture += len(libres)
            selection += (meilleur,)
            del libres[meilleur]
        indices = selection

    # Avec une ligne initialement vide, ajouter le premier indice ne peut
    # qu'abaisser le score sur le suffixe nul. Aucun compte pour cette décision.
    ligne = (indices[0],)
    if len(indices) == 1:
        return Choix(ligne, score((), ligne), indices, couverture, 1)
    for j, i in enumerate(indices[1:], start=1):
        suffixe = indices[j + 1:]
        ajoute = ligne + (i,)
        sans = score(suffixe, ligne)
        avec = score(suffixe, ajoute)
        if avec < sans:
            ligne, survivants = ajoute, avec
        else:
            survivants = sans
    return Choix(ligne, survivants, indices, couverture, 2 * (len(indices) - 1))


def taux_certifie(m: int, p: int) -> Fraction:
    """Majorant à petits numérateur et dénominateur, exploitable pour l’arrêt CYC-0057."""
    return Fraction(1, 2) if p >= m else Fraction(11, 16)


def budget(n: int, j: int, taux: Fraction) -> int:
    return (2**n * taux.numerator**j) // taux.denominator**j
