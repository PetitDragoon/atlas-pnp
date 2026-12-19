"""Publication de la carte sur des registres temporaires."""

import json
import sqlite3
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
from unittest.mock import patch

import labo
from carte import actualiser


class CarteDuRegistre(unittest.TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name).resolve() / "annexe"
        registre = self.racine / "08_DECISIONS/labo.sqlite3"
        registre.parent.mkdir(parents=True)
        self.base = sqlite3.connect(registre)
        self.addCleanup(self.base.close)
        self.base.executescript(labo.SCHEMA)
        self.carte = self.racine / "carte"
        self.carte.mkdir()
        self.destination = self.carte / "donnees.js"

    def installer_carte(self):
        (self.carte / "index.html").write_text("<title>Carte</title>", encoding="utf-8")

    def etat_publie(self):
        texte = self.destination.read_text(encoding="utf-8")
        return json.loads(texte.removeprefix("window.CARTE = ").removesuffix(";\n"))["cycles"]

    def test_fiche_sans_notice_et_publication_du_bilan(self):
        self.installer_carte()
        with self.base:
            self.base.execute("INSERT INTO cycles(titre) VALUES('P = NP · Question de clauses')")
            labo.depot(self.base, 1, "spec", "direction", "# Mandat\n\nModèle fixé. Quelle est la borne ?")
            labo.depot(self.base, 1, "exploration-c", "équipe", "Contenu scellé du test.")
            labo.journal(self.base, 1, "ouverture-piste", "direction", parents=[], critere_arret="Revoir à dix.")
        spec = self.racine / "01_PROBLEM/cycle-0001/spec.md"
        spec.parent.mkdir(parents=True)
        spec.write_text("Énoncé public.", encoding="utf-8")
        actualiser.actualiser_si_presente(self.racine)
        fiche, = self.etat_publie()
        self.assertTrue(fiche["filiationDocumentee"])
        self.assertEqual(fiche["direction"], "egalite")
        self.assertEqual(fiche["axe"], "sat")
        self.assertEqual(fiche["question"], "Quelle est la borne ?")
        self.assertEqual(fiche["critereArret"], "Revoir à dix.")
        self.assertEqual(fiche["source"], "annexe/01_PROBLEM/cycle-0001/spec.md")
        self.assertNotIn("Contenu scellé", self.destination.read_text(encoding="utf-8"))

        with self.base:
            labo.journal(self.base, 1, "bilan-scientifique", "direction", motif="Ancien constat.")
            labo.journal(self.base, 1, "bilan-scientifique", "direction",
                         motif="La borne vaut dix.", blocage="Le cas impair reste ouvert.")
            labo.journal(self.base, 1, "decision", "direction", motif="Le seuil est atteint.")
            self.base.execute("UPDATE cycles SET clos=1, niveau=3, decision='abandonner'")
        audit = self.racine / "05_PROOFS/CRITICISM/CYC-0001-audit.md"
        audit.parent.mkdir(parents=True)
        audit.write_text("Audit public.", encoding="utf-8")
        actualiser.actualiser_si_presente(self.racine)
        fiche, = self.etat_publie()
        self.assertEqual(fiche["resultat"], "La borne vaut dix.")
        self.assertEqual(fiche["limite"], "Le cas impair reste ouvert.")
        self.assertEqual(fiche["motifDecision"], "Le seuil est atteint.")
        self.assertEqual(fiche["source"], "annexe/05_PROOFS/CRITICISM/CYC-0001-audit.md")
        self.assertTrue(fiche["clos"])

    def test_filiations_en_conflit_et_prose_editoriale(self):
        self.installer_carte()
        notice = dict(id=5, parents=[1, 2, 3, 4], liens={
            "1": dict(type="suite", libelle="Ancienne suite."),
            "2": dict(type="methode", libelle="Ancienne méthode devenue suite."),
            "3": dict(type="methode", libelle="Procédure reprise."),
            "4": dict(type="methode", libelle="Ancien libellé."),
        }, question="Question de la notice.", resultat="Résultat de la notice.",
            limite="Limite de la notice.", direction="egalite", axe="sat")
        (self.carte / "recits-a.json").write_text(json.dumps([notice]), encoding="utf-8")
        with self.base:
            self.base.executemany("INSERT INTO cycles(titre) VALUES(?)", [(f"Titre {n}",) for n in range(5)])
            self.base.execute("UPDATE cycles SET clos=1, decision='poursuivre' WHERE id=5")
            labo.journal(self.base, 5, "ouverture-piste", "direction", parents=[2], direction="transversal",
                         methodes={"4": "Libellé publié."})
            labo.journal(self.base, 5, "bilan-scientifique", "direction", motif="Bilan brut.")
        actualiser.actualiser_si_presente(self.racine)
        fiche = self.etat_publie()[-1]
        self.assertEqual(fiche["parents"], [2, 3, 4])
        self.assertEqual(fiche["liens"]["2"]["type"], "suite")
        self.assertEqual(fiche["liens"]["3"]["libelle"], "Procédure reprise.")
        self.assertEqual(fiche["liens"]["4"], dict(type="methode", libelle="Libellé publié."))
        self.assertEqual(fiche["direction"], "transversal")
        self.assertEqual(fiche["axe"], "sat")
        for champ in ["question", "resultat", "limite"]:
            self.assertEqual(fiche[champ], notice[champ])

    def test_labo_nu_et_publication_idempotente(self):
        actualiser.actualiser_si_presente(self.racine)
        self.assertEqual(list(self.carte.iterdir()), [])
        self.installer_carte()
        actualiser.actualiser_si_presente(self.racine)
        avant = self.destination.stat()
        actualiser.actualiser_si_presente(self.racine)
        apres = self.destination.stat()
        self.assertEqual((avant.st_ino, avant.st_mtime_ns), (apres.st_ino, apres.st_mtime_ns))

    def test_deux_publications_ne_retablissent_pas_un_ancien_etat(self):
        self.installer_carte()
        with self.base:
            self.base.execute("INSERT INTO cycles(titre) VALUES('Premier cycle')")
        lu, debloquer, deuxieme_verrou = Event(), Event(), Event()
        ecrire = actualiser.ecrire
        verrouiller = actualiser.fcntl.flock

        def attendre_si_premiere(donnees, destination):
            if not lu.is_set():
                lu.set()
                self.assertTrue(debloquer.wait(5))
            ecrire(donnees, destination)

        def observer_le_verrou(fd, mode):
            if lu.is_set():
                deuxieme_verrou.set()
            verrouiller(fd, mode)

        with patch.object(actualiser, "ecrire", attendre_si_premiere), \
                patch.object(actualiser.fcntl, "flock", observer_le_verrou), ThreadPoolExecutor(2) as pool:
            premiere = pool.submit(actualiser.actualiser_si_presente, self.racine)
            try:
                self.assertTrue(lu.wait(5))
                with self.base:
                    self.base.execute("UPDATE cycles SET clos=1, decision='poursuivre'")
                    labo.journal(self.base, 1, "decision", "direction", motif="Décision concurrente.")
                deuxieme = pool.submit(actualiser.actualiser_si_presente, self.racine)
                self.assertTrue(deuxieme_verrou.wait(5))
            finally:
                debloquer.set()
            premiere.result()
            deuxieme.result()
        fiche, = self.etat_publie()
        self.assertTrue(fiche["clos"])
        self.assertEqual(fiche["resultat"], "Décision concurrente.")


if __name__ == "__main__":
    unittest.main()
