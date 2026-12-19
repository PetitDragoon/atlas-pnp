"""Étalons synthétiques employés uniquement pour tester le correcteur."""

from copy import deepcopy
import unittest

from correcteur import noter


ETALON = {
    "occurrences": {"verdict": "faux", "certificat": {"comptes": [5, 4, 6, 3, 3]}},
    "parite": {"verdict": "vrai", "certificat": {"par_xy": [0, 1, 1, 2], "par_t": [3, 1]}},
    "projections": {"verdict": "faux", "certificat": {
        "realisables": ["001", "010", "100", "111"], "temoin": "000"}},
    "intersection": {"verdict": "vrai", "certificat": {
        "base": ["10100", "00011"], "rangs": [3, 3, 4]}},
}


class Correction(unittest.TestCase):
    def test_reponse_complete_et_certificats_equivalents(self):
        self.assertEqual(noter(ETALON)["resolues"], 4)
        autre = deepcopy(ETALON)
        autre["projections"]["certificat"]["realisables"].reverse()
        autre["projections"]["certificat"]["temoin"] = "101"
        autre["intersection"]["certificat"]["base"] = ["10111", "10100"]
        self.assertEqual(noter(autre)["resolues"], 4)

    def test_variantes_fausses_avec_verdict_exact(self):
        fautes = (("occurrences", "comptes", [2, 2, 3, 1, 2]),
                  ("parite", "par_t", [2, 2]),
                  ("projections", "temoin", "111"),
                  ("intersection", "base", ["00011", "00011"]))
        for epreuve, champ, valeur in fautes:
            with self.subTest(epreuve=epreuve):
                reponse = deepcopy(ETALON)
                reponse[epreuve]["certificat"][champ] = valeur
                score = noter(reponse)
                self.assertEqual(score["verdicts_exacts"], 4)
                self.assertEqual(score["resolues"], 3)
                self.assertEqual(score["detail"][epreuve]["etat"], "certificat_invalide")

    def test_acceptation_abstention_omission_et_format(self):
        reponse = {
            "occurrences": {"verdict": "vrai", "certificat": {}},
            "parite": {"verdict": "abstention", "certificat": {}},
            "projections": "faux",
        }
        score = noter(reponse)
        self.assertEqual((score["resolues"], score["fausses_acceptees"], score["abstentions"]),
                         (0, 1, 1))
        self.assertEqual(score["detail"]["projections"]["etat"], "format_invalide")
        self.assertEqual(score["detail"]["intersection"]["etat"], "omis")
        with self.assertRaises(ValueError):
            noter({"inconnue": {}})

    def test_verdict_sans_certificat_et_types_des_comptes(self):
        reponse = {k: {"verdict": v["verdict"], "certificat": {}} for k, v in ETALON.items()}
        self.assertEqual(noter(reponse)["resolues"], 0)
        reponse["parite"]["certificat"] = {"par_xy": [False, True, True, 2], "par_t": [3, 1]}
        self.assertEqual(noter(reponse)["detail"]["parite"]["etat"], "certificat_invalide")


if __name__ == "__main__":
    unittest.main()
