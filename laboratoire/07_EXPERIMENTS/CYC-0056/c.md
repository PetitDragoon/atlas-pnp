# Rapport C sous scellé — fibre de période 4

La connexité de la fibre entière reste indécise dans cette exploration. Deux restrictions sur un éventuel certificat NON sont démontrées. Chaque état admet un mouvement. De plus, tout polynôme de degré au plus deux sur les bits, à coefficients dans le corps à deux éléments et invariant sous les mouvements, prend la même valeur sur toute la fibre. Une composante séparée pourrait contenir de nombreux états.

## Absence d’état isolé

Les indices du script commencent à 1. Sa variable 1 représente donc la liaison étiquetée 0 de l’énoncé. Un littéral positif désigne le sens A vers B. On génère les cycles par parcours simple jusqu’à huit arêtes, en ignorant entièrement la liaison fixée. On part du site de plus petit indice sur le cycle et on garde un seul des deux sens par comparaison du premier littéral au signe opposé du dernier. On trouve 250 hexagones et 653 octogones.

La formule impose le bit observé et, pour chaque site de degré quatre, interdit toute triple sortie et toute triple entrée. Pour chaque cycle caché, deux clauses en interdisent les deux orientations dirigées. Un modèle serait exactement un état isolé. CaDiCaL fourni avec Lean répond `s UNSATISFIABLE` avec vérification interne de la preuve activée.

## Invariants de degré au plus deux

Sur chaque site, exactement deux des quatre bits A vers B valent 1. En particulier, leur somme vaut zéro modulo deux. Une fois le bit observé fixé, le graphe caché connexe possède 255 arêtes et 128 sommets. L’élimination sur un arbre couvrant fournit 128 coordonnées binaires libres pour le système de parité. Le mot « libres » porte ici sur les équations de parité. Les états de la fibre satisfont aussi les égalités entières.

En coordonnées libres, un polynôme booléen multilinéaire de degré au plus deux possède 8 256 coefficients hors terme constant. Chaque mouvement vérifié entre deux états légaux impose une équation homogène sur ces coefficients par égalité des deux évaluations. L’élimination binaire sur les mouvements produits par le vérificateur atteint le rang 8 129. Ces mouvements suffisent pour borner par 127 la dimension de l’espace des coefficients invariants. Leur sélection déterministe sert à produire des lignes de matrice. La borne découle du rang effectivement atteint et ne suppose aucune représentativité de la sélection.

Pour chaque site, la somme des six produits des bits pris deux à deux vaut exactement 1 sur toute la fibre. On substitue les formes affines fournies par l’arbre dans ces 128 expressions. Leurs vecteurs de coefficients hors terme constant ont rang 127. Ils engendrent donc tout l’espace encore possible des invariants quadratiques, et chaque combinaison est constante sur la fibre. Comme la substitution d’une forme affine ne relève pas le degré, cette conclusion s’applique également aux polynômes écrits dans les 256 bits initiaux.

## Rejeu

Enregistrer le bloc Python dans `/tmp/cyc56c.py`. Depuis la racine PNP, la commande `PYTHONPATH=. python3 -B /tmp/cyc56c.py` affiche `degré 2 8129 127 8256`. Pour le premier résultat, exécuter les deux commandes suivantes. Le statut de processus 20 signifie que la formule est insatisfiable.

```sh
PYTHONPATH=. python3 -B /tmp/cyc56c.py cnf > /tmp/cyc56c.cnf
.outils/lean-4.24.0-darwin_aarch64/bin/cadical -q --check --checkproof=3 /tmp/cyc56c.cnf /tmp/cyc56c.drat
```

Le vérificateur retire les arêtes du cycle à inverser. Le reste possède des degrés pairs. Des parcours eulériens orientent les arêtes restantes et on retourne, au besoin, celui de la composante contenant la liaison observée. Chaque orientation de départ est contrôlée. L’inversion de son cycle dirigé conserve les degrés et l’observation.

