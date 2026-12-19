"""Élabore la proposition isolée et exécute ses témoins finis, sans dépôt."""

import json
from pathlib import Path
import subprocess
import tempfile
from textwrap import indent


DOSSIER = Path(__file__).resolve().parent
RACINE = DOSSIER.parents[2]
LEAN = RACINE / ".outils/lean-4.24.0-darwin_aarch64/bin/lean"


def main() -> None:
    cible = (DOSSIER / "cible.lean.txt").read_text(encoding="utf-8")
    # Même parseur de terme, mêmes imports, univers et type attendu que
    # correspondance_lean dans labo.py. Aucune preuve n'est introduite.
    source = """import Lean
import Std
open Lean Elab Term
elab "pnpCible" : term => do
  match Parser.runParserCategory (← getEnv) `term SOURCE_CIBLE with
  | .error msg => throwError msg
  | .ok terme => elabTerm terme (some (mkSort .zero))
set_option autoImplicit false
universe u v w
abbrev PnpPropositionFigee (_ : Type u) (_ : Type v) (_ : Type w) : Prop := pnpCible
""".replace("SOURCE_CIBLE", json.dumps(cible, ensure_ascii=False))
    definitions, delimiteur, _ = cible.partition("\n∃ q k C e : Nat,")
    if not delimiteur:
        raise ValueError("Début de la quantification de la machine introuvable")
    exemples = """
let lig : List Row := [([true, true, false], false)]
let feuilles : List Leaf := [([false], [(0, true)]), ([true], [(1, true)])]
let obs := expected 3 lig feuilles
let z0 : Bits := [false, false, false]
let z1 : Bits := [true, true, false]
let entree0 := z0 ++ binary 4 0
let entree1 := z1 ++ binary 4 1
let racine := z0 ++ binary 4 1
let gaucheDroite := entree0 ++ entree1
let aff := expected 2 [([true, true], true)] [([], [(0, false)])]
let t : Tape := ([], [some true])
[("eraseDups garde la première occurrence", ([1, 2, 1, 3, 2] : List Nat).eraseDups == [1, 2, 3]),
 ("arbre vide admissible", decide (valid 0 [] [])),
 ("arbre binaire du témoin admissible", decide (valid 3 lig feuilles)),
 ("arbre à enfant unique rejeté", !(decide (valid 1 [] [([true], [(0, true)])]))),
 ("entrée vide délimitée", encode 0 [] [] == [false, false, false]),
 ("une case de ruban absente est blanche", readCell ([], []) == none),
 ("conjonction vide et trois bits invisibles", expected 3 [] [] == (0, [false,false,false,true])),
 ("système incompatible de dimension ambiante nulle", expected 0 [([], true)] [] == (0, [false])),
 ("clause vide sur zéro variable", expected 0 [] [([], [])] == (0, [false, false])),
 ("largeur un, deux solutions, cases de toutes les tables", obs ==
   (1, binary 4 2 ++ racine ++ gaucheDroite ++ gaucheDroite)),
 ("origine affine non nulle et littéral négatif", aff == (0, binary 3 1 ++ [false,false] ++ binary 3 1)),
 ("déplacement et écriture du ruban", writeMove (writeMove t (some false) (some true)) none
   (some false) == ([], [some false, none]))]
"""
    source += "\ndef temoins : List (String × Bool) :=\n"
    source += indent(definitions + "\n" + exemples.strip() + "\n", "  ")
    source += "\n#eval temoins\n#guard temoins.all Prod.snd\n"
    with tempfile.TemporaryDirectory() as temporaire:
        fichier = Path(temporaire) / "PnpCible.lean"
        fichier.write_text(source, encoding="utf-8")
        subprocess.run([str(LEAN), str(fichier)], check=True)


if __name__ == "__main__":
    main()
