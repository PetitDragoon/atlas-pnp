"""Retirer des fiches les lignes « Fournit » et « Manque » (décision du protocole du 2 décembre 2026).

Le test du 3 décembre 2026 (memoire/evaluation/2026-12-03-fournit-manque-resultats.md) a échoué sur T2 :
la table gelée prévoit le retrait par script, après une sauvegarde datée. Le script archive chaque ligne
retirée (fiche, numéro de ligne d'origine, champ, texte intégral) dans un fichier JSON Lines, qui permet de
les restaurer ou d'en repartir pour une version 2.

Usage, depuis la racine du projet :
    python3 -B memoire/retirer_fournit_manque.py                      # essai : compte sans écrire
    python3 -B memoire/retirer_fournit_manque.py --appliquer ARCHIVE  # retire et écrit l'archive
"""
import json
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
LIGNE = re.compile(r"^- \*\*(Fournit|Manque)\*\* — ")


def main(argv):
    appliquer = "--appliquer" in argv
    archive = Path(argv[argv.index("--appliquer") + 1]) if appliquer else None
    if appliquer and archive.exists():
        sys.exit(f"Archive déjà présente : {archive}")
    retirees, fiches = [], 0
    for chemin in sorted([*(RACINE / "fiches").glob("*.md"), *(RACINE / "fiches").glob("*/README.md")]):
        lignes = chemin.read_text(encoding="utf-8").split("\n")
        garde = []
        for numero, ligne in enumerate(lignes, 1):
            m = LIGNE.match(ligne)
            if m:
                retirees.append({"fiche": chemin.relative_to(RACINE).as_posix(), "ligne": numero,
                                 "champ": m[1], "texte": ligne})
            else:
                garde.append(ligne)
        if len(garde) != len(lignes):
            fiches += 1
            if appliquer:
                chemin.write_text("\n".join(garde), encoding="utf-8")
    if appliquer:
        archive.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in retirees), encoding="utf-8")
    compte = {c: sum(r["champ"] == c for r in retirees) for c in ("Fournit", "Manque")}
    print(f"{'Retiré' if appliquer else 'À retirer'} : {len(retirees)} lignes ({compte['Fournit']} Fournit, "
          f"{compte['Manque']} Manque) dans {fiches} fiches." + (f" Archive : {archive}" if appliquer else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
