"""Vérifie la première promesse à trois variables qui contient le simplexe entier."""

from itertools import product

from certificats_gap_mcsp import tables_interieures, valeur
from partitions_gap_mcsp import enveloppe_affine


def experience() -> None:
    sources, une_porte = tables_interieures(3)
    deux_portes = set(une_porte)
    for premiere in une_porte:
        fils = sources | {premiere}
        for f, i, j in product(range(16), fils, fils):
            t = sum(valeur(f, (i >> k) & 1, (j >> k) & 1) << k for k in range(8))
            deux_portes.add(t)

    sommets = [0, *(1 << i for i in range(8))]
    assert set(sommets) <= deux_portes
    total = 1 << len(sommets)
    admissible = [False] * total
    minimum = [len(sommets) + 1] * total
    minimum[0] = 0
    for masque in range(1, total):
        bloc = {t for i, t in enumerate(sommets) if (masque >> i) & 1}
        enveloppe = enveloppe_affine(bloc)
        assert len(enveloppe) == 1 << (len(bloc) - 1)
        admissible[masque] = enveloppe <= deux_portes
        partie = masque
        while partie:
            if admissible[partie]:
                minimum[masque] = min(minimum[masque], 1 + minimum[masque ^ partie])
            partie = (partie - 1) & masque

    m, kappa = len(deux_portes), minimum[-1]
    # Pour x >= 1, floor(log2 x) = floor(log2 floor(x)).
    borne5 = max(0, 7 - (m.bit_length() - 1))
    borne7 = max(0, 7 - ((m // kappa).bit_length() - 1))
    print(f"n=3, a=b=2, |S|={len(sommets)}, M={m}, κ={kappa}, "
          f"blocs admissibles={sum(admissible)}/{total-1}, B5={borne5}, B7={borne7}")


if __name__ == "__main__":
    experience()
