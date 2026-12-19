"""CYC-0015. Classes complètes, classes partielles et circuits de complétion."""

from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb

from certificats_gap_mcsp import Circuit, ET, OU, XOR, joindre, tables_interieures
from masses_profils_mixtes import deux_portes, profil

# Table binaire (a,b) ↦ a(1+b).
ET_NON = 4


def distances(effectifs: Counter, K: int) -> tuple[Fraction, Fraction]:
    total = sum(effectifs.values())
    marges = [sum(effectifs[z, y] for z in range(K)) for y in range(K)]
    d1 = sum(abs(K * effectifs[z, y] - marges[y]) for z, y in product(range(K), repeat=2))
    d2 = sum(abs(K * compte - total) for compte in marges)
    return Fraction(d1, 2 * K * total), Fraction(d2, 2 * K * total)


def etages(n: int, profondeur: int):
    """Énumère E_j avec j portes au plus. Un état conserve tous les fils disponibles."""
    masque = (1 << (1 << n)) - 1
    sources, _ = tables_interieures(n)

    @lru_cache(maxsize=None)
    def sorties(x: int, y: int) -> frozenset[int]:
        valeurs = {0}
        for terme in (masque, x, y, x & y):
            valeurs |= {v ^ terme for v in valeurs}
        return frozenset(valeurs)

    tables = sources.copy()
    etats = {()}
    for j in range(1, profondeur + 1):
        suivants = set()
        for precedents in etats:
            fils = sources.union(precedents)
            nouveaux = set()
            for x, y in combinations_with_replacement(sorted(fils), 2):
                nouveaux.update(sorties(x, y))
            tables.update(nouveaux)
            if j < profondeur:
                # Recalculer un fil déjà présent est inutile dans un DAG avec partage.
                for h in nouveaux - fils:
                    suivants.add(tuple(sorted((*precedents, h))))
        yield j, tables.copy()
        etats = suivants


def classes(n: int, m: int, tables: set[int]) -> None:
    k = (n - 2) // 2
    K = 1 << k
    corrections = {}
    for z, y in product(range(K), repeat=2):
        def valeur(x: int) -> int:
            bits = x >> 2
            lz = (bits & z).bit_count() % 2
            ly = (bits & y).bit_count() % 2
            return (x & 1) & (lz ^ ((x >> 1 & 1) & ly))
        corrections[z, y] = sum(valeur(x) << x for x in range(1 << n))
    blocs = defaultdict(set)
    for t in tables:
        p = profil(lambda x: t >> x & 1, k)
        blocs[t ^ corrections[p]].add(p)
    tous, reste = Counter(), Counter()
    taille = Counter(map(len, blocs.values()))
    for membres in blocs.values():
        tous.update(membres)
        if len(membres) < K * K:
            reste.update(membres)
    assert sum(tous.values()) == len(tables)
    pleins = taille[K * K]
    masse = Fraction(K * K * pleins, len(tables))
    d1, d2 = distances(tous, K)
    if reste:
        r1, r2 = distances(reste, K)
        assert (d1, d2) == ((1 - masse) * r1, (1 - masse) * r2)
    else:
        assert masse == 1 and d1 == d2 == 0
    print(f"n={n}, m={m}, |E|={len(tables)}, occupation={sorted(taille.items())}, "
          f"λ={masse}, TV₁={d1}, TV₂={d2}")


def correction(dag: Circuit, k: int, z: int, y: int) -> int:
    composantes = []
    for a, b in ((1, 0), (0, 1), (1, 1)):
        groupe = [i + 2 for i in range(k) if (z >> i & 1, y >> i & 1) == (a, b)]
        if groupe:
            fil = joindre(dag, XOR, groupe)
            if b:
                fil = dag.ajouter(ET_NON if a else ET, fil, 1)
            composantes.append(fil)
    if not composantes:
        return dag.entrees
    return dag.ajouter(ET, 0, joindre(dag, XOR, composantes))


def graphe(dag: Circuit, d: int, images: tuple[int, ...]) -> int:
    # Les champs a et b occupent les entrées après x₁,x₂. La banque lit b.
    bit = 2 + d
    banque = [dag.ajouter(ET_NON, dag.entrees + 1, bit), bit]
    for j in range(1, d):
        bit = 2 + d + j
        banque = ([dag.ajouter(ET_NON, p, bit) for p in banque]
                  + [dag.ajouter(ET, p, bit) for p in banque])
    fils = [banque[i] for i in images]
    for j in range(d):
        suivants = []
        for gauche, droite in zip(fils[::2], fils[1::2]):
            v0 = dag.ajouter(ET_NON, gauche, 2 + j)
            v1 = dag.ajouter(ET, droite, 2 + j)
            suivants.append(dag.ajouter(OU, v0, v1))
        fils = suivants
    return fils[0]


def verifier_graphes() -> None:
    for d in (1, 2, 4):
        M = 1 << d
        n = 52 if d == 4 else 2 + 2 * d
        k = (n - 2) // 2
        choix = product(range(M), repeat=M) if d <= 2 else [
            tuple(i ^ 1 for i in range(M)), (0,) * M, tuple(reversed(range(M)))]
        codes = set()
        for images in choix:
            dag = Circuit(n)
            fil = graphe(dag, d, images)
            assert len(dag.portes) == 5 * M - 6
            code = 0
            for a, b in product(range(M), repeat=2):
                x = (a << 2) | (b << (2 + d))
                resultat = dag.evaluer(x, fil)
                assert resultat == (images[a] == b)
                code |= resultat << (a * M + b)
            assert code not in codes
            codes.add(code)
            z, y = ((1 << k) - 1) // 3, ((1 << k) - 1) // 7
            sortie = dag.ajouter(XOR, fil, correction(dag, k, z, y))
            assert len(dag.portes) <= 5 * M + k - 3
            assert profil(lambda x: dag.evaluer(x, sortie), k) == (z, y)
        print(f"Banque d={d}, M={M}, applications vérifiées={len(codes)}, "
              f"coût du graphe={5*M-6}, budget avec correction ≤{5*M+k-3}.")


def verifier_52() -> None:
    n, k, m = 52, 25, 104
    z = sum(1 << i for i in range(k) if i % 3 != 1)
    y = sum(1 << i for i in range(k) if i % 3 != 0)
    dag = Circuit(n)
    fil = correction(dag, k, z, y)
    assert len(dag.portes) == 27
    paires = [(i, j) for i, j in combinations(range(n), 2) if not (i == 0 and 2 <= j < 2 + k)]
    assert len(paires) == 1301
    for i, j in paires[:38]:
        fil = dag.ajouter(XOR, fil, dag.ajouter(ET, i, j))
    fil = dag.ajouter(XOR, fil, n-1)
    op, a, b = dag.portes[-1]
    dag.portes[-1] = (15 ^ op, a, b)
    assert len(dag.portes) == m
    assert profil(lambda x: dag.evaluer(x, fil), k) == (z, y)
    minimum = 106 * sum(comb(len(paires), r) for r in range(39))
    print(f"n=52, m=104, exemple de {len(dag.portes)} portes, borne par fibre={minimum}.")
    print(f"Partie entière de log₂ de cette borne={minimum.bit_length()-1}.")


if __name__ == '__main__':
    for m, tables in etages(4, 4):
        classes(4, m, tables)
    sources, e1 = tables_interieures(6)
    classes(6, 1, e1)
    classes(6, 2, deux_portes(sources, e1, (1 << 64) - 1))
    verifier_graphes()
    verifier_52()
