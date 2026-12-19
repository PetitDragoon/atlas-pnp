"""Reprise, budget cumulé, lots indépendants et suivi des erreurs."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import conduire
import labo
import pilotage


class Sessions(unittest.TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        self.cycle = conduire.moteur(self.racine, "creer", "Essai", "--protocole", "1").strip()
        for genre in ("spec", "litterature", "carte"):
            source = self.racine / genre
            source.write_text(f"DOCUMENT-{genre}")
            self.cli("deposer", genre, "direction", str(source))
            self.cli("avancer")

    def cli(self, commande, *args):
        return conduire.moteur(self.racine, commande, self.cycle, *args)

    def tableau(self):
        with pilotage.transaction(self.racine) as base:
            return pilotage.tableau(base, 1)

    def planifier(self, plafond, **options):
        h = self.cli("hypothese", "direction", "Question", str(self.racine / "spec")).strip()
        self.cli("classer", h, "direction", "active", "Examen de la question.")
        plan = {cle: "Motif de test." for cle in pilotage.CRITERES}
        plan.update(plafond_appels=plafond, modeles={"exploration-b": "modele-parametre"}, **options)
        with pilotage.transaction(self.racine, True) as base:
            pilotage.orienter(base, 1, h, plan)

    def conduire(self, budget):
        conduire.conduire(self.racine, self.cycle, budget, 1)

    def test_budget_reprise_et_barriere_experimentale(self):
        appels = []
        def rediger(consigne, modele, fin):
            appels.append(consigne)
            texte = "\n".join(f"## {s}\nÉlément de recette." for s in conduire.SECTIONS)
            return texte, {"duree_s": 1, "jetons_fournisseur": None}
        with patch.object(conduire, "mission", side_effect=rediger):
            self.conduire(1)
            self.conduire(5)
            self.conduire(5)
        self.assertEqual(len(appels), 5)
        self.assertEqual(json.loads(self.cli("statut", "--json"))["manquants"], ["experience"])
        tableau = self.tableau()
        self.assertEqual((tableau["reservations"], tableau["usages_inconnus"]), (5, 5))
        self.assertIsNone(tableau["jetons_connus"])

    def test_lots_et_relecture_en_aveugle(self):
        for poste, sources in {"exploration-a": {"spec", "litterature"}, "exploration-b": {"spec", "carte"},
                               "exploration-c": {"spec"}}.items():
            envoi, trace = conduire.paquet(self.racine, self.cycle, poste, None)
            self.assertEqual(set(trace["sources_sha256"]), sources)
            self.assertEqual(labo.COMPARAISON_LITTERATURE in envoi, poste == "exploration-a")
            for source in ("spec", "litterature", "carte"):
                self.assertEqual(f"DOCUMENT-{source}" in envoi, source in sources)
        for pieces in (("exploration-a", "exploration-b", "exploration-c"), ("confrontation",),
                       ("demonstration", "experience")):
            for piece in pieces:
                source = self.racine / piece
                source.write_text(f"DOCUMENT-{piece}")
                self.cli("deposer", piece, piece, str(source))
            self.cli("avancer")
        envoi, trace = conduire.paquet(self.racine, self.cycle, "critique", None)
        self.assertIn(labo.CRITIQUE_PORTEE, envoi)
        self.assertEqual(set(trace["sources_sha256"]), {"spec", "demonstration"})
        for source in self.racine.iterdir():
            if source.is_file():
                self.assertEqual(f"DOCUMENT-{source.name}" in envoi, source.name in trace["sources_sha256"])

    def test_echec_et_mauvais_rapport_epuisent_le_plafond(self):
        self.planifier(2)
        succes_formel_seul = ("Corps incomplet.", {"duree_s": 1, "jetons_fournisseur": {"output_tokens": 8}})
        with patch.object(conduire, "mission", side_effect=[OSError("Client indisponible."), succes_formel_seul]) as appel:
            with self.assertRaises(RuntimeError):
                self.conduire(1)
            with self.assertRaises(RuntimeError):
                self.conduire(1)
            self.conduire(3)
            self.assertEqual(appel.call_count, 2)
        info = self.tableau()
        self.assertEqual((info["echecs"], info["usages_inconnus"], info["reservations_sans_issue"]), (2, 1, 0))
        self.assertEqual(info["jetons_connus"], {"output_tokens": 8})
        self.assertEqual(len(json.loads(self.cli("statut", "--json"))["manquants"]), 3)

    def test_pause_et_reservation_interrompue(self):
        self.planifier(1)
        with pilotage.transaction(self.racine, True) as base:
            pilotage.labo.journal(base, 1, "interrupteur-global", "direction", suspendu=True, motif="Examen.")
        with patch.object(conduire, "mission", side_effect=AssertionError("Appel pendant la pause")):
            self.conduire(3)
        self.assertEqual(self.tableau()["reservations"], 0)
        with pilotage.transaction(self.racine, True) as base:
            pilotage.labo.journal(base, 1, "interrupteur-global", "direction", suspendu=False, motif="Reprise.")
        orientation, _ = pilotage.preparer(self.racine, self.cycle)
        _, trace = conduire.paquet(self.racine, self.cycle, "exploration-b", "modele-parametre", orientation)
        reservations, _ = pilotage.reserver(self.racine, self.cycle, [("exploration-b", trace)])
        self.assertEqual(len(reservations), 1)
        self.conduire(3)
        self.assertEqual((self.tableau()["reservations_sans_issue"], self.tableau()["usages_inconnus"]), (1, 1))

    def test_pas_de_progres_sur_un_enonce_ni_de_double_reservation(self):
        with pilotage.transaction(self.racine, True) as base:
            with self.assertRaisesRegex(ValueError, "progrès"):
                pilotage.bilan(base, 1, "avance", "Spécification déposée.", "spec", None)
        _, source = conduire.paquet(self.racine, self.cycle, "exploration-a", None)
        self.assertEqual(pilotage.reserver(self.racine, self.cycle, [("exploration-a", source)], 0)[0], [])
        numero = pilotage.reserver(self.racine, self.cycle, [("exploration-a", source)])[0][0][1]
        self.assertFalse(pilotage.reserver(self.racine, "CYC-00001", [("exploration-a", source)])[0])
        with pilotage.transaction(self.racine, True) as base:
            pilotage.classer_interruption(base, 1, numero, "Processus arrêté, coût inconnu.")
        self.assertTrue(pilotage.reserver(self.racine, self.cycle, [("exploration-a", source)])[0])
        self.assertEqual(self.tableau()["issues_inconnues_classees"], 1)

    def test_changement_orientation_entre_preparation_et_depart(self):
        _, ancien = conduire.paquet(self.racine, self.cycle, "exploration-a", None)
        self.planifier(1)
        with self.assertRaisesRegex(ValueError, "Orientation modifiée"):
            pilotage.reserver(self.racine, self.cycle, [("exploration-a", ancien)])
        self.assertEqual(self.tableau()["reservations"], 0)

    def test_poste_en_attente_ne_bloque_pas_les_autres(self):
        _, trace = conduire.paquet(self.racine, self.cycle, "exploration-a", None)
        pilotage.reserver(self.racine, self.cycle, [("exploration-a", trace)])
        texte = "\n".join(f"## {s}\nRéponse indépendante." for s in conduire.SECTIONS)
        with patch.object(conduire, "mission", return_value=(texte, {"duree_s": 1})) as appel:
            self.conduire(1)
        self.assertEqual(appel.call_count, 1)
        self.assertEqual(json.loads(self.cli("statut", "--json"))["manquants"], ["exploration-a", "exploration-c"])

    def test_le_niveau_vise_preserve_la_fenetre_de_gel(self):
        self.planifier(6, niveau_vise=4)
        texte = "\n".join(f"## {s}\nRéponse indépendante." for s in conduire.SECTIONS)
        with patch.object(conduire, "mission", return_value=(texte, {"duree_s": 1})) as appel:
            self.conduire(6)
        self.assertEqual(appel.call_count, 4)
        self.assertEqual(json.loads(self.cli("statut", "--json"))["manquants"], ["cible-lean"])
        with self.assertRaisesRegex(RuntimeError, "cible-lean"):
            self.cli("avancer")
        cible = self.racine / "type.txt"
        cible.write_text("∀ n : Nat, n = n")
        self.cli("figer-cible", "spécialiste", str(cible))
        self.cli("avancer")
        self.assertEqual(json.loads(self.cli("statut", "--json"))["phase"], 6)

    def test_stagnation_signalee_uniquement_sur_bilans_explicites(self):
        with pilotage.transaction(self.racine, True) as base:
            pilotage.bilan(base, 1, "stagne", "Argument circulaire.", None, None)
        self.assertFalse(self.tableau()["signaux"])
        second = conduire.moteur(self.racine, "creer", "Autre cycle", "--protocole", "1").strip()
        self.assertEqual(second, "CYC-0002")
        with pilotage.transaction(self.racine, True) as base:
            pilotage.ouvrir_piste(base, 2, [1], "Réexaminer si la même obligation reste ouverte.", portee="locale")
            pilotage.bilan(base, 2, "stagne", "Même obligation ouverte.", None, None)
            self.assertTrue(pilotage.tableau(base, 2)["signaux"])


if __name__ == "__main__":
    unittest.main()