```python
from itertools import combinations
from random import Random
from sys import argv

from experiences.reseau_glace import reseau

sites, edges = reseau(4)
adj = [[] for _ in sites]
for e, (a, b) in enumerate(edges, 1):
    adj[a].append((b, e))
    adj[b].append((a, -e))


def loops(a, v, seen, path):
    for w, e in adj[v]:
        if abs(e) == 1:
            continue
        if w == a and len(path) >= 3 and path[0] < -e:
            yield path + [e]
        elif w > a and w not in seen and len(path) < 7:
            yield from loops(a, w, seen | {w}, path + [e])


cycles = [c for a in range(128) for c in loops(a, a, {a}, [])]
assert [sum(len(c) == k for c in cycles) for k in (6, 8)] == [250, 653]
if argv[1:] == ["cnf"]:
    clauses = [[1]]
    for neighbors in adj:
        for t in combinations([e for _, e in neighbors], 3):
            clauses.extend([t, [-e for e in t]])
    for c in cycles:
        clauses.extend([c, [-e for e in c]])
    print("p cnf", 256, len(clauses))
    for c in clauses:
        print(*c, 0)
    raise SystemExit

parent = list(range(128))
def root(v):
    while v != parent[v]:
        v = parent[v]
    return v

free = []
for e, (a, b) in enumerate(edges[1:], 2):
    u, v = root(a), root(b)
    if u == v:
        free.append(e)
    else:
        parent[u] = v
n = len(free)
assert n == 128
basis = {e: 1 << i for i, e in enumerate(free)}
forms = {1: 1 << n, **basis}
while len(forms) != 256:
    for neighbors in adj:
        known = 0
        missing = []
        for _, e in neighbors:
            e = abs(e)
            if e in forms:
                known ^= forms[e]
            else:
                missing.append(e)
        if len(missing) == 1:
            forms[missing[0]] = known

offset = [i * (i + 1) // 2 for i in range(n)]
def indices(x):
    while x:
        bit = x & -x
        yield bit.bit_length() - 1
        x ^= bit

def evaluation(x):
    return sum(((x & ((1 << i) - 1)) | (1 << i)) << offset[i]
               for i in indices(x))

def product(u, v):
    mask = (1 << n) - 1
    a, b = u & mask, v & mask
    linear = (a & b) ^ (b if u >> n else 0) ^ (a if v >> n else 0)
    q = sum(1 << (offset[i] + i) for i in indices(linear))
    for x, y in [(a, b), (b, a)]:
        for i in indices(x):
            q ^= (y & ((1 << i) - 1)) << offset[i]
    return q

def insert(rows, q):
    while q:
        k = q.bit_length()
        if k not in rows:
            rows[k] = q
            return
        q ^= rows[k]

local = {}
for neighbors in adj:
    q = 0
    for (_, e), (_, f) in combinations(neighbors, 2):
        q ^= product(forms[abs(e)], forms[abs(f)])
    insert(local, q)
assert len(local) == 127

rng = Random(56)
def completion(c):
    used = {abs(e) for e in c}
    lists = [[(w, e) for w, e in ns if abs(e) not in used] for ns in adj]
    for ns in lists:
        rng.shuffle(ns)
    positive = {e for e in c if e > 0}
    for v in range(128):
        stack = [v]
        tour = []
        while stack:
            a = stack[-1]
            if lists[a]:
                b, e = lists[a].pop()
                if abs(e) not in used:
                    used.add(abs(e))
                    tour.append(e)
                    stack.append(b)
            else:
                stack.pop()
        if -1 in tour:
            tour = [-e for e in tour]
        positive.update(e for e in tour if e > 0)
    assert 1 in positive
    assert all(sum(abs(e) in positive for _, e in ns) == 2 for ns in adj)
    return sum(basis.get(e, 0) for e in positive)

tested = {}
for c in cycles:
    change = sum(basis.get(abs(e), 0) for e in c)
    for _ in range(24):
        x = completion(c)
        insert(tested, evaluation(x) ^ evaluation(x ^ change))
    if len(tested) + len(local) == n * (n + 1) // 2:
        break
print("degré 2", len(tested), len(local), n * (n + 1) // 2)
assert len(tested) == 8129
```
