"""Épreuves d’ouverture de CYC-0007, pour les promesses à deux et trois variables."""

from itertools import combinations

from certificats_gap_mcsp import Circuit, separateur_polynome, tables_interieures


def enveloppe_affine(bloc: set[int]) -> set[int]:
    origine = min(bloc)
    directions = {0}
    for point in bloc:
        direction = point ^ origine
        directions |= {v ^ direction for v in directions}
    return {origine ^ v for v in directions}


def minimum_blocs(ancres: set[int], admises: set[int]) -> int:
    """Choisir le bloc de la première ancre, puis partitionner le complément."""
    if not ancres:
        return 0
    premiere = min(ancres)
    autres = sorted(ancres - {premiere})
    minimum = len(ancres)
    for taille in range(len(autres) + 1):
        for partie in combinations(autres, taille):
            bloc = {premiere, *partie}
            if enveloppe_affine(bloc) <= admises:
                minimum = min(minimum, 1 + minimum_blocs(ancres - bloc, admises))
    return minimum


def portes_variables(dag: Circuit, ancres: set[int]) -> int:
    def varie(fil: int) -> bool:
        return len({dag.evaluer(t, fil) for t in ancres}) == 2

    return sum(1 for porte, gauche, droite in dag.portes
               if porte.bit_count() % 2 and varie(gauche) and varie(droite))


def epreuves() -> None:
    for n, b in [(2, 0), (3, 1)]:
        ancres, une_porte = tables_interieures(n)
        admises = ancres if b == 0 else une_porte
        kappa = minimum_blocs(ancres, admises)
        assert kappa == 2
        print(f"n={n}, a=0, b={b}, |Y|={len(ancres)}, M={len(admises)}, κ={kappa}")
        if n == 3:
            dag, sortie = separateur_polynome()
            acceptees = {t for t in range(1 << dag.entrees) if dag.evaluer(t, sortie)}
            assert ancres <= acceptees <= admises
            q = dag.nombre_non_affines()
            v = portes_variables(dag, ancres)
            assert (q, v) == (6, 1)
            print(f"DAG de CYC-0005 : q={q}, v={v}, tables acceptées={len(acceptees)}")


if __name__ == "__main__":
    epreuves()
