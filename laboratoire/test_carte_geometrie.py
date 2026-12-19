"""Géométrie de la carte des cycles : aucun trait superposé, aucun point traversé."""

import json
import shutil
import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

CARTE = Path(__file__).resolve().parent / "carte"
NODE = shutil.which("node")


def controler(dossier, *arguments):
    resultat = subprocess.run([NODE, str(Path(dossier) / "controle_geometrie.js"), *arguments],
                              capture_output=True, text=True, timeout=120)
    if resultat.returncode not in (0, 1):
        raise AssertionError(resultat.stderr)
    return json.loads(resultat.stdout)


@unittest.skipUnless(NODE, "Node.js est nécessaire pour rejouer carte.js")
class GeometrieDeLaCarte(unittest.TestCase):
    def test_carte_publiee(self):
        if not (CARTE / "donnees.js").is_file():
            self.skipTest("donnees.js n’a pas encore été publié")
        rapport = controler(CARTE)
        self.assertEqual(rapport["defauts"], 0, rapport["exemples"])

    def test_carte_qui_grandit(self):
        # Liens tirés au hasard, y compris très lointains et entre thèmes.
        for taille, graine in ((150, 11), (300, 23), (600, 5), (1000, 7)):
            with self.subTest(taille=taille, graine=graine):
                rapport = controler(CARTE, "--synthetique", str(taille), str(graine))
                self.assertEqual(rapport["cycles"], taille)
                self.assertEqual(rapport["defauts"], 0, rapport["exemples"])

    def test_le_controle_repere_les_defauts(self):
        source = (CARTE / "carte.js").read_text(encoding="utf-8")
        sabotages = {
            "superposition": ("used.every(o=>o.right<link.left || link.right<o.left)", "true"),
            "proches": ("const COLUMN = 26, SAME_TRACK = 34", "const COLUMN = 10, SAME_TRACK = 10"),
            "globale": ("bandTop", "top"),
        }
        for attendu, (avant, apres) in sabotages.items():
            with self.subTest(sabotage=attendu), TemporaryDirectory() as dossier:
                self.assertIn(avant, source)
                for nom in ("controle_geometrie.js", "donnees.js"):
                    shutil.copy(CARTE / nom, dossier)
                (Path(dossier) / "carte.js").write_text(source.replace(avant, apres), encoding="utf-8")
                arguments = () if attendu == "globale" else ("--synthetique", "300", "23")
                rapport = controler(dossier, *arguments)
                self.assertGreater(rapport["categories"][attendu], 0, rapport["exemples"])


if __name__ == "__main__":
    unittest.main()
