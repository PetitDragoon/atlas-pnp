"""Sous-configurations du cas nº 16 : pour chaque ensemble L de mots de A utilisés comme colonnes,
les cinq lignes sont des réunions de classes S_a (a dans L). La configuration est triviale si une
ligne vaut tout (f = 1) ou si deux lignes sont complémentaires (pliage). Affiche les non triviales,
réduites (lignes répétées fusionnées)."""
import itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K
NOMS = ["a1", "a2", "a3", "a4", "a5", "a6"]
for t in range(2, 7):
    for L in itertools.combinations(range(6), t):
        lignes = set()
        for j in range(5):
            lignes.add(frozenset(a for a in L if K.LETTRE[a][j]))
        tout = frozenset(L)
        if tout in lignes:
            continue
        if any((tout - r) in lignes for r in lignes):
            continue
        lignes.discard(frozenset())
        txt = " ; ".join("f(" + "∪".join("S" + NOMS[a][1] for a in sorted(r)) + ")=0" for r in sorted(lignes, key=lambda r: (len(r), sorted(r))))
        print(f"{'{'+','.join(NOMS[a] for a in L)+'}'} : mauvais ssi {txt}")
