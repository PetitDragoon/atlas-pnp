"""Rejouer les deux masques de CYC-0021 depuis le DIMACS historique."""

import argparse
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ICI = Path(__file__).resolve().parent
HISTORIQUE = ICI.parent / "CYC-0019"
sys.path.insert(0, str(HISTORIQUE))
from anneaux import dimacs, feuilles, geometrie, noms, sat, selectionner
from occurrences_binaires import anonymiser, diagnostiquer, lire_dimacs

SOURCE = HISTORIQUE / "tore-5x5.cnf"
H = set(range(11, 36))
PORTS = (1, 2, 3, 4)


def gadget(x, y, s, t):
    return ((x, y, s), (x, y, t), (x, -s, -t), (y, -s, -t))


def ternariser(clauses, s, t):
    """Partager s,t dans cette zone seulement, en conservant le premier exemplaire."""
    resultat, vues = [], set()
    for clause in clauses:
        variantes = gadget(*clause, s, t) if len(clause) == 2 else (clause,)
        for nouvelle in variantes:
            cle = frozenset(nouvelle)
            if cle not in vues:
                vues.add(cle)
                resultat.append(nouvelle)
    return resultat


def construire(source):
    assert len(source) == 899 and noms(source) == set(range(1, 68))
    bloc, dehors = source[:269], source[269:]
    assert noms(bloc) & noms(dehors) == set(PORTS)
    assert all(c > 0 for clause in dehors for c in clause)
    local = ternariser(bloc, 68, 69)
    exterieur = ternariser(dehors, 70, 71)
    ajout = [(-(11 + 5*x + y), 11 + 5*((x+1) % 5) + y)
             for x, y in product(range(5), repeat=2)]
    assert len(local) == 296 and len(exterieur) == 1296
    return {"ternaire": (local + exterieur, len(local)),
            "sature": (bloc + ajout + dehors, len(bloc) + len(ajout))}


def vrai(clause, vrais):
    return any((lit > 0) == (abs(lit) in vrais) for lit in clause)


def verifier_projection(source, variantes):
    # Pour tout (x,y), (0,0) est une section uniforme des valuations admises.
    instance = gadget(1, 2, 3, 4)
    for x, y in product((False, True), repeat=2):
        extensions = []
        for s, t in product((False, True), repeat=2):
            vrais = {v for v, bit in enumerate((x, y, s, t), 1) if bit}
            if all(vrai(c, vrais) for c in instance):
                extensions.append((s, t))
        assert bool(extensions) == ((False, False) in extensions) == (x or y)
    # En activant les dix premiers littéraux des arcs, H est libre dans la source.
    gardiens = {source[19 + 25*i][0] for i in range(10)}
    assert set(map(abs, gardiens)) == set(range(1, 11))
    vrais = {v for v in gardiens if v > 0} | set(range(36, 68)) | {11}
    assert all(vrai(c, vrais) for c in source)
    assert all(vrai(c, vrais) for c in variantes["ternaire"][0])
    manque = [c for c in variantes["sature"][0] if not vrai(c, vrais)]
    assert manque == [(-11, 16)]
    return dict(valuations_gadget=16, extension_uniforme=[0, 0],
                temoin_h_non_uniforme=sorted(vrais), clause_saturee_fausse=manque[0])


def noeud_exact(plan, bloc):
    """Compter les feuilles de chaque zone sans postuler que le bloc forme un nœud."""
    tailles = []
    for i, (gauche, droite) in enumerate(plan.noeuds):
        if gauche == -1:
            dedans, total = int(droite in bloc), 1
        else:
            a, b = tailles[gauche]
            c, d = tailles[droite]
            dedans, total = a + c, b + d
        tailles.append((dedans, total))
        if dedans == total == len(bloc):
            assert feuilles(plan, i) == bloc
            return i
    return None


def bilan_bloc(clauses, taille, image, ordre, domaine, retraits):
    indices = {i for i, j in enumerate(ordre) if j < taille}
    bloc = [c for i, c in enumerate(clauses) if i in indices]
    dehors = [c for i, c in enumerate(clauses) if i not in indices]
    residu = [c for i, c in enumerate(clauses) if i in indices and i not in retraits]
    residu_entier = [c for i, c in enumerate(clauses) if i not in retraits]
    ports = [image[v] for v in PORTS]
    bord = noms(bloc) & noms(dehors)
    assert bord == set(map(abs, ports)) and domaine.isdisjoint(bord)
    assert retraits <= indices
    plan = selectionner(clauses)
    indice = noeud_exact(plan, indices)
    assert indice is not None
    geo = geometrie(clauses, plan)
    assert set(geo.variables(geo.bords[indice])) == bord
    verites, globales = [], []
    for bits in product((False, True), repeat=4):
        valeurs = {abs(l): bit == (l > 0) for l, bit in zip(ports, bits)}
        attendu = bits[-1] or sum(bits[:3]) % 2 == 0
        assert sat(bloc, valeurs.copy()) == sat(residu, valeurs.copy()) == attendu
        attendu_global = attendu and sum(bits) >= 3
        assert sat(clauses, valeurs.copy()) == sat(residu_entier, valeurs.copy()) == attendu_global
        mot = "".join(str(int(bit)) for bit in bits)
        if attendu:
            verites.append(mot)
        if attendu_global:
            globales.append(mot)
    assert sat(clauses, {})
    assert sat(residu_entier, {})
    return dict(noeud=indice, methode_arbre=plan.methode, bord_brut=sorted(bord),
                ports_historiques_signes=ports, bloc=len(bloc), residu_bloc=len(residu),
                mots_locaux_admis=verites, mots_globaux_admis=globales,
                dpll_bloc=16, dpll_residu_bloc=16, dpll_entier_sur_bord=16,
                dpll_residu_entier_sur_bord=16, dpll_entier_et_residu_sans_bord=2,
                sat_entier=True, sat_residu_entier=True)


