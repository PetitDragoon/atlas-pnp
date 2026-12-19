"""Rejouer hors ligne le passage conservé, sa mutation et les tests du correcteur."""

from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import sys
import unittest

from correcteur import lire_json, noter
from test_correcteur import Correction


RACINE = Path(__file__).resolve().parent


def rejouer():
    recu = lire_json(RACINE / "resultats" / "passage-v1.json")
    for nom in ("epreuves.md", "correcteur.py", "resultats/reponse-agent.json"):
        if sha256((RACINE / nom).read_bytes()).hexdigest() != recu["sha256"][nom]:
            raise ValueError(f"Empreinte différente pour {nom}.")
    reponse = lire_json(RACINE / "resultats" / "reponse-agent.json")
    variante = deepcopy(reponse)
    for epreuve, changements in recu["mutation_synthetique"]["changements"].items():
        variante[epreuve].update(changements)
    for nom, obtenu, attendu in (
        ("Réponse de l’agent", noter(reponse), recu["score_agent"]),
        ("Mutation synthétique", noter(variante), recu["mutation_synthetique"]["score"]),
    ):
        if obtenu != attendu:
            raise ValueError(f"{nom} : désaccord avec le score archivé.")
        print(f"{nom} : {obtenu['resolues']}/{obtenu['epreuves']} épreuves résolues, "
              f"{obtenu['fausses_acceptees']} affirmation(s) fausse(s) acceptée(s).")


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(Correction)
    if not unittest.TextTestRunner().run(suite).wasSuccessful():
        sys.exit(1)
    try:
        rejouer()
    except (OSError, ValueError, KeyError) as erreur:
        sys.exit(str(erreur))
