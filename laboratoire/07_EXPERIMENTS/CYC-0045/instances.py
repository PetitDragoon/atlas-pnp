"""Générateurs et mélange. Aucune donnée de construction n'est transmise au solveur."""

from itertools import product
from random import Random


def scinder(parents, premier_pivot):
    clauses = []
    for pivot, (a, b, c, d) in enumerate(parents, premier_pivot):
        clauses.extend(((a,b,pivot), (c,d,-pivot)))
    return clauses


def cube():
    parents = [tuple(v*s for v,s in zip(range(1,5),sig))
               for sig in product((1,-1),repeat=4)]
    return scinder(parents, 5)


def restreint():
    clauses = cube()
    clauses[1] = (3, 21, -5)
    return [*clauses, (-21,4)]


def cycle(k):
    if k < 3:
        raise ValueError("Au moins trois arêtes requises")
    parents = []
    libre = k + 1
    for s in range(1,k+1):
        suivant = s%k + 1
        obligations = ((-s,suivant),(s,-suivant)) if s<k else ((s,suivant),(-s,-suivant))
        for p,q in obligations:
            a,b,c,d,y = range(libre,libre+5)
            libre += 5
            for sig in product((1,-1), repeat=4):
                if sig!=(1,1,1,1):
                    parents.append(tuple(v*h for v,h in zip((a,b,c,d),sig)))
            parents.extend(((a,b,c,y),(-y,d,p,q)))
    return scinder(parents,libre)


def brouiller(clauses, graine):
    rng = Random(graine)
    n = max(abs(l) for c in clauses for l in c)
    noms = list(range(1,n+1))
    rng.shuffle(noms)
    codage = [0]+[rng.choice((-1,1))*v for v in noms]
    sortie = []
    for clause in clauses:
        c = [codage[abs(l)]*(1 if l>0 else -1) for l in clause]
        rng.shuffle(c)
        sortie.append(tuple(c))
    rng.shuffle(sortie)
    return sortie


def dimacs(n, clauses):
    return f"p cnf {n} {len(clauses)}\n" + "".join(" ".join(map(str,c))+" 0\n" for c in clauses)
