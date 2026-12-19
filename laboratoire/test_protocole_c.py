"""Essai à blanc du protocole 2 : C part avant la littérature, reste scellé, la phase 6 est inchangée."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import conduire
import labo
import pilotage

SCEAU = "SCEAU-C-7f3a"  # marqueur du rapport de C : il ne doit apparaître nulle part avant la phase 5


def rapport(marqueur=""):
    return "\n".join(f"## {s}\nÉlément de recette {marqueur}." for s in conduire.SECTIONS)


class ProtocoleC(unittest.TestCase):
    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        # Ce fichier éprouve le protocole 2 ; le protocole 3, devenu courant le 11 décembre 2026, a ses propres tests.
        self.cycle = conduire.moteur(self.racine, "creer", "Essai à blanc", "--protocole", "2").strip()
        self.deposer("spec", "direction")
        self.cli("avancer")

    def cli(self, commande, *args):
        return conduire.moteur(self.racine, commande, self.cycle, *args)

    def statut(self):
        return json.loads(self.cli("statut", "--json"))

    def deposer(self, genre, auteur, texte=None):
        source = self.racine / f"{genre}.md"
        source.write_text(texte if texte is not None else f"DOCUMENT-{genre}")
        return self.cli("deposer", genre, auteur, str(source))

    def planifier(self):
        h = self.cli("hypothese", "direction", "Question", str(self.racine / "spec.md")).strip()
        self.cli("classer", h, "direction", "active", "Examen de la question.")
        plan = {cle: "Motif de test." for cle in pilotage.CRITERES}
        plan.update(plafond_appels=20)
        with pilotage.transaction(self.racine, True) as base:
            pilotage.orienter(base, 1, h, plan)

    def lancer(self, budget=5, pendant=None):
        envois = {}

        def rediger(consigne, modele, fin):
            if pendant:
                pendant()
            poste = next(p for p, m in conduire.MISSIONS_PROTOCOLE[2].items() if m in consigne) \
                if any(m in consigne for m in conduire.MISSIONS_PROTOCOLE[2].values()) else \
                next(p for p, m in conduire.MISSIONS.items() if m in consigne)
            envois[poste] = consigne
            texte = rapport(SCEAU if poste == "exploration-c" else "")
            if poste == "confrontation":
                texte += "\n## Idée de C\nReprise de recherche-c."
            return texte, {"duree_s": 1, "jetons_fournisseur": None}

        with patch.object(conduire, "mission", side_effect=rediger):
            conduire.conduire(self.racine, self.cycle, budget, 1)
        return envois

    def test_c_commence_avant_la_litterature(self):
        self.assertEqual(self.statut()["protocole"], 2)
        self.assertEqual(self.statut()["anticipables"], ["exploration-c"])
        self.planifier()
        envois = self.lancer()
        # Seule C est partie : la littérature n'est pas encore remise et la phase reste 2.
        self.assertEqual(list(envois), ["exploration-c"])
        etat = self.statut()
        self.assertEqual((etat["phase"], etat["manquants"]), (2, ["litterature"]))
        self.assertIn("exploration-c", etat["depots"])
        self.assertNotIn("litterature", etat["depots"])
        self.assertIn("DOCUMENT-spec", envois["exploration-c"])
        self.assertIn("sans carnet", envois["exploration-c"])
        for absent in ("DOCUMENT-litterature", "DOCUMENT-carte"):
            self.assertNotIn(absent, envois["exploration-c"])

    def test_rapport_de_c_scelle_jusqu_a_la_confrontation(self):
        self.planifier()
        self.lancer()
        # La direction sait que le rapport est prêt, sans pouvoir le lire.
        self.assertIn("exploration-c", self.statut()["depots"])
        for phase, piece in ((2, "litterature"), (3, "carte")):
            with self.assertRaisesRegex(RuntimeError, "scellées"):
                self.cli("lire", "exploration-c")
            self.deposer(piece, "bibliotheque" if piece == "litterature" else "analyste")
            self.cli("avancer")
        # Phase 4, avant A et B : rien ne laisse passer le contenu (statut, reprise, journal, provenance, carte).
        sorties = [self.cli(c) for c in ("statut", "reprendre", "journal", "verifier")]
        sorties.append(self.cli("provenance", "exploration-c"))
        sorties += [f.read_text(errors="replace") for f in self.racine.rglob("*")
                    if f.is_file() and f.suffix in {".js", ".json", ".html", ".md"}]
        self.assertFalse([s for s in sorties if SCEAU in s])
        refus = []

        def tenter_lecture():
            if self.statut()["phase"] == 4:
                with self.assertRaisesRegex(RuntimeError, "scellées"):
                    self.cli("lire", "exploration-c")
                refus.append(True)

        envois = self.lancer(budget=2, pendant=tenter_lecture)
        self.assertEqual(set(envois), {"exploration-a", "exploration-b"})
        self.assertEqual(len(refus), 2)
        for poste in ("exploration-a", "exploration-b"):
            self.assertNotIn(SCEAU, envois[poste])
        self.assertEqual(self.statut()["phase"], 5)
        self.assertIn(SCEAU, self.cli("lire", "exploration-c"))

    def test_c_vient_d_un_autre_contexte(self):
        self.deposer("exploration-c", "agent-c", rapport())
        with self.assertRaisesRegex(RuntimeError, "indépendante"):
            self.deposer("litterature", "agent-c")
        self.deposer("litterature", "bibliotheque")
        # Une seule exploration et un seul rapport : un second texte est refusé.
        with self.assertRaisesRegex(RuntimeError, "déjà figé"):
            self.deposer("exploration-c", "agent-c", rapport("autre"))

    def test_phase_5_puis_phase_6_inchangee(self):
        self.deposer("exploration-c", "agent-c", rapport(SCEAU))
        for piece, auteur in (("litterature", "bibliotheque"), ("carte", "analyste")):
            self.deposer(piece, auteur)
            self.cli("avancer")
        for piece in ("exploration-a", "exploration-b"):
            self.deposer(piece, piece, rapport())
        self.cli("avancer")
        self.assertEqual(self.statut()["manquants"], ["recherche-c", "confrontation"])
        self.planifier()
        self.assertEqual(self.lancer(), {})  # la confrontation attend la seconde recherche
        with self.assertRaisesRegex(RuntimeError, "recherche-c"):
            self.deposer("confrontation", "direction", "## Idée de C\nTexte.")
        with self.assertRaisesRegex(RuntimeError, "Verdict"):
            self.deposer("recherche-c", "bibliotheque", "Requêtes : x.\nVerdict — peut-être\nTest — un essai.")
        self.deposer("recherche-c", "bibliotheque",
                     "Requêtes : mots de C.\nVerdict — non retrouvée après la seconde recherche\n"
                     "Test — calculer le premier cas qui la réfuterait.")
        with self.assertRaisesRegex(RuntimeError, "après la confrontation"):
            self.cli("usage-c", "direction", "retenue", "Trop tôt.")
        envois = self.lancer(budget=1)
        self.assertEqual(list(envois), ["confrontation"])
        # Ce que l'idée de C est devenue : noté après la confrontation, lu par bilan-c avec le verdict.
        self.cli("usage-c", "direction", "en partie", "Sert à la fin de la preuve.")
        self.cli("usage-c", "direction", "retenue", "Forme commune des démonstrations.")
        bilan = conduire.moteur(self.racine, "bilan-c")
        self.assertIn(f"{self.cycle} | non retrouvée après la seconde recherche | retenue | Forme commune", bilan)
        self.assertIn(SCEAU, envois["confrontation"])
        self.assertIn("non retrouvée après la seconde recherche", envois["confrontation"])
        # Phase 6 : mêmes livrables et mêmes documents qu'au protocole 1.
        etat = self.statut()
        self.assertEqual((etat["phase"], etat["manquants"]), (6, ["demonstration", "experience"]))
        _, trace = conduire.paquet(self.racine, self.cycle, "demonstration", None)
        self.assertEqual(set(trace["sources_sha256"]), {"spec", "carte", "confrontation"})
        self.assertEqual(labo.PHASES[6], labo.phases(2)[6])

    def test_cycles_ouverts_avant_restent_au_protocole_1(self):
        ancien = conduire.moteur(self.racine, "creer", "Cycle en cours", "--protocole", "1").strip()
        source = self.racine / "spec-ancien.md"
        source.write_text("DOCUMENT-spec")
        conduire.moteur(self.racine, "deposer", ancien, "spec", "direction", str(source))
        conduire.moteur(self.racine, "avancer", ancien)
        etat = json.loads(conduire.moteur(self.racine, "statut", ancien, "--json"))
        self.assertEqual((etat["protocole"], etat["anticipables"]), (1, []))
        self.assertNotIn(ancien, conduire.moteur(self.racine, "bilan-c"))
        source.write_text(rapport())
        with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
            conduire.moteur(self.racine, "deposer", ancien, "exploration-c", "agent-c", str(source))
        # Un cycle créé avant le changement n'a pas de version dans son journal : il suit le protocole 1.
        with labo.sqlite3.connect(self.racine / "08_DECISIONS" / "labo.sqlite3") as base:
            base.execute("INSERT INTO cycles(titre) VALUES('Sans version')")
            base.execute("INSERT INTO evenements(cycle,instant,nature,auteur,contenu) VALUES(3,'t','creation','d',?)",
                         (json.dumps({"titre": "Sans version"}),))
            self.assertEqual(labo.protocole(base, 3), 1)


if __name__ == "__main__":
    unittest.main()
