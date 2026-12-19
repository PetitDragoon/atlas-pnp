"""Retrouve des fiches de référence et leur relation dans les index locaux en lecture seule."""

import json
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
import memoire  # noqa: E402


def main() -> None:
    questions = json.loads((ICI / "questions-origines.json").read_text(encoding="utf-8"))
    graphe = memoire.charger_json("sens.json")
    effectifs = Counter(memoire.origine_fiche(fiche) for fiche in graphe["fiches"])
    print(f"Corpus du graphe : {effectifs['laboratoire']} fiches du laboratoire, "
          f"{effectifs['veille']} fiches de veille.")
    for cas in questions:
        attendues = cas["fiches"]
        print(f"\n{cas['id']} · {cas['question']}")
        for origine in dict.fromkeys([cas["origine"], "ensemble"]):
            mots, exactes = memoire.chercher_mots(cas["question"], origine)
            sens = memoire.par_sens(cas["question"], origine)
            mode_mots = "mots (tous présents)" if exactes else "mots (repli)"
            for mode, lignes in ((mode_mots, mots), ("sens", sens)):
                fiches = [ligne.partition(" · ")[0] for ligne in lignes if not ligne.startswith("  ")]
                rangs = [str(fiches.index(fiche) + 1) if fiche in fiches else "absente"
                         for fiche in attendues]
                print(f"  {origine} · {mode} · " + ", ".join(f"{f} = {r}" for f, r in zip(attendues, rangs)))
        if "relation" in cas:
            source, cible = cas["relation"]
            libelles = [r for d, r, a in graphe["relations"] if (d, a) == (source, cible)]
            print(f"  Relation au registre : {source} → {' / '.join(libelles) or 'absente'} → {cible}")
        print(f"  Réponse de référence : {cas['reponse']}")


if __name__ == "__main__":
    main()
