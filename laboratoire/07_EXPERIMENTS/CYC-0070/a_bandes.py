"""Recherche et rejoue un chemin concret par changements d'une seule interface à la fois."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

DOSSIER = Path(__file__).resolve().parent
RACINE = DOSSIER.parents[2]
sys.path.insert(0, str(RACINE))
from experiences.reseau_glace import reseau

EMPREINTE = "0458128fb513d3770d4097b58b4295ba62895f3e50c970e2e2a3a0b02df105a9"


def verifier(condition: bool, erreur: str) -> None:
    if not condition:
        raise ValueError(erreur)


def masques(etat: int) -> list[int]:
    return [sum(((etat >> (64*k + 4*c + 3)) & 1) << c for c in range(16)) for k in range(4)]


def assembler(mots: list[str]) -> int:
    verifier(len(mots) == 4, "quatre mots de couche attendus")
    return sum(int(mot, 16) << (64*k) for k, mot in enumerate(mots))


def rejouer(sortie: str, bords: list[int], aretes: list[tuple[int, int]]) -> int:
    lignes = sortie.splitlines()
    debut = next(i for i, ligne in enumerate(lignes) if ligne.startswith("depart "))
    etat = assembler(lignes[debut].split()[1:])
    attendu = assembler(lignes[debut+1].split()[1:])
    cible = int(lignes[debut+2].split()[1])
    longueur = int(lignes[debut+3].split()[1])
    verifier(masques(etat) == bords and etat & 1, "lecture ou masques initiaux incorrects")
    sorties = Counter(a if etat >> e & 1 else b for e, (a, b) in enumerate(aretes))
    verifier(len(sorties) == 128 and all(v == 2 for v in sorties.values()), "quotas initiaux incorrects")
    cycles = lignes[debut+4:]
    verifier(len(cycles) == longueur, "nombre de cycles incorrect")
    for ligne in cycles:
        cycle = list(map(int, ligne.split()))
        verifier(3 <= len(cycle) <= 8 and len(set(cycle)) == len(cycle), "taille ou répétition de liaison")
        verifier(all(0 < e < len(aretes) for e in cycle), "liaison absente ou observée")
        arcs = [aretes[e] if etat >> e & 1 else aretes[e][::-1] for e in cycle]
        # L'ordre d'énumération du support peut prendre le sens opposé aux flèches.
        if arcs[0][1] != arcs[1][0]:
            arcs.reverse()
        verifier(len({a for a, _ in arcs}) == len(arcs), "sommet répété")
        verifier(all(b == arcs[(i+1) % len(arcs)][0] for i, (_, b) in enumerate(arcs)),
                 "cycle non dirigé ou non fermé dans l'état courant")
        for e in cycle:
            etat ^= 1 << e
    verifier(etat == attendu and etat & 1 and masques(etat) == [cible]*4, "arrivée hors ancre")
    return longueur


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    groupe = ap.add_mutually_exclusive_group()
    groupe.add_argument("--classe", type=int, nargs=8, metavar=("I0", "I1", "I2", "I3", "C0", "C1", "C2", "C3"),
                        help="quatre masques décimaux puis quatre indices de composantes horizontales")
    groupe.add_argument("--liste", type=Path, help="une classe par ligne, huit entiers décimaux")
    groupe.add_argument("--profil", type=int, nargs=4, default=[0, 1, 1, 4],
                        metavar=("J1", "J2", "C1", "C2"), help="tester tous les produits isolés de ce profil")
    ap.add_argument("--budget", type=int, default=150, help="sommets de bande examinés par objectif et par ordre")
    ap.add_argument("--detail", action="store_true", help="imprimer les chemins physiques complets")
    args = ap.parse_args()
    noyau = (DOSSIER.parent / "CYC-0056" / "colonnes.cpp").read_bytes()
    verifier(hashlib.sha256(noyau).hexdigest() == EMPREINTE, "version de CYC-0056 inattendue")
    avant, separateur, _ = noyau.partition(b"\nstruct Stack {")
    verifier(bool(separateur), "fin de noyau introuvable")
    _, aretes = reseau(4)
    entree = "".join(f"{a} {b}\n" for a, b in aretes)
    with tempfile.TemporaryDirectory() as repertoire:
        tmp = Path(repertoire)
        (tmp / "couches_cyc0056.hpp").write_bytes(avant)
        programme = tmp / "bandes"
        subprocess.run(["c++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic", "-I", tmp,
                        DOSSIER / "a_bandes.cpp", "-o", programme], check=True)
        if args.classe:
            classes = [args.classe]
        elif args.liste:
            classes = [list(map(int, ligne.split())) for ligne in args.liste.read_text().splitlines() if ligne.strip()]
        else:
            profil = subprocess.run([programme, "--isoles", *map(str, args.profil)], input=entree,
                                    text=True, capture_output=True, check=True)
            classes = [list(map(int, ligne.split()[1:])) for ligne in profil.stdout.splitlines()
                       if ligne.startswith("isole ")]
            print("Produits isolés sous les tours droits", len(classes))
        longueurs = Counter()
        effectif = 0
        verifier(len({tuple(ligne) for ligne in classes}) == len(classes), "classe en double")
        reste = []
        for ligne in classes:
            verifier(len(ligne) == 8, "huit entiers requis")
            recherche = subprocess.run([programme, *map(str, ligne), str(args.budget)], input=entree,
                                       text=True, capture_output=True)
            if recherche.returncode == 2:
                reste.append(ligne)
                print("ouvert", *ligne)
                continue
            recherche.check_returncode()
            longueur = rejouer(recherche.stdout, ligne[:4], aretes)
            taille = int(next(texte.split()[1] for texte in recherche.stdout.splitlines()
                              if texte.startswith("effectif ")))
            effectif += taille
            longueurs[longueur] += 1
            print("raccord", *ligne, longueur, taille)
            if args.detail:
                print(recherche.stdout, end="")
        print("Classes rattachées", sum(longueurs.values()), "sur", len(classes))
        print("Orientations dans les classes rattachées", effectif)
        print("Longueurs des témoins", sorted(longueurs.items()))
        if reste:
            raise SystemExit(2)


if __name__ == "__main__":
    main()
