"""Reproduire, vérifier et mesurer le cycle 45, uniquement avec Python standard."""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from instances import brouiller, cube, cycle, dimacs, restreint
from solveur import chercher_modele, refuter
from verifier import cloture_ternaire, lire_dimacs, verifier_modele, verifier_preuve


ICI = Path(__file__).resolve().parent


def texte_json(objet):
    return json.dumps(objet, ensure_ascii=False, sort_keys=True, indent=2) + "\n"


def executer(ecrire=False):
    references = ICI / "temoins"
    if ecrire:
        references.mkdir(exist_ok=True)

    def reference(nom, contenu):
        chemin = references / nom
        if ecrire:
            chemin.write_text(contenu)
        elif chemin.read_text() != contenu:
            raise ValueError(f"L'archive diffère du banc : {nom}")
        return chemin

    resultats = {}
    f = brouiller(cube(), 45017)
    nf = f[1:]
    non_path = reference("non.cnf",dimacs(20,f))
    oui_path = reference("oui.cnf",dimacs(20,nf))
    reference("residu.cnf",dimacs(21,restreint()))
    n, non = lire_dimacs(non_path)
    _, oui = lire_dimacs(oui_path)
    assert non[1:] == oui and len(non) == 32
    cl = cloture_ternaire(non)
    cg = cloture_ternaire(restreint())
    assert cl["tailles_successives"] == [32,160,160] and not cl["vide"]
    assert cg["tailles_successives"] == [33,162,186,186] and not cg["vide"]
    resultats["fermetures"] = {"cube":cl, "residu":cg}
    modele, recherche = chercher_modele(n,oui)
    modelfile = reference("oui.modele.json",texte_json(modele))
    resultats["retrait"] = {"ligne_dimacs": 1, "clause_supprimee": list(f[0]),
                            "recherche": recherche,
                            "controle": verifier_modele(n,oui,json.loads(modelfile.read_text()))}
    for i in range(len(non)):
        essai = non[:i]+non[i+1:]
        m,_ = chercher_modele(n,essai)
        verifier_modele(n,essai,m)
    resultats["retraits_du_cube_verifies"] = len(non)

    def comparer(formule,k,prefixe=None):
        essais = {}
        for mode, cout in (("selective",2*k if k else 1),("systematique",34*k if k else 16)):
            preuve, traces = refuter(formule,mode)
            if prefixe:
                fichier = reference(f"{prefixe}.{mode}.json",texte_json(preuve))
                preuve = json.loads(fichier.read_text())
            controle = verifier_preuve(formule,preuve)
            assert controle["quartiques_cone"] == controle["quartiques_generees"] == cout
            assert controle["axiomes_cone"] == len(formule)
            essais[mode] = {"decouverte_et_construction":traces, "verification":controle}
        return essais

    resultats["cube"] = comparer(non,0,"non")
    # Ces compteurs utilisent seulement les données relues en DIMACS.
    resultats["cycles"] = {}
    with TemporaryDirectory() as tmp:
        for k in (3,4,8,16,32):
            mesures = []
            for s in (0,1,2):
                graine = 45000+k*100+s
                texte = dimacs(45*k,brouiller(cycle(k),graine))
                archivage = k==3 and s==0
                if archivage:
                    fichier = reference("cycle3.cnf",texte)
                else:
                    fichier = Path(tmp)/"entree.cnf"
                    fichier.write_text(texte)
                n,formule = lire_dimacs(fichier)
                if archivage:
                    oui_connecte = reference("cycle3-oui.cnf", dimacs(n, formule[1:]))
                    _, restantes = lire_dimacs(oui_connecte)
                    modele, recherche = chercher_modele(n, restantes)
                    modelfile = reference("cycle3-oui.modele.json", texte_json(modele))
                    resultats["retrait_cycle3"] = {
                        "indice_axiome": 1, "clause_supprimee": list(formule[0]),
                        "recherche": recherche,
                        "controle": verifier_modele(n, restantes, json.loads(modelfile.read_text())),
                    }
                mesures.append({"graine":graine,**comparer(formule,k,"cycle3" if archivage else None)})
            resultats["cycles"][str(k)] = mesures
    return resultats


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ecrire-temoins",action="store_true", help="régénérer les fichiers de référence")
    args = p.parse_args()
    if not __debug__:
        p.error("Conserver les assertions actives pour le contrôle des mesures.")
    print(texte_json(executer(args.ecrire_temoins)), end="")
