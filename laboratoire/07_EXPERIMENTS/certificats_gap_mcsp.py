"""Contrôles finis de CYC-0005 sur des DAG binaires avec sorties partagées."""

from dataclasses import dataclass, field
from functools import reduce
from itertools import product
import json


# Une étiquette donne les sorties dans l'ordre 00, 01, 10, 11, bit faible d'abord.
ET, XOR, XNOR, OU = 8, 6, 9, 14


def valeur(porte: int, gauche: int, droite: int) -> int:
    return (porte >> (2 * gauche + droite)) & 1


def rang(lignes: list[int]) -> int:
    pivots: dict[int, int] = {}
    for ligne in lignes:
        while ligne:
            place = ligne.bit_length()
            if place not in pivots:
                pivots[place] = ligne
                break
            ligne ^= pivots[place]
    return len(pivots)


@dataclass
class Circuit:
    entrees: int
    portes: list[tuple[int, int, int]] = field(default_factory=list)

    def ajouter(self, porte: int, gauche: int, droite: int) -> int:
        self.portes.append((porte, gauche, droite))
        return self.entrees + 1 + len(self.portes)

    def evaluer(self, mot: int, sortie: int) -> int:
        fils = [(mot >> i) & 1 for i in range(self.entrees)] + [0, 1]
        for porte, gauche, droite in self.portes:
            fils.append(valeur(porte, fils[gauche], fils[droite]))
        return fils[sortie]

    def nombre_non_affines(self) -> int:
        return sum(porte.bit_count() % 2 for porte, _, _ in self.portes)

    def certificat(self, ancre: int, sortie: int) -> list[int]:
        """Forme affine par fil ; le bit d'indice N est le terme constant."""
        un = 1 << self.entrees
        formes = [1 << i for i in range(self.entrees)] + [0, un]
        equations = []
        for porte, gauche, droite in self.portes:
            u, v = formes[gauche], formes[droite]
            if porte.bit_count() % 2:
                bit = ((ancre | un) & u).bit_count() % 2
                equations.append(u ^ (bit * un))
                zero = valeur(porte, bit, 0)
                pente = zero ^ valeur(porte, bit, 1)
                forme = (zero * un) ^ (pente * v)
            else:
                zero = valeur(porte, 0, 0)
                forme = (zero * un ^ (zero ^ valeur(porte, 1, 0)) * u
                         ^ (zero ^ valeur(porte, 0, 1)) * v)
            formes.append(forme)
        bit_sortie = self.evaluer(ancre, sortie)
        equations.append(formes[sortie] ^ (bit_sortie * un))
        return equations


def points(n: int, equations: list[int]) -> set[int]:
    un = 1 << n
    return {t for t in range(un)
            if all(((t | un) & ligne).bit_count() % 2 == 0 for ligne in equations)}


def verifier_certificat(dag: Circuit, sortie: int, t: int) -> int:
    n = dag.entrees
    equations = dag.certificat(t, sortie)
    masque = (1 << n) - 1
    r = rang([ligne & masque for ligne in equations])
    solutions = points(n, equations)
    image = dag.evaluer(t, sortie)
    if (t not in solutions or len(solutions) != 1 << (n - r)
            or r > dag.nombre_non_affines() + 1
            or any(dag.evaluer(x, sortie) != image for x in solutions)):
        raise ValueError((dag, sortie, t, equations))
    return r


def tables_interieures(n: int) -> tuple[set[int], set[int]]:
    nbits = 1 << n
    sources = {0, (1 << nbits) - 1}
    sources.update(sum(((j >> i) & 1) << j for j in range(nbits)) for i in range(n))
    tables = set(sources)
    for porte, gauche, droite in product(range(16), sources, sources):
        tables.add(sum(valeur(porte, (gauche >> j) & 1, (droite >> j) & 1) << j
                       for j in range(nbits)))
    return sources, tables


def joindre(dag: Circuit, porte: int, indices: list[int]) -> int:
    return reduce(lambda u, v: dag.ajouter(porte, u, v), indices)


def separateur_support() -> tuple[Circuit, int]:
    dag = Circuit(8)
    absences = []
    for direction in (1, 2, 4):
        egalites = [dag.ajouter(XNOR, x, x ^ direction) for x in range(8) if not x & direction]
        absences.append(joindre(dag, ET, egalites))
    return dag, joindre(dag, OU, absences)


