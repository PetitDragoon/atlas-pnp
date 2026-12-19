"""Relecture du DIMACS historique et mesure du compilateur sur deux chaînes."""

from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / "CYC-0012"))
from campagne import emballer, portes_ou_et
from masquage import construire, feuilles, geometrie, localiser, sat, selectionner
from substitution import compiler_noeud as historique
from espaces import compiler_noeud


def lire_dimacs(fichier):
    clauses, tampon = [], []
    entete = None
    for ligne in fichier.read_text().splitlines():
        mots = ligne.split()
        if not mots or mots[0] == "c":
            continue
        if mots[0] == "p":
            assert mots[:2] == ["p", "cnf"] and entete is None
            entete = tuple(map(int, mots[2:]))
            continue
        for lit in map(int, mots):
            if lit:
                tampon.append(lit)
            else:
                clauses.append(tuple(tampon))
                tampon = []
    assert not tampon and entete is not None
    assert len(clauses) == entete[1] and all(0 < abs(l) <= entete[0] for c in clauses for l in c)
    return tuple(clauses)


def nand(n, renomme):
    chaine = construire(n)
    suivant = 2 * n + 1
    bloc, vrais = [], set((*chaine.x, chaine.a))
    precedent = chaine.x[0]
    for entree, sortie in zip(chaine.x[1:], chaine.privees):
        t, r, s = range(suivant, suivant + 3)
        suivant += 3
        for a, b, z in ((precedent, entree, t), (precedent, t, r),
                        (entree, t, s), (r, s, sortie)):
            bloc.extend(((a, z), (b, z), (-a, -b, -z)))
            if not (a in vrais and b in vrais):
                vrais.add(z)
        precedent = sortie
    bloc.append((chaine.a, -precedent))
    return emballer(bloc, (*chaine.x, chaine.a), vrais, renomme)


def mesurer(n, renomme, circuit):
    if circuit == "nand":
        clauses, bloc, bord, modele = nand(n, renomme)
    else:
        clauses, bloc, bord, modele = portes_ou_et(n, renomme)
    empreinte = None
    if circuit == "ou_et" and n == 3 and not renomme:
        fichier = ICI.parent / "CYC-0012" / "contre-exemple-3-donnees.cnf"
        originales = lire_dimacs(fichier)
        assert originales == clauses
        clauses = originales  # Le sélecteur et le moteur lisent ces occurrences du fichier.
        empreinte = sha256(fichier.read_bytes()).hexdigest()
    assert all(any((abs(lit) in modele) == (lit > 0) for lit in c) for c in clauses)
    plan = selectionner(clauses)
    geo = geometrie(clauses, plan)
    i = localiser(plan, bloc)
    assert feuilles(plan, i) == bloc and set(geo.variables(geo.bords[i])) == set(bord)
    avant = historique(clauses, plan, geo, i)
    assert avant.statut == "refus"
    res = compiler_noeud(clauses, plan, geo, i)
    attendu = {((tuple(sorted(bord[:-1])), 0),), (((bord[-1],), 1),)}
    assert res.statut == "affine" and not res.visibles and set(res.branches) == attendu
    assert res.stats["retenus"] == n - 1
    racine = compiler_noeud(clauses, plan, geo, plan.racine)
    assert racine.statut != "refus" and racine.accepte(set())
    controles = {}
    if n <= 8:
        for k in ((1, 2) if circuit == "ou_et" else (2, 3)):
            sortie = compiler_noeud(clauses, plan, geo, i, k=k)
            controles[k] = sortie.statut
            if sortie.statut != "refus":
                assert set(sortie.branches) == attendu
    cles = admis = 0
    if n <= 8:
        locales = [clauses[j] for j in sorted(bloc)]
        for bits in product((False, True), repeat=n + 1):
            modele_bord = dict(zip(bord, bits))
            valeur = sat(locales, modele_bord.copy())
            assert valeur == res.accepte({v for v in bord if modele_bord[v]})
            assert valeur == (bits[-1] or sum(bits[:-1]) % 2 == 0)
            cles += 1
            admis += valeur
    return dict(n=n, renomme=renomme, circuit=circuit, clauses=len(clauses), noeud=i,
                feuilles=len(bloc), bord=len(bord), avant=avant.statut, apres=res.statut,
                racine=racine.statut, controles_k=controles, cles=cles, admis=admis,
                source_sha256=empreinte, travail=res.stats)


if __name__ == "__main__":
    releves = [mesurer(n, r, c) for c in ("ou_et", "nand")
               for n in (3, 4, 5, 8, 16, 32) for r in (False, True)]
    print(json.dumps(releves, indent=2, ensure_ascii=False))
