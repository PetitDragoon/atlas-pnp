"""Pilotage de pistes entrelacées sur des registres et des notices temporaires."""

from contextlib import closing
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

import labo
import pilotage


class Pistes(unittest.TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        registre = self.racine / "08_DECISIONS" / "labo.sqlite3"
        registre.parent.mkdir()
        (self.racine / "carte").mkdir()
        with closing(sqlite3.connect(registre)) as base, base:
            base.executescript(labo.SCHEMA)
            base.executemany("INSERT INTO cycles(titre) VALUES(?)",
                             [(f"Question fictive {n}",) for n in range(1, 10)])

    def notices(self, nom, filiations, directions=None):
        notices = []
        for numero, parents in filiations.items():
            notice = dict(id=numero, parents=list(parents),
                          liens={str(p): dict(type=t, libelle="Lien de test.") for p, t in parents.items()})
            if directions and numero in directions:
                notice["direction"] = directions[numero]
            notices.append(notice)
        (self.racine / "carte" / nom).write_text(json.dumps(notices), encoding="utf-8")

    def commande(self, *arguments, erreur=False):
        appel = subprocess.run([sys.executable, "-B", str(pilotage.LABO / "pilotage.py"), "--racine",
                                str(self.racine), *arguments], capture_output=True, text=True)
        if erreur:
            self.assertNotEqual(appel.returncode, 0)
            return appel.stderr
        self.assertEqual(appel.returncode, 0, appel.stderr)
        return json.loads(appel.stdout)

    def test_branches_entrelacees_methodes_et_changement_de_direction(self):
        self.notices("recits-a.json", {1: {}, 2: {}, 3: {1: "suite", 2: "methode"}, 4: {1: "suite"}},
                     {1: "egalite", 2: "egalite", 3: "egalite", 4: "egalite"})
        self.notices("recits-b.json", {5: {3: "suite"}, 6: {3: "methode"}, 7: {3: "suite", 4: "suite"}},
                     {5: "separation", 6: "egalite", 7: "egalite"})
        with pilotage.transaction(self.racine, True) as base:
            for numero in range(1, 9):
                pilotage.bilan(base, numero, "stagne", "Obligation encore ouverte.", None, None)

            def serie(numero):
                return pilotage.tableau(base, numero)["piste"]["cycles_stagnants"]

            self.assertEqual(serie(2), ["CYC-0002"])
            self.assertEqual(serie(3), ["CYC-0001", "CYC-0003"])
            self.assertEqual(serie(4), ["CYC-0001", "CYC-0004"])
            self.assertEqual(serie(5), ["CYC-0005"])
            self.assertEqual(serie(6), ["CYC-0006"])
            self.assertIn(serie(7), (["CYC-0001", "CYC-0003", "CYC-0007"],
                                     ["CYC-0001", "CYC-0004", "CYC-0007"]))
            self.assertEqual(serie(8), ["CYC-0008"])
            self.assertFalse(pilotage.tableau(base, 8)["signaux"])

    def test_direction_intermediaire_inconnue_entre_deux_mandats_opposes(self):
        self.notices("recits-a.json", {1: {}, 2: {1: "suite"}, 3: {2: "suite"}},
                     {1: "egalite", 3: "separation"})
        with pilotage.transaction(self.racine, True) as base:
            for numero in (1, 2, 3):
                pilotage.bilan(base, numero, "stagne", "Lemme ouvert.", None, None)
            self.assertEqual(pilotage.tableau(base, 3)["piste"]["cycles_stagnants"], ["CYC-0002", "CYC-0003"])

    def test_interruption_par_bilan_manquant_ou_progres_et_reprise_avant_bilan(self):
        self.notices("recits-a.json", {1: {}, 2: {1: "suite"}, 3: {2: "suite"}, 4: {3: "suite"}})
        with pilotage.transaction(self.racine, True) as base:
            pilotage.bilan(base, 1, "stagne", "Base ouverte.", None, None)
            pilotage.bilan(base, 3, "stagne", "Question ouverte.", None, None)
            self.assertEqual(pilotage.tableau(base, 3)["piste"]["cycles_stagnants"], ["CYC-0003"])
            pilotage.bilan(base, 2, "stagne", "Convergence manquante.", None, None)
            info = pilotage.tableau(base, 4)
            self.assertIsNone(info["bilan"])
            self.assertEqual(info["piste"]["cycles_stagnants"], ["CYC-0001", "CYC-0002", "CYC-0003"])
            self.assertTrue(info["signaux"])
            labo.depot(base, 2, "experience", "équipe", "Témoin fictif.")
            pilotage.bilan(base, 2, "avance", "Témoin trouvé.", "experience", None)
            self.assertEqual(pilotage.tableau(base, 4)["piste"]["cycles_stagnants"], ["CYC-0003"])

    def test_ouverture_et_observations_par_les_commandes(self):
        critere = "Arrêter après la répétition du témoin."
        self.commande("piste", "CYC-0001", "--nouvelle", "--portee", "locale", "--critere-arret", critere)
        precedent = self.commande("bilan", "CYC-0001", "stagne", "Calcul bloqué.")
        self.assertEqual(precedent["bilan"]["motif"], "Calcul bloqué.")
        ouverture = ("piste", "CYC-0003", "--suite-de", "CYC-0001", "--critere-arret", critere)
        self.commande(*ouverture)
        self.commande(*ouverture)
        info = self.commande("bilan", "CYC-0003", "stagne", "Même borne.", "--conserve", "Le lemme.",
                             "--ecarte", "La récurrence échoue.", "--blocage", "Cas où l’ensemble est vide.",
                             "--outil-local", "Le vérificateur couvre deux tailles.")
        self.assertEqual(info, self.commande("tableau", "CYC-0003"))
        self.assertEqual(info["piste"]["origine_filiation"], "direction")
        self.assertEqual(info["piste"]["stagnations_consecutives"], 2)
        self.assertEqual(info["piste"]["critere_arret"], critere)
        self.assertEqual(info["bilan"]["conserve"], "Le lemme.")
        self.assertEqual(info["bilan"]["ecarte"], "La récurrence échoue.")
        self.assertEqual(info["bilan"]["blocage"], "Cas où l’ensemble est vide.")
        self.assertEqual(info["bilan"]["outil_local"], "Le vérificateur couvre deux tailles.")
        with pilotage.transaction(self.racine) as base:
            self.assertEqual(len(pilotage.evenements(base, 3, "ouverture-piste")), 1)
        # Une notice ultérieure peut qualifier le lien comme simple reprise de méthode.
        self.notices("recits-b.json", {3: {1: "methode"}})
        repris = self.commande("tableau", "CYC-0003")
        self.assertEqual(repris["piste"]["origine_filiation"], "direction")
        self.assertEqual(repris["piste"]["suites_de"], ["CYC-0001"])
        self.assertEqual(repris["piste"]["suites_selon_notice"], [])
        self.assertTrue(repris["piste"]["ecart_notice"])
        self.assertEqual(repris["piste"]["stagnations_consecutives"], 2)
        self.assertEqual(repris["bilan"], info["bilan"])

    def test_un_critere_tardif_ne_remplace_pas_le_critere_initial(self):
        critere = "Arrêter après la répétition du témoin."
        commande = ("piste", "CYC-0002", "--nouvelle", "--portee", "locale", "--critere-arret")
        self.commande(*commande, critere)
        with pilotage.transaction(self.racine, True) as base:
            labo.journal(base, 2, "appel-reserve", "lanceur", poste="exploration-a", hypothese=None)
            labo.depot(base, 3, "exploration-c", "équipe", "Rapport fictif.")
        self.assertIn("avant le début", self.commande(*commande, "Autre critère.", erreur=True))
        self.assertIn("avant le début", self.commande("piste", "CYC-0003", "--nouvelle", "--portee", "locale",
                                                       "--critere-arret", "Critère tardif.", erreur=True))
        self.assertEqual(self.commande(*commande, critere)["piste"]["critere_arret"], critere)
        self.assertIsNone(self.commande("tableau", "CYC-0003")["piste"]["critere_arret"])

    def test_declarations_invalides_sans_ecriture(self):
        for parent in ("CYC-0002", "CYC-0003", "CYC-0099"):
            self.assertIn("cycle antérieur", self.commande("piste", "CYC-0002", "--suite-de", parent,
                          "--critere-arret", "Réexaminer au premier témoin.", erreur=True))
        self.commande("piste", "CYC-0002", "--nouvelle", "--critere-arret", " ", erreur=True)
        self.notices("recits-a.json", {1: {}, 2: {1: "suite"}}, {1: "egalite", 2: "separation"})
        self.commande("piste", "CYC-0002", "--suite-de", "CYC-0001",
                      "--portee", "locale", "--critere-arret", "Réexaminer au premier témoin.", erreur=True)
        self.commande("bilan", "CYC-0002", "stagne", "Branches.", "--blocage", " ", erreur=True)
        courant = self.commande("tableau", "CYC-0002")
        self.assertIsNone(courant["bilan"])
        self.assertIsNone(courant["piste"]["critere_arret"])

    def test_une_notice_illisible_laisse_consulter_et_suspendre_la_piste_declaree(self):
        self.commande("bilan", "CYC-0001", "stagne", "Obligation fictive.")
        self.commande("piste", "CYC-0002", "--suite-de", "CYC-0001", "--portee", "locale",
                      "--critere-arret", "Témoin répété.")
        (self.racine / "carte" / "recits-b.json").write_text("[", encoding="utf-8")
        bilan = self.commande("bilan", "CYC-0002", "stagne", "Témoin répété.")
        self.assertEqual(bilan["piste"]["cycles_stagnants"], ["CYC-0001", "CYC-0002"])
        self.assertIn("Calcul limité", bilan["piste"]["avertissement"])
        self.commande("suspendre", "CYC-0002", "Décision à examiner.", "--cause", "autre")
        self.assertEqual(self.commande("tableau", "CYC-0002")["suspendu"], "Décision à examiner.")

    def test_portee_explicite_et_reprise_historique(self):
        with pilotage.transaction(self.racine, True) as base:
            labo.journal(base, 1, "ouverture-piste", "direction", parents=[], direction="egalite",
                         critere_arret="Réexaminer après deux essais.")
            base.execute("UPDATE cycles SET clos=1 WHERE id=1")
        ancien = ("piste", "CYC-0001", "--nouvelle", "--critere-arret", "Réexaminer après deux essais.")
        self.assertIsNone(self.commande(*ancien)["piste"]["portee"])
        self.commande("bilan", "CYC-0001", "stagne", "Borne ouverte.")
        suite = ("piste", "CYC-0002", "--suite-de", "CYC-0001", "--critere-arret", "Réexaminer à trois essais.")
        self.assertIn("--portee", self.commande(*suite, erreur=True))
        self.assertEqual(self.commande(*suite, "--portee", "locale")["piste"]["portee"], "locale")
        self.assertIsNone(self.commande("tableau", "CYC-0001")["piste"]["portee"])
        for numero, direction in enumerate(("egalite", "separation", "transversal"), 3):
            piste = ("piste", f"CYC-{numero:04}", "--nouvelle", "--direction", direction, "--critere-arret", "Fin.")
            self.assertIn("--portee", self.commande(*piste, erreur=True))
            self.assertIn("--obstacle-general", self.commande(*piste, "--portee", "generale", erreur=True))
            self.assertEqual(self.commande(*piste, "--portee", "locale")["piste"]["portee"], "locale")
        self.assertIn("portée générale", self.commande("bilan", "CYC-0002", "stagne", "Essai.",
                      "--effet-reste", "inchange", erreur=True))

    def test_gain_local_et_reste_entier_dans_le_bilan(self):
        piste = ("piste", "CYC-0001", "--nouvelle", "--direction", "transversal", "--portee", "generale",
                 "--critere-arret", "Réexaminer si la borne tient.", "--obstacle-general", "Borner tous les cas.")
        self.assertIn("--critere-progres", self.commande(*piste, erreur=True))
        critere = "Nombre maximal de cas ouverts sur une entrée."
        self.assertIn("--reste-avant", self.commande(*piste, "--critere-progres", critere, erreur=True))
        self.commande(*piste, "--critere-progres", critere, "--reste-avant", "5 cas")
        with pilotage.transaction(self.racine, True) as base:
            labo.depot(base, 1, "experience", "équipe", "Une sous-famille est résolue.")
        bilan = ("bilan", "CYC-0001", "avance", "Une sous-famille est résolue.", "--piece", "experience",
                 "--outil-local", "Valable sur les entrées de taille deux.")
        self.assertIn("--effet-reste", self.commande(*bilan, erreur=True))
        self.assertIn("--reste-apres", self.commande(*bilan, "--effet-reste", "inchange", erreur=True))
        self.assertIn("--reorientation", self.commande(*bilan, "--effet-reste", "inchange",
                                                       "--reste-apres", "5 cas", erreur=True))
        self.assertIsNone(self.commande("tableau", "CYC-0001")["bilan"])
        arbitrage = "Examiner directement les entrées qui atteignent la borne."
        info = self.commande(*bilan, "--effet-reste", "inchange", "--reste-apres", "5 cas",
                             "--reorientation", arbitrage)
        self.assertEqual(info["bilan"]["verdict"], "avance")
        self.assertEqual(info["bilan"]["effet_reste"], "inchange")
        self.assertEqual(info["bilan"]["critere_progres"], critere)
        self.assertEqual(info["bilan"]["reste_avant"], info["bilan"]["reste_apres"])
        self.assertEqual(info["piste"]["cycles_stagnants"], ["CYC-0001"])
        self.assertTrue(any(arbitrage in signal for signal in info["signaux"]))
        self.assertIn("a changé", self.commande(*bilan, "--effet-reste", "reduit",
                                              "--reste-apres", " 5  cas ", erreur=True))
        revision = ("bilan", "CYC-0001", "stagne", "Une autre voie est bloquée.", "--effet-reste", "reduit",
                    "--reste-apres", "4 cas")
        self.assertIn("doit citer", self.commande(*revision, erreur=True))
        with pilotage.transaction(self.racine, True) as base:
            labo.depot(base, 1, "audit", "audit", "Quatre cas au plus restent ouverts sur toute entrée.")
        avance = self.commande(*revision, "--piece", "audit")
        self.assertEqual(avance["bilan"]["effet_reste"], "reduit")
        self.assertEqual(avance["piste"]["cycles_stagnants"], [])
        self.assertEqual(avance["bilan"]["sha256"], labo.empreinte("Quatre cas au plus restent ouverts sur toute entrée."))
        with pilotage.transaction(self.racine) as base:
            self.assertEqual(len(pilotage.evenements(base, 1, "bilan-scientifique")), 2)

    def test_heritage_general_et_changement_d_objectif(self):
        critere = "Nombre de cas ouverts."
        with pilotage.transaction(self.racine, True) as base:
            pilotage.ouvrir_piste(base, 1, [], "Réexaminer après mesure.", portee="generale",
                                  obstacle_general="Fermer les cas.", critere_progres=critere, reste_avant="2")
            pilotage.bilan(base, 1, "stagne", "Cas ouverts.", None, None, effet_reste="inchange",
                           reste_apres="2", reorientation="Examiner le dernier cas.")

            def suite(numero, parents, **champs):
                pilotage.ouvrir_piste(base, numero, parents, "Réexaminer au prochain cas.", **champs)

            suite(2, [1])
            deux = pilotage.tableau(base, 2)["piste"]
            self.assertEqual((deux["portee"], deux["critere_progres"], deux["reste_avant"]),
                             ("generale", critere, "2"))
            self.assertEqual(deux["cycles_stagnants"], ["CYC-0001"])
            # Le bilan du parent peut être complété, sans altérer le critère et la mesure du descendant.
            labo.depot(base, 1, "audit", "audit", "Un seul cas ouvert.")
            pilotage.bilan(base, 1, "avance", "Un cas fermé.", "audit", None, effet_reste="reduit", reste_apres="1")
            suite(2, [1])
            self.assertEqual(len(pilotage.evenements(base, 2, "ouverture-piste")), 1)
            suite(3, [1])
            self.assertEqual(pilotage.tableau(base, 3)["piste"]["reste_avant"], "1")
            pilotage.bilan(base, 3, "stagne", "Mesure à compléter.", None, None,
                           effet_reste="indetermine", reste_apres="Mesure en cours.", reorientation="Refaire le calcul.")
            self.assertTrue(pilotage.tableau(base, 3)["signaux"])
            with self.assertRaisesRegex(ValueError, "reste-avant"):
                suite(4, [1, 3])
            suite(4, [1, 3], reste_avant="Mesure commune à établir.")
            with self.assertRaisesRegex(ValueError, "reste-avant"):
                suite(5, [1], critere_progres="Degré maximal des cas ouverts.")
            suite(5, [1], critere_progres="Degré maximal des cas ouverts.", reste_avant="3")
            suite(6, [1], portee="locale")
            with self.assertRaisesRegex(ValueError, "portee"):
                suite(7, [1, 6])
            with self.assertRaisesRegex(ValueError, "obstacle-general"):
                suite(7, [1, 6], portee="generale")
            suite(7, [1, 6], portee="locale")
            self.assertEqual(pilotage.tableau(base, 7)["piste"]["portee"], "locale")


if __name__ == "__main__":
    unittest.main()
