"""Certificats des invariants additifs et des projections sur deux sites en période six."""

from collections import Counter, deque
from hashlib import sha256
from pathlib import Path
from random import Random
import sys

ICI = Path(__file__).resolve().parent
sys.path[:0] = [str(ICI.parents[2] / "experiences"), str(ICI.parent / "CYC-0075")]
from mobilite import cycles_caches, verifier_support
from reseau_glace import reseau


def arbre_couvrant(voisins):
    vus = {0}
    file = deque([0])
    arbre = set()
    while file:
        v = file.popleft()
        for w, e in voisins[v]:
            if w not in vus:
                vus.add(w)
                file.append(w)
                arbre.add(e)
    assert len(vus) == len(voisins)
    return arbre


def ajouter_colonne(cycle, arbre, base):
    """Élimination sur les cordes. Chaque ligne gardée a un pivot unité entier."""
    colonne = {e: (-1) ** i for i, e in enumerate(cycle) if e not in arbre}
    for pivot, ligne in base.items():
        coefficient = colonne.get(pivot, 0)
        if coefficient:
            for e, a in ligne.items():
                valeur = colonne.get(e, 0) - coefficient * a
                if valeur:
                    colonne[e] = valeur
                else:
                    colonne.pop(e, None)
    if not colonne:
        return
    unites = [e for e, val in colonne.items() if abs(val) == 1]
    # Une direction rejetée ne saurait servir à majorer le rang.
    assert unites, "Une colonne non nulle sans pivot unité demande un autre contrôle"
    pivot = min(unites)
    base[pivot] = {e: colonne[pivot] * val for e, val in colonne.items()}


def direct(masque, etat):
    support, impair, pair = masque
    bits = etat & support
    return bits == impair or bits == pair