def separateur_polynome() -> tuple[Circuit, int]:
    dag = Circuit(8)
    coefs = [joindre(dag, XOR, [t for t in range(8) if t & s == t]) for s in range(8)]
    un = dag.entrees + 1
    hauts_nuls = [dag.ajouter(XOR, coefs[i], un) for i in (3, 5, 6, 7)]
    tous_lineaires = joindre(dag, ET, [coefs[i] for i in (1, 2, 4)])
    conditions = hauts_nuls + [dag.ajouter(XOR, tous_lineaires, un)]
    return dag, joindre(dag, ET, conditions)


def table_affine(constante: int, masque: int) -> int:
    return sum((constante ^ ((x & masque).bit_count() % 2)) << x for x in range(8))


def etudier_separateur(dag, sortie, oui, admises, attendu):
    accepte = {t for t in range(256) if dag.evaluer(t, sortie)}
    if not (oui <= accepte <= admises) or accepte != attendu:
        raise ValueError("Le séparateur viole la promesse ou diffère de son oracle.")
    rangs = [verifier_certificat(dag, sortie, t) for t in sorted(oui)]
    return {"portes_non_affines": dag.nombre_non_affines(), "tables_acceptees": len(accepte),
            "rangs_extraits_aux_cinq_oui": rangs}


def experience() -> dict:
    oui, admises = tables_interieures(3)
    assert (len(oui), len(admises) - len(oui), 256 - len(admises)) == (5, 33, 218)
    support, s = separateur_support()
    polynome, p = separateur_polynome()
    affines = {table_affine(c, masque) for c in (0, 1)
               for masque in range(8) if masque.bit_count() <= 2}
    premier = etudier_separateur(support, s, oui, admises, admises)
    second = etudier_separateur(polynome, p, oui, admises, affines)
    # Les 14 entrées acceptées imposent dim V ≤ 3. Pour chaque ancre, l'un de
    # ces trois espaces de dimension 3 (un coefficient linéaire nul) la contient.
    espaces = [{table_affine(c, m) for c in (0, 1) for m in range(8) if not m & bit}
               for bit in (1, 2, 4)]
    for espace in espaces:
        assert espace <= affines and len(espace) == 8 and rang(list(espace)) == 3
    assert all(any(t in espace for espace in espaces) for t in oui)
    assert len(affines) == 14 and polynome.nombre_non_affines() == 6
    second["rang_minimal_a_chaque_oui"] = 5
    second["somme_des_cinq_minima"] = len(oui) * 5

    # n=2, b=1 couvre toute la table des possibilités. Une complétion affine
    # non constante impose exactement une équation, même avec q=0.
    oui2, admises2 = tables_interieures(2)
    pair = Circuit(4)
    parite_paire = joindre(pair, XOR, [0, 1, 2, 3, 5])
    assert len(admises2) == 16 and all(pair.evaluer(t, parite_paire) for t in oui2)
    assert sum(pair.evaluer(t, parite_paire) for t in range(16)) == 8
    assert all(verifier_certificat(pair, parite_paire, t) == 1 for t in oui2)
    sans_sortie = points(4, pair.certificat(0, parite_paire)[:-1])
    rejets = sum(1 for t in sans_sortie if not pair.evaluer(t, parite_paire))
    assert rejets == 8

    # Toutes les étiquettes binaires, tous les couples ordonnés de sources et
    # les deux couleurs de sortie sur deux bits extérieurs, hors contrainte de promesse.
    verifies = 0
    for porte, u, v in product(range(16), range(4), range(4)):
        dag = Circuit(2)
        fil = dag.ajouter(porte, u, v)
        for ancre in range(4):
            verifier_certificat(dag, fil, ancre)
            verifies += 1
    sources = Circuit(2)
    for fil, t in product(range(4), range(4)):
        verifier_certificat(sources, fil, t)
    partage = Circuit(2)
    fil = partage.ajouter(ET, 0, 1)
    annulation = partage.ajouter(XOR, fil, fil)
    assert all(partage.evaluer(t, annulation) == 0 for t in range(4))
    for t in range(4):
        verifier_certificat(partage, annulation, t)
    return {"n3_a0_b1": {"oui": len(oui), "libres": len(admises - oui), "non": 256 - len(admises)},
            "separateur_A": premier, "separateur_B_C": second,
            "n2_a0_b1_parite_paire": {"q": pair.nombre_non_affines(), "rang_minimal": 1,
                                      "rejets_sans_equation_de_sortie": rejets},
            "certificats_dag_une_porte_deux_bits": verifies,
            "certificats_sur_sources": 16, "certificats_avec_annulation_partagee": 4}


if __name__ == "__main__":
    print(json.dumps(experience(), ensure_ascii=False, indent=2))
