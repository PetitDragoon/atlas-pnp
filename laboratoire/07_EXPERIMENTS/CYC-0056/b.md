# Exploration B · 28 novembre 2026

## Résultat

Sur la fibre étiquetée de période 4, **chaque état admet un mouvement et chaque mouvement appartient à un carré de commutation**. Ainsi toute composante contient au moins quatre états. La démonstration ci-dessous ne tranche pas la connexité de toute la fibre.

Le parcours en profondeur sur les extrémités du générateur produit 250 cycles simples cachés de longueur 6 et 653 de longueur 8. Il part du plus petit sommet du cycle et exige que son premier voisin soit inférieur au dernier. Ces deux choix donnent exactement un parcours de chaque support. L’arête révélée porte le numéro 1 dans DIMACS, soit l’indice Python 0. Aucun déplacement de l’observation ou des coordonnées n’est utilisé.

## Réduction certifiée par SAT

Pour chacune des quatre incidences d’un sommet, le littéral sortant vaut le bit de la liaison côté A et sa négation côté B. Sur chaque triplet d’incidences, une clause exige au moins un littéral vrai et une autre au moins un faux. Cela impose exactement deux sorties. Pour un parcours signé `C`, les deux clauses `C` et `-C` exigent au moins un littéral vrai et au moins un faux. Leur conjonction exclut précisément les deux orientations dirigées.

La première formule impose les quotas et le bit observé, puis exclut tous les cycles dirigés cachés. Elle est insatisfiable. Pour chacun des 903 supports `C`, une seconde formule impose les quotas et un sens dirigé de `C`, puis exclut tous les cycles dirigés cachés disjoints en arêtes de `C`. Les 903 formules sont insatisfiables. Le bit de la liaison observée est volontairement libre dans ces secondes formules. L’inversion simultanée de toutes les flèches y traite l’autre sens de `C`. L’insatisfiabilité vaut donc pour les deux sens du parcours et en particulier pour le bit observé égal à 1.

Dès que `C` peut agir sur un état `s`, il existe donc un `D` dirigé sans arête commune avec `C`. Le retournement de l’un conserve le sens de toutes les arêtes de l’autre, même si les cycles partagent un sommet. Les quatre états obtenus en retournant aucun cycle, `C`, `D` ou les deux sont distincts, compatibles et reliés en carré.

## Rejeu depuis la racine du projet

Le bloc ci-dessous régénère les 904 problèmes, demande le contrôle de preuve de CaDiCaL et vérifie le code de retour d’insatisfiabilité. L’expérience d’origine a utilisé CaDiCaL 2.1.2. La génération et le rejeu n’utilisent que des fichiers temporaires.

```python
from collections import Counter
from itertools import combinations
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

from experiences.reseau_glace import reseau

solver = Path(".outils/lean-4.24.0-darwin_aarch64/bin/cadical").resolve()
sites, edges = reseau(4)
adj = [[] for _ in sites]
for e, (a, b) in enumerate(edges, 1):
    adj[a].append((b, e))
    adj[b].append((a, -e))

cycles = []
def visit(vertices, path):
    for w, e in adj[vertices[-1]]:
        if abs(e) == 1:
            continue
        if w == vertices[0] and len(vertices) >= 3 and vertices[1] < vertices[-1]:
            cycles.append(tuple(path + [e]))
        elif len(vertices) < 8 and w > vertices[0] and w not in vertices:
            visit(vertices + [w], path + [e])

for v in range(len(sites)):
    visit([v], [])
assert Counter(map(len, cycles)) == {6: 250, 8: 653}

quotas = []
for neighbors in adj:
    for triple in combinations([e for _, e in neighbors], 3):
        quotas.extend([triple, tuple(-e for e in triple)])
forbidden = [(c, tuple(-e for e in c)) for c in cycles]
supports = [set(map(abs, c)) for c in cycles]

with TemporaryDirectory() as tmp:
    cnf = Path(tmp) / "probe.cnf"
    proof = Path(tmp) / "probe.lrat"
    def check(units, exclusions):
        clauses = quotas + [(e,) for e in units]
        for i in exclusions:
            clauses.extend(forbidden[i])
        with cnf.open("w") as handle:
            print("p cnf", len(edges), len(clauses), file=handle)
            for clause in clauses:
                print(*clause, 0, file=handle)
        result = run([solver, "-q", "--check", "--lrat", "--checkproof=2",
                      cnf, proof], capture_output=True, text=True)
        assert result.returncode == 20, (result.stdout, result.stderr)
    check([1], range(len(cycles)))
    for c, support in zip(cycles, supports):
        check(c, (i for i, other in enumerate(supports) if support.isdisjoint(other)))
print("904 formules insatisfiables")
```

## Limite et condition de réexamen

La génération du réseau entier des circulations ne suffit pas non plus à séparer les états. Sur le réseau privé de l’arête 0, un arbre couvrant laisse 128 cordes. La projection sur les cordes identifie les circulations entières au réseau entier à 128 coordonnées. Une élimination des 903 vecteurs signés, traités par longueur croissante et projetés sur les cordes, fournit 128 pivots égaux à 1 ou −1. Cela exclut un séparateur additif sur les bits, y compris à valeurs dans un groupe abélien fini. Cette élimination autorise les combinaisons entières intermédiaires sans imposer qu’une orientation y demeure valide.

Une composante constituée de plusieurs carrés, ou un invariant non additif, reste possible. Une preuve de séparation doit décrire une telle composante ou un invariant vérifié sur les transitions. Une preuve de connexité doit relier les carrés dans toute la fibre.

Pour rejouer le calcul du réseau entier, exécuter ce bloc à la suite du précédent. L’ordre des arêtes du générateur choisit l’arbre. Le pivot unitaire permet chaque substitution sans division entière non exacte.

```python
parent = list(range(len(sites)))
def root(v):
    while parent[v] != v:
        v = parent[v]
    return v

chords = set()
for edge, (a, b) in enumerate(edges, 1):
    if edge == 1:
        continue
    a, b = root(a), root(b)
    if a == b:
        chords.add(edge)
    else:
        parent[a] = b
assert len(chords) == 128

pivots = {}
for cycle in sorted(cycles, key=len):
    row = {abs(e): (1 if e > 0 else -1) for e in cycle if abs(e) in chords}
    for pivot, vector in pivots.items():
        coeff = row.get(pivot, 0)
        if coeff:
            for e, value in vector.items():
                row[e] = row.get(e, 0) - coeff * value
                if row[e] == 0:
                    del row[e]
    pivot = next((e for e in row if abs(row[e]) == 1), None)
    if pivot is not None:
        pivots[pivot] = {e: value * row[pivot] for e, value in row.items()}
assert len(pivots) == len(chords)
print("128 pivots entiers unitaires")
```