def enroulement(cycle, coords, aretes):
    vecteur = [0, 0, 0]
    for j, e in enumerate(cycle):
        a, b = aretes[e]
        for i, (u, v) in enumerate(zip(coords[a], coords[b])):
            deplacement = (v - u + 3) % 6 - 3
            assert abs(deplacement) <= 1
            vecteur[i] += (-1) ** j * deplacement
    assert all(v % 6 == 0 for v in vecteur)
    return tuple(v // 6 for v in vecteur)


def verifier_rangs(cycles, par_arete, masques, reference, voisins, coords, aretes):
    arbre = arbre_couvrant(voisins)
    assert len(arbre) == 431
    base = {}
    rangs = {}
    enroulements = {}
    for longueur in (6, 8, 10, 12):
        valeurs = set()
        for cycle in cycles:
            if len(cycle) == longueur:
                ajouter_colonne(cycle, arbre, base)
                valeurs.add(enroulement(cycle, coords, aretes))
        rangs[longueur] = len(base)
        enroulements[longueur] = valeurs
    assert rangs == {6: 429, 8: 429, 10: 429, 12: 432}
    assert all(enroulements[l] == {(0, 0, 0)} for l in (6, 8, 10))
    signes_oublies = {v for w in enroulements[12] for v in (w, tuple(-x for x in w))}
    assert {(1, 0, 0), (0, 1, 0), (0, 0, 1)} <= signes_oublies

    premiers = [i for i, m in enumerate(masques) if direct(m, reference)]
    accessibles = set(premiers)
    for i in premiers:
        apres = reference ^ masques[i][0]
        for e in cycles[i]:
            accessibles.update(j for j in par_arete[e] if direct(masques[j], apres))
    base = {}
    for i in premiers:
        ajouter_colonne(cycles[i], arbre, base)
    assert len(premiers) == 781 and len(base) == 282
    base = {}
    rangs_proches = {}
    for longueur in (6, 8, 10, 12):
        for i in sorted(accessibles):
            if len(cycles[i]) == longueur:
                ajouter_colonne(cycles[i], arbre, base)
        rangs_proches[longueur] = len(base)
    assert len(accessibles) == 9955
    assert rangs_proches == {6: 394, 8: 429, 10: 429, 12: 432}
    print("Rangs entiers, plafonds 6, 8, 10, 12 :", rangs)
    print("Mouvements depuis P : 781, rang 282. Depuis P ou un voisin :", len(accessibles))
    print("Rangs entiers depuis P ou un voisin :", rangs_proches)


def trajectoire(cycles, masques, incidences, reference):
    """Les bits des masques repèrent les temps où chaque motif a été vu."""
    alea = Random(77)
    classes = [[i for i, c in enumerate(cycles) if len(c) == l] for l in (6, 8, 10, 12)]
    vus = [[0] * 16 for _ in incidences]
    etat = reference
    empreinte = sha256()
    pas = 0
    for instant in range(1500):
        for site, incidentes in enumerate(incidences):
            motif = sum(((etat >> e) & 1) << t for t, e in enumerate(incidentes))
            assert motif.bit_count() == 2
            vus[site][motif] |= 1 << instant
        if instant == 1499:
            break
        for _ in range(48):
            while True:
                i = alea.choice(alea.choice(classes))
                if direct(masques[i], etat):
                    etat ^= masques[i][0]
                    empreinte.update(i.to_bytes(2, "big"))
                    pas += 1
                    break
    assert pas == 71952
    print("Pas légaux rejoués :", pas, "SHA-256 des indices sur deux octets :", empreinte.hexdigest())
    return vus


def verifier_projections(vus, incidences, aretes):
    motifs = [tuple(m for m in range(16) if m.bit_count() == 2
                    and (s not in aretes[0] or m & 1)) for s in range(len(vus))]
    liaison = {tuple(sorted((a, b))): e for e, (a, b) in enumerate(aretes)}
    presents = impossibles = 0
    for a in range(len(vus)):
        for b in range(a):
            commun = liaison.get((b, a))
            for u in motifs[a]:
                for v in motifs[b]:
                    if commun is not None and ((u ^ v) >> (commun % 4)) & 1:
                        continue
                    if vus[a][u] & vus[b][v]:
                        presents += 1
                        continue
                    imposes = {0: 1}
                    for s, motif in ((a, u), (b, v)):
                        imposes.update((e, (motif >> t) & 1) for t, e in enumerate(incidences[s]))
                    # Certificat local d'incompatibilité pour chaque motif absent.
                    assert any(max(Counter(imposes[e] for e in incidentes if e in imposes).values(),
                                   default=0) > 2 for incidentes in incidences)
                    impossibles += 1
    assert (presents, impossibles) == (3320415, 54)
    print("Motifs de deux sites atteints :", presents, "autres exclus par quota :", impossibles)


def main():
    coords, aretes = reseau(6)
    voisins = [[] for _ in coords]
    incidences = [[] for _ in coords]
    for e, (a, b) in enumerate(aretes):
        incidences[a].append(e)
        incidences[b].append(e)
        if e:
            voisins[a].append((b, e))
            voisins[b].append((a, e))
    for incidentes in incidences:
        incidentes.sort(key=lambda e: e % 4)
        assert [e % 4 for e in incidentes] == list(range(4))
    cycles = list(cycles_caches(voisins))
    assert Counter(map(len, cycles)) == {6: 858, 8: 1284, 10: 10248, 12: 43467}
    masques = []
    par_arete = [[] for _ in aretes]
    for i, cycle in enumerate(cycles):
        verifier_support(cycle, aretes)
        premier = sum(1 << e for e in cycle[::2])
        second = sum(1 << e for e in cycle[1::2])
        masques.append((premier | second, premier, second))
        for e in cycle:
            par_arete[e].append(i)
    reference = sum(1 << e for e in range(len(aretes)) if e % 4 in (0, 1))
    verifier_rangs(cycles, par_arete, masques, reference, voisins, coords, aretes)
    vus = trajectoire(cycles, masques, incidences, reference)
    verifier_projections(vus, incidences, aretes)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Les contrôles demandent Python sans -O.")
    main()
