"""Rejeu des DIMACS historiques et recherche d’une clause binaire redondante."""
from collections import defaultdict, deque
from itertools import product
import json
from pathlib import Path
import sys

from reduction import reduire

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0014"))
from chaine import feuilles, geometrie, lire_dimacs, localiser, sat, selectionner
from espaces import compiler


def chemin_binaire(clauses, position):
    """Justifier C=(a ou b) par un chemin de non-b vers a dans F privée de C."""
    a, b = clauses[position]
    arcs = defaultdict(list)
    for i, clause in enumerate(clauses):
        if i == position or len(clause) != 2:
            continue
        p, q = clause
        arcs[-p].append((q, i))
        arcs[-q].append((p, i))
    parents = {-b: None}
    file = deque([-b])
    while file and a not in parents:
        v = file.popleft()
        for w, i in arcs[v]:
            if w not in parents:
                parents[w] = (v, i)
                file.append(w)
    if a not in parents:
        return None
    sommets, etapes = [a], []
    while parents[sommets[-1]] is not None:
        precedent, i = parents[sommets[-1]]
        etapes.append(i)
        sommets.append(precedent)
    return sommets[::-1], etapes[::-1]


def retirer_une_binaire(clauses, bord):
    """Essayer séparément chaque retrait certifié depuis la même formule."""
    retires = []
    for i, c in enumerate(clauses):
        if len(c) != 2:
            continue
        preuve = chemin_binaire(clauses, i)
        if preuve is None:
            continue
        chemin, etapes = preuve
        assert i not in etapes
        assert all(set(clauses[j]) == {-p, q} for p, q, j in zip(chemin, chemin[1:], etapes))
        resultat = compiler(clauses[:i] + clauses[i+1:], bord)
        retires.append(dict(indice_local=i + 1, clause=c, chemin=chemin,
                            clauses_preuve=[j + 1 for j in etapes], statut=resultat.statut))
        if resultat.statut != "refus":
            return resultat, retires
    return None, retires


def decrire(sortie, bord, cibles):
    if sortie.statut != "refus":
        for mot, attendu in cibles.items():
            assert sortie.accepte({v for v, b in zip(bord, mot) if b}) == attendu
    return dict(statut=sortie.statut, branches=sortie.branches, etages=sortie.stats["retenus"])


def essai(clauses, indices, nom, binaire=False):
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    bloc = localiser(plan, indices)
    assert feuilles(plan, bloc) == indices
    ligne = dict(cas=nom, total=len(clauses))
    for lieu, noeud in (("bloc", bloc), ("racine", plan.racine)):
        brut = [clauses[i] for i in sorted(feuilles(plan, noeud))]
        bord = sorted(geo.variables(geo.bords[noeud]))
        assert bord == ([1, 2, 3, 4] if lieu == "bloc" else [])
        cibles = {mot: sat(brut, dict(zip(bord, mot))) for mot in product((0, 1), repeat=len(bord))}
        if bord:
            assert all(bool(m[-1] or sum(m[:-1]) % 2 == 0) == s for m, s in cibles.items())
        else:
            assert cibles[()]
        vue = dict(noeud=noeud, clauses=len(brut), bord=bord, admis=sum(cibles.values()),
                   initial=decrire(compiler(brut, bord), bord, cibles))
        for etendu in (False, True):
            residu, certs = reduire(brut, bord, elargi=etendu)
            resultat = decrire(compiler(residu, bord), bord, cibles)
            resultat["reste"] = len(residu)
            resultat["certificats"] = [dict(domaine=c.domaine, vrais=sorted(c.vrais),
                                             retires=len(c.clauses), methode=c.methode) for c in certs]
            vue["elargi" if etendu else "paires"] = resultat
        if binaire:
            sortie, essais = retirer_une_binaire(brut, bord)
            assert sortie is not None
            vue["retrait_binaire_separe"] = dict(essais=essais, resultat=decrire(sortie, bord, cibles))
        ligne[lieu] = vue
    return ligne


def campagne():
    h = ICI.parent / "CYC-0012" / "contre-exemple-3-donnees.cnf"
    original = tuple(lire_dimacs(h))
    assert len(original) == 74
    indices = frozenset(range(19))
    resultats = [essai(original, indices, "historique")]
    for lit in (-8, -10):
        resultats.append(essai((*original, (7, lit)), indices | {74}, f"ajout_7_{lit}", lit == -10))
    f = tuple(lire_dimacs(ICI.parent / "CYC-0014" / "adversaire-3-donnees.cnf"))
    assert len(f) == 117
    resultats.append(essai(f, frozenset(range(39)), "historique_117"))
    for r, attendu in zip(resultats, ("affine", "affine", "refus", "affine")):
        for mode in ("paires", "elargi"):
            assert r["bloc"][mode]["statut"] == attendu
        assert r["bloc"]["admis"] == 12
    assert resultats[-1]["bloc"]["paires"]["reste"] == 19
    return resultats


if __name__ == "__main__":
    print(json.dumps(campagne(), ensure_ascii=False, indent=2))