def verifier_indices(clauses, domaine, vrais):
    """Recompter chaque occurrence dans son ordre brut et valider ses propres littéraux."""
    assert vrais <= domaine
    signes = vrais | {-v for v in domaine - vrais}
    indices = set()
    for i, clause in enumerate(clauses):
        if any(abs(lit) in domaine for lit in clause):
            assert signes.intersection(clause)
            indices.add(i)
    return indices


def sha(fichier):
    return sha256(fichier.read_bytes()).hexdigest()


def evaluer(fichier, cas, taille, image, ordre):
    from incidence import chercher

    clauses = lire_dimacs(fichier)
    rang, dimension, candidats, certificats = chercher(clauses)
    ancien, _ = diagnostiquer(clauses)

    # Le corrigé est ouvert après les deux détecteurs, uniquement pour l'évaluation.
    domaine = {abs(image[v]) for v in H}
    seul_candidat, = candidats
    cert, = certificats
    assert set(seul_candidat) == set(cert.domaine) == domaine
    indices = verifier_indices(clauses, domaine, set(cert.vrais))
    assert set(cert.indices) == {i + 1 for i in indices}
    assert tuple(cert.clauses) == tuple(clauses[i] for i in sorted(indices))
    for bit in (False, True):
        vrais = {abs(image[v]) for v in H if (image[v] > 0) == bit}
        assert verifier_indices(clauses, domaine, vrais) == indices

    retraits = 250 if cas == "ternaire" else 275
    assert {ordre[i] for i in indices} == set(range(taille - retraits, taille))
    assert ancien["certificat"] is None
    if cas == "ternaire":
        assert len(ancien["domaine"]) == len(noms(clauses)) == 71 and ancien["binaires"] == 0
    else:
        assert ancien["domaine"] == [] and ancien["noms_en_binaire"] == 67
    return dict(sha256_dimacs=sha(fichier), clauses=len(clauses), noms=len(noms(clauses)),
                occurrences=sum(map(len, clauses)), anciennes_binaires=ancien["binaires"],
                ancien_noms_proposes=len(ancien["domaine"]), ancien_certificat=False,
                rang=rang, dimension=dimension, tailles_candidates=sorted(map(len, candidats)),
                tailles_certifiees=sorted(len(c.domaine) for c in certificats),
                domaine_trouve=sorted(cert.domaine), vrais_trouves=sorted(cert.vrais),
                certificats_constants_transportes=2, retraits_bruts=len(indices),
                intervalle_origine_retraits_base_un=[taille - retraits + 1, taille],
                residu_entier=len(clauses)-len(indices),
                **bilan_bloc(clauses, taille, image, ordre, domaine, indices))


def campagne(ecrire=False):
    source = lire_dimacs(SOURCE)
    variantes = construire(source)
    projection = verifier_projection(source, variantes)
    for bits in product((False, True), repeat=4):
        valeurs = dict(zip(PORTS, bits))
        attendu = bits[-1] or sum(bits[:3]) % 2 == 0
        assert sat(source[:269], valeurs.copy()) == attendu
        assert sat(source, valeurs.copy()) == (attendu and sum(bits) >= 3)
    resultat = dict(source=SOURCE.name, sha256_source=sha(SOURCE), preuve_projection=projection,
                    controles_source=dict(dpll_bloc=16, dpll_entier=16,
                                          mots_locaux_admis=12, mots_globaux_admis=4), releves=[])
    with TemporaryDirectory() as tmp:
        for cas, (originales, taille) in variantes.items():
            fichier_base = ICI / f"tore-{cas}.cnf"
            contenu = dimacs(originales)
            if ecrire:
                fichier_base.write_text(contenu, encoding="ascii")
            else:
                assert fichier_base.read_text(encoding="ascii") == contenu
            brutes = lire_dimacs(fichier_base)
            for graine in (None, 21, 1592):
                if graine is None:
                    fichier = fichier_base
                    image = {v: v for v in noms(brutes)}
                    ordre = list(range(len(brutes)))
                else:
                    fichier = Path(tmp) / fichier_base.name
                    image, ordre = anonymiser(brutes, graine, fichier)
                    assert {image[v] > 0 for v in H} == {False, True}
                mesure = evaluer(fichier, cas, taille, image, ordre)
                resultat["releves"].append(dict(masque=cas, graine=graine, **mesure))
    return resultat


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire", action="store_true", help="écrire les deux DIMACS et campagne.json")
    args = parser.parse_args()
    contenu = json.dumps(campagne(args.ecrire), indent=2, ensure_ascii=False) + "\n"
    if args.ecrire:
        (ICI / "campagne.json").write_text(contenu, encoding="utf-8")
    else:
        print(contenu, end="")
