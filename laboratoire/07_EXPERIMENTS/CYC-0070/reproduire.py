"""Reconstruit les 720 quotients, cherche les sorties puis contrôle les chemins étiquetés."""

import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import subprocess
import tempfile

from verifier_detours import DOSSIER, reseau, verifier

PAIRES = sorted(combinations(range(16), 2), key=lambda p: (p[0] == 0, p))
JONCTIONS = [j for j in range(16) if j.bit_count() == 2]
CHAMPS = ("masques_realisables", "composantes_initiales", "classes_initiales", "orientations",
          "composantes_sans_ancre", "classes_sans_ancre", "orientations_sans_ancre")
EMPREINTE = "0458128fb513d3770d4097b58b4295ba62895f3e50c970e2e2a3a0b02df105a9"


def compiler(temp):
    source = (DOSSIER.parent / "CYC-0056/colonnes.cpp").read_bytes()
    if sha256(source).hexdigest() != EMPREINTE:
        raise ValueError("Version inattendue des routines de couches")
    noyau, separateur, _ = source.partition(b"\nstruct Stack {")
    assert separateur
    (temp / "couches.hpp").write_bytes(noyau)
    for nom in ("profils", "detours"):
        subprocess.run(["c++", "-O3", "-std=c++17", "-Wall", "-Wextra", "-pedantic", "-I", str(temp),
                        str(DOSSIER / (nom + ".cpp")), "-o", str(temp / nom)], check=True)


def donnees_graphe():
    return "".join(f"{a} {b}\n" for a,b in reseau(4)[1]).encode()


def sorties_et_profils(fichiers, temp, graphe):
    par_profil = {}
    residus = []
    with (temp / "inventaire.txt").open("w") as archive:
        for paire, chemin in zip(PAIRES, fichiers, strict=True):
            for ligne in chemin.read_text().splitlines():
                nom, *valeurs = ligne.split()
                if nom == "Cycles":
                    continue
                a, b, j, fixe, *suite = map(int, valeurs)
                assert (a,b) == paire and j in JONCTIONS
                archive.write(ligne + "\n")
                if nom == "reste":
                    m, racine, *mots = suite
                    assert len(mots) == 4
                    residus.append(dict(colonnes=[a,b], jonctions_bits=j, bits_fixes=fixe,
                                        masque_initial=m, racine=racine,
                                        horizontales_hex=[f"{w:016x}" for w in mots]))
                else:
                    assert nom == "secteur" and len(suite) == len(CHAMPS)
                    secteurs = par_profil.setdefault((a,b,j),{})
                    assert fixe not in secteurs
                    secteurs[fixe] = dict(zip(CHAMPS, suite, strict=True), bits_fixes=fixe)
    inventaire = []
    for a,b in PAIRES:
        fixes = {1 << a, 1 << b} if a == 0 else {1 << a, 1 << b, (1 << a)|1, (1 << b)|1}
        for j in JONCTIONS:
            secteurs = par_profil[(a,b,j)]
            assert set(secteurs) == fixes
            inventaire.append(dict(colonnes=[a,b], jonctions_bits=j,
                                   secteurs=[secteurs[f] for f in sorted(secteurs)]))
    assert len(par_profil) == len(inventaire) == 720

    sortie = subprocess.run([str(temp/"detours"), str(temp/"inventaire.txt"), "3"],
                            input=graphe, stdout=subprocess.PIPE, check=True).stdout.decode()
    lignes = sortie.splitlines()[1:]
    assert len(lignes) == len(residus)
    for i, (ligne, residu) in enumerate(zip(lignes, residus, strict=True)):
        etat, numero, *cycles = ligne.split()
        if etat != "sortie":
            raise ValueError(f"Classe {numero} sans sortie certifiée")
        assert int(numero) == i
        residu["cycles"] = [list(map(int, s.split(","))) for s in cycles]
    return inventaire, residus


def ecrire_jsonl(chemin, lignes):
    with chemin.open("w") as f:
        for ligne in lignes:
            f.write(json.dumps(ligne, ensure_ascii=False, separators=(",", ":")) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emplois", type=int, default=4)
    parser.add_argument("--sortie", type=Path, required=True)
    args = parser.parse_args()
    if args.emplois < 1:
        parser.error("Nombre d’emplois positif requis")
    graphe = donnees_graphe()
    with tempfile.TemporaryDirectory() as dossier:
        temp = Path(dossier)
        compiler(temp)
        def quotient(paire):
            a,b = paire
            chemin = temp/f"{a:02d}-{b:02d}.txt"
            with chemin.open("wb") as flux:
                subprocess.run([str(temp/"profils"), str(a), str(b)], input=graphe, stdout=flux, check=True)
            return chemin
        with ThreadPoolExecutor(args.emplois) as pool:
            fichiers = list(pool.map(quotient, PAIRES))
        profils, residus = sorties_et_profils(fichiers, temp, graphe)
        bilan = verifier(profils, residus)
        args.sortie.mkdir(parents=True, exist_ok=True)
        ecrire_jsonl(args.sortie/"CYC-0070-profils.jsonl", profils)
        ecrire_jsonl(args.sortie/"CYC-0070-detours.jsonl", residus)
        print(json.dumps(bilan, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
