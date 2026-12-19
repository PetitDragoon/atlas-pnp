"""CYC-0017. Loi entière à quatre variables, faces constantes et couplages."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, prod

from certificats_gap_mcsp import Circuit, ET, XOR, joindre, valeur
from classes_additives_profils import etages
from masses_profils_mixtes import profil
from partage_des_avantages import coefficient


def seconde(table: int, z: int) -> int:
    return ((table >> (4 * z)) & 15).bit_count() % 2


def gradient(table: int, z: int, ell: int) -> int:
    h = seconde(table, z)
    return sum((h ^ seconde(table, z ^ (1 << i))) << i for i in range(ell))


def boule(n: int, m: int) -> set[int]:
    return next(t for j, t in etages(n, m) if j == m)


def quatre_variables() -> None:
    tables = boule(4, 4)
    petits = boule(3, 3)
    d1, d2 = len(petits), len(boule(2, 2))
    b = sum((g & 15).bit_count() % 2 for g in petits)
    poids, faces, par_origine = Counter(), Counter(), Counter()
    quartiques, sans_quartique = Counter(), Counter()
    avec_face_profil_nul = 0
    intersections = Counter()
    energie = 0
    for t in tables:
        y = gradient(t, 0, 2)
        poids[y.bit_count()] += 1
        lecture = lambda x: (t >> x) & 1
        assert y == profil(lecture, 2)[1]
        face_constante = []
        for i in (2, 3):
            image = {lecture(x) for x in range(16) if not (x & (1 << i))}
            if len(image) == 1:
                face_constante.append((i, image.pop()))
        for i, bit in face_constante:
            intersections[i, bit] += 1
        if len(face_constante) == 2:
            assert face_constante[0][1] == face_constante[1][1]
            intersections['deux', face_constante[0][1]] += 1
        if face_constante:
            faces[y.bit_count()] += 1
            avec_face_profil_nul += (y & 1) == 0
        locaux = [gradient(t, v, 2) for v in range(4)]
        par_origine.update(v.bit_count() for v in locaux)
        # À k=1, l’énergie de la loi par origine est le carré du biais.
        energie += (4 - 2 * sum(v & 1 for v in locaux))**2
        if t.bit_count() % 2:
            quartiques[y & 1] += 1
        else:
            nombre = sum(coefficient(lecture, s) for s in combinations(range(4), 3))
            sans_quartique[nombre] += 1
    assert par_origine == Counter({j: 4*v for j, v in poids.items()})
    assert all(intersections[i, v] == d1 for i in (2, 3) for v in (0, 1))
    assert all(intersections['deux', v] == d2 for v in (0, 1))
    union = 2 * (2 * d1 - d2)
    assert faces == Counter({0: union - 4*b, 1: 4*b})
    assert avec_face_profil_nul == union - 2*b
    assert quartiques[0] == quartiques[1]
    difference = sum(Fraction(2-j, 2)*v for j, v in sans_quartique.items())
    assert difference == 8360 - 5264
    x = (difference / len(tables))**2
    moyenne = Fraction(energie, 16*len(tables))
    assert moyenne > Fraction(1, 16) > x
    print(f"E₄(4) : J={sorted(poids.items())}, |E₃(3)|={d1}, |E₂(2)|={d2}, B={b}.")
    print(f"Faces constantes : union={union}, J=0 : {faces[0]}, J=1 : {faces[1]}, "
          f"profil observé nul : {avec_face_profil_nul}.")
    print(f"Quartique présent, a₀,a₁={quartiques[0]},{quartiques[1]}. "
          f"Sans quartique par nombre de cubiques : {sorted(sans_quartique.items())}.")
    print(f"Énergie moyenne par translation={moyenne}, X={x}, écart={moyenne-x}.")


def etoiles(ell: int, k: int) -> None:
    sommets = 1 << ell
    total = 0
    for h in range(1 << sommets):
        effectifs = Counter()
        for z in range(sommets):
            v = sum((((h >> z) ^ (h >> (z ^ (1 << i)))) & 1) << i for i in range(k))
            effectifs[v] += 1
        total += sum(t*t for t in effectifs.values())
    energie = Fraction((1 << k)*total, (1 << sommets)*sommets**2) - 1
    assert energie == Fraction((1 << k) - 1 + k + comb(k, 2), sommets)
    print(f"Modèle h uniforme sur toutes les tables, ℓ={ell}, k={k}, E[énergie]={energie}.")


def couplages(indices: tuple[int, ...]):
    if len(indices) <= 1:
        yield (), indices
        return
    i, *autres = indices
    if len(indices) % 2:
        for paires, _ in couplages(tuple(autres)):
            yield paires, (i,)
    for j in autres:
        for paires, libre in couplages(tuple(v for v in autres if v != j)):
            yield ((i, j), *paires), libre


def petits_couplages(n: int) -> None:
    ell = n - 2
    # Les entiers codent le support en monômes de la forme normale algébrique.
    # Le bit de rang masque(S) représente le coefficient du monôme S.
    petits_g = [0, 1] + [1 << (1 << i) for i in range(1, n)]
    vus = set()
    poids = Counter()
    nombre = 0
    for paires, libre in couplages(tuple(range(ell))):
        nombre += 1
        assert len(libre) == ell % 2
        quartiques = sum(1 << (3 | (1 << (i+2)) | (1 << (j+2))) for i, j in paires)
        for w in range(1 << ell):
            cubiques = sum(1 << (3 | (1 << (i+2))) for i in range(ell) if (w >> i) & 1)
            for g, a, s in product(petits_g, range(2), range(2)):
                anf = quartiques ^ cubiques ^ (s << 3) ^ (a << 1) ^ g
                assert anf not in vus
                vus.add(anf)
                poids[w.bit_count()] += 1
            # Sur chaque face au moins un monôme quartique de M survit.
            assert all(any(i not in paire for paire in paires) for i in range(ell))
    multiplicite = 4 * nombre * len(petits_g)
    assert poids == Counter({j: comb(ell, j)*multiplicite for j in range(ell+1)})
    print(f"Couplages n={n}, m=n, M={nombre}, famille={len(vus)}, "
          f"effectif par mot complet={multiplicite}.")


def circuit_calendrier(n: int) -> None:
    ell = n-2
    m = isqrt(isqrt(1 << n)) // n - n - 1  # c=1, β=1/4
    dag = Circuit(n)
    fils, mot = [], 0
    for i in range(0, ell-1, 2):
        u, v = int(i % 3 == 0), int(i % 5 == 0)
        table = sum(((a ^ u) & (b ^ v)) << (2*a+b) for a,b in product(range(2), repeat=2))
        fils.append(dag.ajouter(table, i+2, i+3))
        mot |= (v << i) | (u << (i+1))
    if ell % 2:
        fils.append(n-1)
        mot |= 1 << (ell-1)
    h = joindre(dag, XOR, fils)
    op, g, d = dag.portes[-1]
    dag.portes[-1] = (15 ^ op, g, d)  # s=1
    interieur = dag.ajouter(ET, 1, h)
    noyau = dag.ajouter(4, 0, interieur)  # x₁(1+x₂h)
    paires = list(combinations(range(1,n), 2))[:26]
    produits = [dag.ajouter(ET, i, j) for i,j in paires]
    fond = dag.ajouter(XOR, joindre(dag, XOR, produits), n-1)
    sortie = dag.ajouter(XOR, noyau, fond)
    assert len(dag.portes) == n + 52 <= m
    assert profil(lambda x: dag.evaluer(x, sortie), ell)[1] == mot
    assert valeur(4,1,0) == 1 and valeur(4,1,1) == 0
    print(f"Calendrier n={n}, m={m}, circuit construit={len(dag.portes)}, "
          f"{ell} coefficients cubiques relus, J={mot.bit_count()}.")


if __name__ == '__main__':
    quatre_variables()
    for ell, k in ((2,1),(3,2),(4,2)):
        etoiles(ell,k)
    for n in (6,7):
        petits_couplages(n)
    for n in (52,53):
        circuit_calendrier(n)
    borne = 4 * prod(range(1, 50, 2)) * 104 * sum(comb(1275,j) for j in range(27))
    print(f"n=52, borne par mot cubique complet={borne}, plancher log₂={borne.bit_length()-1}.")
