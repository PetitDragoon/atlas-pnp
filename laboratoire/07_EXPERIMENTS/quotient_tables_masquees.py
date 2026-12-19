"""Confrontation CYC-0009 : lois exactes, circuits des rapports et maximum sous budget."""

from collections import Counter
from fractions import Fraction
from itertools import product

from certificats_gap_mcsp import Circuit, ET, OU, XOR, joindre, table_affine, tables_interieures
from distinction_gap_mcsp import tables_deux_portes, tests


NOR = 1  # Sorties 1, 0, 0, 0 aux entrées 00, 01, 10, 11.


def circuits_des_rapports() -> list[tuple[str, Circuit, int]]:
    a = Circuit(8)
    g = joindre(a, XOR, list(range(8)))
    sortie_a = a.ajouter(XOR, a.ajouter(ET, g, 0), a.ajouter(ET, g, 1))
    circuits = [("A", a, sortie_a)]
    for nom, porte in [("B", ET), ("C", NOR)]:
        dag = Circuit(8)
        # Plans x1=0 et x2=0 : deux bits communs, plus deux bits propres par plan.
        commun = dag.ajouter(XOR, 0, 4)
        p = dag.ajouter(XOR, commun, dag.ajouter(XOR, 2, 6))
        q = dag.ajouter(XOR, commun, dag.ajouter(XOR, 1, 5))
        circuits.append((nom, dag, dag.ajouter(porte, p, q)))
    return circuits


def circuit_du_maximum() -> tuple[Circuit, int]:
    dag = Circuit(8)
    fils = list(range(8))
    for bit in (1, 2, 4):
        for i in range(8):
            if i & bit:
                fils[i] = dag.ajouter(XOR, fils[i], fils[i ^ bit])
    a, b, c = (fils[i] for i in (3, 5, 6))
    ab = dag.ajouter(ET, a, b)
    autre_paire = dag.ajouter(ET, c, dag.ajouter(OU, a, b))
    deux_ou_plus = dag.ajouter(OU, ab, autre_paire)
    return dag, dag.ajouter(NOR, fils[7], deux_ou_plus)


def pivots_et_syndrome(t: int) -> tuple[int, int]:
    origine = t & 1
    pente = sum((((t >> (1 << i)) & 1) ^ origine) << i for i in range(3))
    interpolation = table_affine(origine, pente)
    pivots = sum(((t >> x) & 1) << j for j, x in enumerate((0, 1, 2, 4)))
    residu = t ^ interpolation
    syndrome = sum(((residu >> x) & 1) << j for j, x in enumerate((3, 5, 6, 7)))
    return pivots, syndrome


def experience() -> None:
    sources, faciles = tables_interieures(3)
    masques = {table_affine(d, l) for d, l in product(range(2), range(8))}
    coordonnees = [pivots_et_syndrome(t) for t in range(256)]
    assert len(set(coordonnees)) == 256 and len(masques) == 16
    optimal, sortie = circuit_du_maximum()
    assert len(optimal.portes) == 17 < 24
    circuits = circuits_des_rapports() + tests() + [("maximum", optimal, sortie)]
    for m, base in [(1, faciles), (2, tables_deux_portes(sources, faciles))]:
        classes = Counter(coordonnees[f][1] for f in base)
        poids = Counter(f ^ h for f in base for h in masques)
        total = len(base) * len(masques)
        for t, (_, syndrome) in enumerate(coordonnees):
            assert poids[t] == classes[syndrome]
        optimum = {t for t in range(256) if 256 * poids[t] > total}
        assert optimum == {t for t in range(256) if optimal.evaluer(t, sortie)}
        profil = sorted(Counter(classes[z] for z in range(16)).items())
        print(f"m={m}, tables={len(base)}, couples (effectif de classe, nombre)={profil}")
        for nom, dag, fil in circuits:
            acceptes = {t for t in range(256) if dag.evaluer(t, fil)}
            oui = sum(poids[t] for t in acceptes)
            delta = abs(Fraction(oui, total) - Fraction(len(acceptes), 256))
            print(f"  {nom}: {len(dag.portes)} portes, {oui}/{total} contre "
                  f"{len(acceptes)}/256, avantage={delta}")
        for w in (1, 2, 3):
            normales = [v for v in range(1, 8) if v.bit_count() == w]
            impairs = set()
            for v, cote in product(normales, (0, 1)):
                plan = sum(1 << x for x in range(8) if (v & x).bit_count() % 2 == cote)
                impairs.add(sum((f & plan).bit_count() % 2 for f in base))
            assert len(impairs) == 1
            print(f"  Plan de normale de poids {w}: {impairs.pop()}/{len(base)} impairs")


if __name__ == "__main__":
    experience()
