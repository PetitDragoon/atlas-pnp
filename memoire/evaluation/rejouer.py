"""Rejoue les 36 questions du 28 novembre 2026 sur les commandes mots et sens. N'écrit rien.

Depuis la racine du projet : python3 -B memoire/evaluation/rejouer.py
"""

import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parents[1]))
import memoire  # noqa: E402

questions = json.loads((ICI / "questions.json").read_text(encoding="utf-8"))
pertinente = {(j["id"], j["fiche"]): j["verdict"] == "pertinente"
              for j in json.loads((ICI / "jugements.json").read_text(encoding="utf-8"))}
avec = [q for q in questions if any(v for (identifiant, _), v in pertinente.items() if identifiant == q["id"])]
sans = [q for q in questions if q not in avec]
methodes = {"mots": memoire.par_mots,
            "sens": lambda texte: [ligne for ligne in memoire.par_sens(texte) if not ligne.startswith("  ")]}

print(f"{len(avec)} questions avec au moins une fiche jugée pertinente, {len(sans)} sans réponse.")
for nom, chercher in methodes.items():
    precision = reussite = places = inconnues = 0
    for q in avec:
        cinq = [ligne.split(" · ")[0] for ligne in chercher(q["question"])][:5]
        places += len(cinq)
        inconnues += sum((q["id"], fiche) not in pertinente for fiche in cinq)
        bonnes = sum(pertinente.get((q["id"], fiche), False) for fiche in cinq)
        precision += bonnes / 5
        reussite += bonnes > 0
    rendus = sum(bool(chercher(q["question"])) for q in sans)
    print(f"{nom} : précision à 5 = {precision / len(avec):.3f} ; au moins une bonne fiche dans les 5 = "
          f"{reussite / len(avec):.0%} ; {inconnues} places sur {places} jamais jugées, comptées non pertinentes ; "
          f"réponse rendue à {rendus} des {len(sans)} questions sans réponse.")
