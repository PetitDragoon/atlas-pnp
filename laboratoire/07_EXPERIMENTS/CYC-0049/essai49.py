"""Rejouer les résolutions depuis DIMACS et les coûts de CYC-0049."""

import argparse
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

from instances49 import dimacs, instance, melanger
from partage import lire_dimacs, refuter
from verifier import verifier_preuve

ICI = Path(__file__).resolve().parent


def partitions(n):
    """Un représentant par partition ensembliste sur n positions (ordre de première apparition)."""
    def prolonger(prefixe, maximum):
        if len(prefixe) == n:
            yield prefixe
        else:
            for x in range(maximum + 2):
                yield from prolonger([*prefixe, x], max(maximum, x))

    yield from prolonger([0], 0)


def essai(k, partition, graine, dossier, pivot_seul=False, archiver=None):
    n, axiomes = instance(k, partition, pivot_seul)
    texte = dimacs(n, melanger(n, axiomes, graine))
    entree = dossier / "entree.cnf"
    entree.write_text(texte)
    n_lu, clauses = lire_dimacs(entree)
    preuve, mesures = refuter(clauses)
    controle = verifier_preuve(clauses, preuve)
    g = len(set(partition))
    m, r = 30 * g + 8 * k, 40 * g + 16 * k - 1
    assert n_lu == (43 * k + 1 if pivot_seul else 19 * g + 7 * k)
    assert len(clauses) == m == controle["axiomes_cone"]
    assert controle["quartiques_cone"] == controle["quartiques_generees"] == g
    assert controle["etapes_cone"] == controle["etapes_generees"] == r
    assert mesures["resolutions_tentees"] == r == mesures["resolutions_stockees"]
    assert mesures["occurrences_indexees"] == 3 * m
    if archiver is not None:
        nom, ecrire = archiver
        fichiers = {nom + ".cnf": texte, nom + ".preuve.json": json.dumps(preuve) + "\n"}
        for nom_fichier, contenu in fichiers.items():
            chemin = ICI / "temoins" / nom_fichier
            if ecrire:
                chemin.write_text(contenu)
            elif chemin.read_text() != contenu:
                raise ValueError(f"Le témoin diffère de sa reproduction : {nom_fichier}")
    return dict(k=k, groupes=g, graine=graine, pivot_seul=pivot_seul, variables=n_lu,
                construction=mesures, controle=controle)


def banc(ecrire):
    if ecrire:
        (ICI / "temoins").mkdir(exist_ok=True)
    mesures = []
    with TemporaryDirectory() as nom:
        dossier = Path(nom)
        for i, p in enumerate(partitions(6)):
            essai(3, p, 490000 + i, dossier)
        for k in (3, 5, 12, 32):
            for g in dict.fromkeys((1, 2, k, 2*k)):
                for s in (0, 1, 2):
                    graine = 490000 + k * 100 + 3 * g + s
                    p = list(range(g)) + Random(graine).choices(range(g), k=2*k-g)
                    Random(graine + 1).shuffle(p)
                    sauvegarde = (f"cycle{k}-g{g}", ecrire) if k == 3 and g in (1,2) and s == 0 else None
                    mesures.append(essai(k, p, graine, dossier, archiver=sauvegarde))
            for s in (0, 1, 2):
                sauvegarde = ("cycle3-pivot", ecrire) if k == 3 and s == 0 else None
                mesures.append(essai(k, list(range(2*k)), 495000 + k * 10 + s, dossier, True, sauvegarde))
    return {"partitions_k3_toutes_verifiees": i+1, "presentations_mesurees": mesures}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ecrire-temoins", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Conserver les assertions actives.")
    print(json.dumps(banc(args.ecrire_temoins), ensure_ascii=False, indent=2))
