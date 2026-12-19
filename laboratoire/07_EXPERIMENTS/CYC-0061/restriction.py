"""Contrôles finis du transfert entre longueurs. Exécuter avec Python 3."""
from collections import Counter


def seuil(longueur: int, denominateur_beta: int, c: int) -> int:
    """Plancher de 2^(longueur/denominateur_beta)/(c*longueur), en entiers."""
    bas, haut = 0, 1 << (longueur // denominateur_beta + 1)
    while haut - bas > 1:
        milieu = (bas + haut) // 2
        if (c * longueur * milieu) ** denominateur_beta <= 1 << longueur:
            bas = milieu
        else:
            haut = milieu
    return bas


def test_seuils() -> int:
    cas = 0
    for n in range(4, 321):
        k = (n + 1) // 2
        for c in (1, 3, 10):
            for denom in (4, 5, 8, 16):
                assert seuil(n, 2 * denom, c) <= seuil(k, denom, c)
                assert 2 ** (2 * k) <= n * 2 ** n
                cas += 1
    return cas


def test_face_uniforme() -> tuple[int, int]:
    # Adresses numérotées par leurs bits, pivots 0, 1, 2, 4, 8.
    n, k = 4, 2
    libres = [i for i in range(2 ** n) if i.bit_count() >= 2]
    fibres = Counter()
    for mot in range(1 << len(libres)):
        for pivots in range(1 << (n + 1)):
            face = 0
            for i in range(2 ** k):
                affine = pivots & 1
                for j in range(k):
                    if (i >> j) & 1:
                        affine ^= ((pivots >> (j + 1)) & 1) ^ (pivots & 1)
                residu = (mot >> libres.index(i)) & 1 if i in libres else 0
                face |= (residu ^ affine) << i
            fibres[face] += 1
    assert len(fibres) == 2 ** (2 ** k)
    assert set(fibres.values()) == {2 ** (2 ** n - 2 ** k)}
    return len(fibres), min(fibres.values())


if __name__ == "__main__":
    print(f"Seuils et budget exacts : {test_seuils()} cas.")
    images, fibre = test_face_uniforme()
    print(f"Sous-table uniforme : {images} images, {fibre} antécédents chacune.")
