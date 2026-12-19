# CYC-0009 · Contrôle du circuit de 16 portes et du coût du quotient

À trois variables, la réduction par fixation des pivots va de la table vers le quotient. La réciproque à budget identique admet un contre-exemple fini. Sans aucune porte, la sortie d’un test de table est une constante ou un bit de la table. Chaque tel bit est uniforme sous les deux lois, donc l’avantage maximal est nul. Sur le quotient, le bit de syndrome à l’adresse 3 vaut la parité du plan {0,1,2,3}. Sa probabilité de valoir 1, pour m=1, vaut 8/38, contre 1/2 sous la loi uniforme. Son avantage est 11/38 à zéro porte. Dans le modèle sans sources complémentées, ces comptes incluent toutes les sorties gratuites. Le témoin porte sur la réciproque pour tous budgets et toutes lois jouets.

Depuis la racine du projet, exécuter le bloc suivant. Les indices d’adresses 0,1,2,4 désignent l’origine et les trois vecteurs de base. Le contrôle compte les portes qui alimentent effectivement la sortie, compare le circuit du rédacteur au circuit à 17 portes de l’expérience gelée, puis recalcule l’événement d’excès positif en conservant tous les tirages masqués.

```sh
python3 -B - <<'PY'
from collections import Counter
from fractions import Fraction
from itertools import product
import sys

sys.path.insert(0, "laboratoire/07_EXPERIMENTS")
from certificats_gap_mcsp import Circuit, ET, OU, XOR, table_affine, tables_interieures
from distinction_gap_mcsp import tables_deux_portes
from quotient_tables_masquees import NOR, circuit_du_maximum, pivots_et_syndrome

dag = Circuit(8)
def xor(i, j):
    return dag.ajouter(XOR, i, j)

a, b, c, d = xor(0, 1), xor(2, 3), xor(4, 5), xor(6, 7)
q12, q13, j = xor(a, b), xor(a, c), xor(c, d)
cubique = xor(q12, j)
q23 = xor(xor(0, 2), xor(4, 6))
xy = dag.ajouter(ET, q12, q13)
x_ou_y = dag.ajouter(OU, q12, q13)
z = dag.ajouter(ET, x_ou_y, q23)
sortie = dag.ajouter(NOR, cubique, dag.ajouter(OU, xy, z))
utiles = {sortie}
for fil in reversed(range(10, 10 + len(dag.portes))):
    if fil in utiles:
        utiles.update(dag.portes[fil - 10][1:])
assert len(dag.portes) == sum(i >= 10 for i in utiles) == 16
assert sum(op == XOR for op, _, _ in dag.portes) == 11

autre, fil = circuit_du_maximum()
acceptes = {t for t in range(256) if dag.evaluer(t, sortie)}
assert acceptes == {t for t in range(256) if autre.evaluer(t, fil)}
sources, e1 = tables_interieures(3)
masques = [table_affine(d, l) for d, l in product(range(2), range(8))]
for m, base, attendu in [(1, e1, Fraction(3, 4)),
                        (2, tables_deux_portes(sources, e1), Fraction(13, 76))]:
    poids = Counter(f ^ h for f in base for h in masques)
    total = len(base) * 16
    assert acceptes == {t for t in range(256) if 256 * poids[t] > total}
    oui = sum(poids[t] for t in acceptes)
    avantage = Fraction(oui, total) - Fraction(len(acceptes), 256)
    assert avantage == attendu
    print(m, oui, total, len(acceptes), avantage)
    if m == 1:
        assert all(sum(w for t, w in poids.items() if t >> x & 1) == total // 2
                   for x in range(8))
        favorables = sum(w for t, w in poids.items() if pivots_et_syndrome(t)[1] & 1)
        assert Fraction(favorables, total) == Fraction(8, 38)
        assert sum(pivots_et_syndrome(t)[1] & 1 for t in range(256)) == 128
        print("syndrome à zéro porte", Fraction(1, 2) - Fraction(favorables, total))
PY
```

Sortie attendue (m, nombre de tirages acceptés, nombre total de tirages, tables uniformes acceptées sur 256, avantage).

```text
1 608 608 64 3/4
syndrome à zéro porte 11/38
2 1024 2432 64 13/76
```

## Un contre-exemple à une longueur admissible

Le contradicteur choisit c=1, β=1/4 et n=44. Alors b=2048, a=46 et m=1. Pour compter E₁ sans matérialiser une table de 2⁴⁴ bits, le contrôle énumère chaque porte binaire sur chaque paire ordonnée de sources. Il identifie les fonctions par leur forme algébrique normale unique et évalue les monômes sur les huit adresses du cube de base. Tout masque affine contribue une parité nulle sur ce cube et sur le plan de ses quatre premières adresses. Sous U, chacune des deux parités vaut 1 avec probabilité 1/2.

```sh
python3 -B - <<'PY'
from fractions import Fraction
from itertools import product
from math import comb

n = 44
b = 2 ** (n // 4)
a = b // n
assert (a, b, a - n - 1) == (46, 2048, 1)
# Un monôme est le masque des indices de ses variables. 0 représente le monôme 1.
un = frozenset([0])
sources = [frozenset(), un] + [frozenset([1 << i]) for i in range(n)]
fonctions = set(sources)
for g, h in product(sources, repeat=2):
    gh = frozenset(x | y for x in g for y in h)
    for coeffs in product(range(2), repeat=4):
        polynome = frozenset()
        for present, terme in zip(coeffs, (un, g, h, gh)):
            if present:
                polynome ^= terme
        fonctions.add(polynome)

def parite(polynome, adresses):
    return sum((x & monome) == monome for x in adresses for monome in polynome) % 2

assert len(fonctions) == 2 * (1 + n + comb(n, 2)) + 8 * comb(n, 2) == 9550
for dimension, attendu in [(2, 8), (3, 0)]:
    adresses = range(1 << dimension)
    impairs = sum(parite(f, adresses) for f in fonctions)
    assert impairs == attendu
    # Les restrictions des masques parcourent tous les masques affines du petit cube.
    for d, pente in product(range(2), adresses):
        assert sum(d ^ ((pente & x).bit_count() % 2) for x in adresses) % 2 == 0
    print(len(adresses) - 1, impairs, len(fonctions),
          Fraction(1, 2) - Fraction(impairs, len(fonctions)))
PY
```

Sortie attendue (portes XOR, fonctions donnant une parité impaire, fonctions distinctes, avantage).

```text
3 8 9550 4767/9550
7 0 9550 1/2
```

Chaque fonction compte une fois avant masquage. Les masques gardent ces deux parités, donc le nombre exact de tirages impairs égale le nombre de fonctions impaires multiplié par 2⁴⁵. Au budget zéro, la parité du plan est un fil de syndrome et atteint 4767/9550, tandis que tout fil de table a un avantage nul. Les tests de parité rejettent la table nulle, qui appartient à Eₐ. Ils distinguent les distributions à cette longueur et échouent comme séparateurs corrects de la promesse. Le lemme demande des longueurs favorables arbitrairement grandes pour chaque couple fixé. [Critique et preuve du dénombrement](../../05_PROOFS/CRITICISM/CYC-0009.md)
