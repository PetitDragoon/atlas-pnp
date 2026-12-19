"""Comparer la récurrence Python au mot de sortie exact de la spécification Lean gelée."""

import hashlib
from pathlib import Path
from random import Random
import subprocess
import sys
from tempfile import TemporaryDirectory
from textwrap import indent


ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[2]
sys.path.insert(0, str(RACINE / "laboratoire/07_EXPERIMENTS/CYC-0002"))
from recollement import compter, gauss, restriction


def bits(valeur, n):
    return tuple(bool(valeur >> i & 1) for i in range(n))


def minimum_lex(n, equations):
    """Plus petit x, la coordonnée d'indice zéro étant examinée en premier."""
    contraintes = list(equations)
    solution = 0
    for i in range(n):
        impose_zero = (1 << i, 0)
        bit = int(gauss(n, [*contraintes, impose_zero]) is None)
        contraintes.append((1 << i, bit))
        solution |= bit << i
    return solution


def sortie(n, equations, clauses, arbre, chemins):
    compte, p, racine = compter(n, equations, clauses, arbre)
    mot = list(bits(compte, n + 1))
    if racine is None:
        return 0, mot
    origine = minimum_lex(n, equations)
    decalage = sum(((origine >> i) & 1) << j for j, i in enumerate(p.libres))
    noyau = [(a, 0) for a, _ in equations]
    largeur = 0
    prefixes = dict.fromkeys(c[:i] for c in chemins for i in range(len(c) + 1))
    for prefixe in prefixes:
        noeud = racine
        for cote in prefixe:
            noeud = noeud.enfants[cote]
        largeur = max(largeur, len(noeud.bord))
        masques = [sum(1 << i for j, i in enumerate(p.libres) if a >> j & 1) for a in noeud.bord]
        rangements = []
        for eta in range(1 << len(masques)):
            contraintes = [(a, eta >> j & 1) for j, a in enumerate(masques)]
            cle = bits(minimum_lex(n, noyau + contraintes), n)
            indice = eta ^ restriction(decalage, noeud.bord)
            rangements.append((cle, noeud.table[indice]))
        for cle, valeur in sorted(rangements):
            mot.extend(cle)
            mot.extend(bits(valeur, n + 1))
    return largeur, mot


def liste_lean(valeurs):
    return "[" + ",".join(valeurs) + "]"


def bools(valeurs):
    return liste_lean("true" if b else "false" for b in valeurs)


def exemples():
    rng = Random(20261127)
    yield 0, (), (), None, []
    yield 0, ((0, 1),), ((),), 0, [((), 0)]
    yield 5, (), (), None, []
    yield 3, ((3, 1),), ((-1,), (2, 3), (-2,)), ((0, 1), 2), [((1,), 2), ((0, 1), 1), ((0, 0), 0)]
    # Témoin du contradicteur. Le bord parent distingue u XOR v.
    n, eq, clauses, arbre = 5, ((14, 1),), ((1, 2), (1, 3), (4,)), ((0, 1), 2)
    total, _, racine = compter(n, eq, clauses, arbre)
    parent = racine.enfants[0]
    if (total, parent.table, parent.dimension_fusion) != (6, [3, 2], 3):
        raise ValueError("Le compteur ne reproduit pas la prédiction indépendante du contradicteur.")
    yield n, eq, clauses, arbre, [((0, 0), 0), ((0, 1), 1), ((1,), 2)]
    for i in range(120):
        n = 1 + i % 5
        equations = tuple((rng.randrange(1 << n), rng.randrange(2)) for _ in range(i % 4))
        nb = 1 + i % 3
        clauses = tuple(tuple(rng.choice((-1, 1)) * rng.randint(1, n) for _ in range(rng.randrange(4)))
                        for _ in range(nb))
        arbre, chemins = [(0, [((), 0)]), ((0, 1), [((0,), 0), ((1,), 1)]),
                          ((0, (1, 2)), [((0,), 0), ((1, 0), 1), ((1, 1), 2)])][nb - 1]
        rng.shuffle(chemins)
        yield n, equations, clauses, arbre, chemins


def main():
    terme = (ICI / "cible.lean.txt").read_bytes()
    if hashlib.sha256(terme).hexdigest() != "9bf035b69be2153be34eb1e204296682c318eb8b0eafa900c4c74d8f18918be7":
        raise ValueError("Le contrôle requiert la cible gelée de CYC-0002.")
    definitions, sep, _ = terme.decode().partition("let readCell :=")
    if not sep:
        raise ValueError("Définition de la sortie de référence introuvable.")
    source = ["import Std", "set_option linter.unusedVariables false",
              "set_option maxRecDepth 10000", "set_option maxHeartbeats 0",
              "def sortieAttendue : Nat → List (List Bool × Bool) → "
              "List (List Bool × List (Nat × Bool)) → Nat × List Bool :=",
              indent(definitions + "expected", "  ")]
    total = longueur = 0
    for n, eq, clauses, arbre, feuilles in exemples():
        chemins = [chemin for chemin, _ in feuilles]
        largeur, mot = sortie(n, eq, clauses, arbre, chemins)
        lignes = liste_lean(f"({bools(bits(a, n))},{str(bool(b)).lower()})" for a, b in eq)
        feuilles_lean = []
        for chemin, i in feuilles:
            lits = liste_lean(f"({abs(lit) - 1},{str(lit > 0).lower()})" for lit in clauses[i])
            feuilles_lean.append(f"({bools(chemin)},{lits})")
        source.append(f"#guard sortieAttendue {n} {lignes} {liste_lean(feuilles_lean)} == ({largeur},{bools(mot)})")
        total += 1
        longueur += len(mot)
    lean = RACINE / ".outils/lean-4.24.0-darwin_aarch64/bin/lean"
    with TemporaryDirectory() as tmp:
        fichier = Path(tmp) / "Comparer.lean"
        fichier.write_text("\n".join(source) + "\n")
        subprocess.run([str(lean), "-DwarningAsError=true", str(fichier)], check=True)
    print(f"{total} comparaisons avec Lean, {longueur} bits de sortie et {total} largeurs identiques.")


if __name__ == "__main__":
    main()
