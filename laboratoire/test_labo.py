"""Recette des transitions, de l’aveugle et des archives, dans un dossier temporaire."""

import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from labo import controles_audites


LABO = Path(__file__).resolve().parent
SCRIPT = LABO / "labo.py"
LOCAL = LABO.parent / ".outils" / "lean-4.24.0-darwin_aarch64" / "bin" / "lean"
LEAN = os.environ.get("PNP_LEAN") or (str(LOCAL) if LOCAL.exists() else shutil.which("lean"))
CONTROLES = ("Source", "Logique", "Hypothèses", "Contre-exemple", "Formalisation", "Correspondance")


class Cycle(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.racine = Path(tmp.name)
        self.fiche = self.racine / "essai.md"
        self.fiche.write_text("Document de recette.\n")
        self.cycle = self.cli("creer", "Cycle de recette", "--protocole", "1")

    def cli(self, *args, succes=True):
        commande = [sys.executable, "-B", str(SCRIPT), "--racine", str(self.racine),
                    *map(str, args)]
        retour = subprocess.run(commande, capture_output=True, text=True)
        if succes:
            self.assertEqual(retour.returncode, 0, retour.stderr)
            return retour.stdout.rstrip("\n")
        self.assertNotEqual(retour.returncode, 0, retour.stdout)
        return retour.stderr

    def depot(self, type_, auteur, succes=True):
        return self.cli("deposer", self.cycle, type_, auteur, self.fiche, succes=succes)

    def avancer(self):
        self.cli("avancer", self.cycle)

    def pilotage(self, *arguments):
        subprocess.run([sys.executable, "-B", str(LABO / "pilotage.py"), "--racine",
                        str(self.racine), *arguments], check=True, capture_output=True)

    def test_carte_publiee_par_les_commandes_des_directions(self):
        racine = self.racine / "laboratoire"
        carte = racine / "carte"
        carte.mkdir(parents=True)
        (carte / "index.html").touch()
        (racine / "README.md").write_text("Tableau de bord de recette.")
        self.racine = racine

        def fiche_carte():
            js = (carte / "donnees.js").read_text()
            return json.loads(js.removeprefix("window.CARTE = ").removesuffix(";\n"))["cycles"][-1]

        parent = self.cli("creer", "P ≠ NP · Premier essai", "--protocole", "1")
        self.cycle = self.cli("creer", "Une nouvelle piste sur la glace", "--protocole", "1")
        self.assertEqual(fiche_carte()["phase"], 1)
        for piece in ("spec", "litterature"):
            self.depot(piece, "direction")
            self.avancer()
        self.depot("carte", "direction")
        self.assertIn("déclarer la filiation", self.cli("avancer", self.cycle, succes=False))
        self.assertEqual(fiche_carte()["phase"], 3)
        with self.assertRaises(subprocess.CalledProcessError) as refus:
            self.pilotage("piste", self.cycle, "--nouvelle", "--portee", "locale",
                          "--critere-arret", "Tester la borne.")
        self.assertIn(b"--direction", refus.exception.stderr)
        self.assertFalse(fiche_carte()["filiationDocumentee"])
        self.pilotage("piste", self.cycle, "--nouvelle", "--direction", "transversal", "--portee", "locale",
                      "--methode-de", parent, "Reprendre le comptage.", "--critere-arret", "Tester la borne.")
        self.assertEqual(fiche_carte()["direction"], "transversal")
        self.assertEqual(fiche_carte()["liens"]["1"]["type"], "methode")
        self.avancer()
        self.fiche.write_text("Rapport de recette sous scellés.")
        for poste in ("a", "b", "c"):
            self.depot("exploration-" + poste, poste)
            self.assertNotIn("Rapport de recette sous scellés.", (carte / "donnees.js").read_text())
        for pieces in ((("confrontation", "direction"),),
                       (("demonstration", "a"), ("experience", "calcul")),
                       (("critique", "contradicteur"), ("formalisation", "formaliseur")),
                       (("audit", "auditeur"),)):
            self.avancer()
            for piece, auteur in pieces:
                self.depot(piece, auteur)
        self.cli("decider", self.cycle, "direction", "abandonner", "3", "Seuil déjà atteint.")
        self.assertEqual(fiche_carte()["decision"], "abandonner")
        self.assertEqual(fiche_carte()["motifDecision"], "Seuil déjà atteint.")
        self.pilotage("bilan", self.cycle, "avance", "Résultat local.", "--piece", "audit",
                      "--conserve", "Le comptage.", "--blocage", "Le cas général reste ouvert.")
        self.assertIn("Le cas général reste ouvert.", fiche_carte()["limite"])

    def test_consignes_et_bilan_general_apres_audit(self):
        self.pilotage("piste", self.cycle, "--nouvelle", "--direction", "transversal", "--portee", "generale",
                      "--critere-arret", "Le reste ne diminue plus.", "--obstacle-general", "Borner chaque reste.",
                      "--critere-progres", "Borner un reste supplémentaire.", "--reste-avant", "Deux restes ouverts.")
        self.depot("spec", "direction")
        ouverture = self.cli("avancer", self.cycle)
        consignes = json.loads(self.cli("reprendre", self.cycle, "--json"))["consignes"]
        self.assertIn(consignes["litterature"], ouverture)
        self.assertIn("théorème connu le plus général", consignes["litterature"])
        self.assertIn("aucun antécédent", consignes["litterature"])
        for pieces in ((("litterature", "direction"),), (("carte", "direction"),),
                       tuple(("exploration-" + e, e) for e in "abc"), (("confrontation", "direction"),),
                       (("demonstration", "a"), ("experience", "calcul"))):
            for piece, auteur in pieces:
                self.depot(piece, auteur)
            ouverture = self.cli("avancer", self.cycle)
        consignes = json.loads(self.cli("statut", self.cycle, "--json"))["consignes"]
        self.assertIn(consignes["critique"], ouverture)
        self.assertIn("hypothèses du générateur", consignes["critique"])
        self.depot("critique", "contradicteur")
        self.depot("formalisation", "formaliseur")
        self.avancer()

        def consigner_bilan():
            self.pilotage("bilan", self.cycle, "stagne", "Le deuxième reste échappe à la borne.",
                          "--effet-reste", "inchange", "--reste-apres", "Deux restes ouverts.",
                          "--reorientation", "Changer la décomposition.")

        consigner_bilan()
        self.depot("audit", "auditeur")
        self.assertTrue(json.loads(self.cli("statut", self.cycle, "--json"))["bilan_general_requis"])
        self.assertIn("pilotage.py bilan", self.cli("reprendre", self.cycle))
        decision = ("decider", self.cycle, "direction", "corriger", "2", "Changer la décomposition.")
        self.assertIn("Après lecture de l’audit", self.cli(*decision, succes=False))
        consigner_bilan()
        self.assertIn("Prochaine commande : decider", self.cli("reprendre", self.cycle))
        self.cli(*decision)

    def explorer(self):
        for attendu in ("spec", "litterature", "carte"):
            self.depot(attendu, "direction")
            self.avancer()

    def attaquer(self):
        self.explorer()
        for equipe in ("a", "b", "c"):
            self.depot("exploration-" + equipe, equipe)
        self.avancer()
        self.depot("confrontation", "direction")
        self.avancer()
        self.assertIn("indépendante", self.depot("demonstration", "direction", succes=False))
        if "cible-lean" in json.loads(self.cli("statut", self.cycle, "--json"))["depots"]:
            self.assertIn("indépendante", self.depot("demonstration", "specification", succes=False))
        self.depot("demonstration", "a")
        self.depot("experience", "calcul")
        self.avancer()
        self.depot("critique", "contradicteur")
        self.depot("formalisation", "formaliseur")

    def test_explorations_scellees_et_reprise(self):
        self.assertIn("Pièces manquantes", self.cli("avancer", self.cycle, succes=False))
        self.explorer()
        self.depot("exploration-a", "a")
        self.depot("exploration-a", "a")  # nouvel envoi du même dépôt
        self.assertIn("scellées", self.cli("lire", self.cycle, "exploration-a", succes=False))
        self.assertIn("indépendante", self.depot("exploration-b", "A", succes=False))
        self.fiche.write_text("Révision non approuvée.\n")
        self.assertIn("déjà figé", self.depot("exploration-a", "a", succes=False))
        self.depot("exploration-b", "b")
        reprise = json.loads(self.cli("reprendre", self.cycle, "--json"))
        self.assertEqual(reprise["phase"], 4)
        self.assertEqual(reprise["manquants"], ["exploration-c"])
        self.depot("exploration-c", "c")
        self.avancer()
        self.assertEqual(self.cli("lire", self.cycle, "exploration-a"), "Document de recette.")

    def test_hypotheses_journal_et_separation_des_roles(self):
        hyp = self.cli("hypothese", self.cycle, "a", "Un énoncé faux", self.fiche)
        self.cli("classer", self.cycle, hyp, "critique", "rejetee", "Contre-exemple.", "--piece", self.fiche)
        self.assertIn("conservée", self.cli("classer", self.cycle, hyp, "a", "active", "Nouvelle idée",
                                           succes=False))
        self.assertIn("Contre-exemple", self.cli("journal", self.cycle))
        self.attaquer()
        self.assertIn("indépendante", self.depot("critique", "a", succes=False))
        self.avancer()
        self.assertIn("indépendante", self.depot("audit", "formaliseur", succes=False))
        self.depot("audit", "lecteur")
        self.assertIn("distincts", self.cli("decider", self.cycle, "lecteur", "corriger", "2",
                                           "Amendements", succes=False))
        self.assertIn("Lean local", self.cli("decider", self.cycle, "direction", "expertise", "4",
                                           "Pas de reçu.", succes=False))
        self.cli("decider", self.cycle, "direction", "corriger", "2", "Lemme manquant.")
        self.assertEqual(json.loads(self.cli("statut", self.cycle, "--json"))["niveau"], 2)
        self.cli("verifier", self.cycle)
        self.assertIn("Cycle clos", self.depot("audit", "lecteur", succes=False))
        with sqlite3.connect(self.racine / "08_DECISIONS" / "labo.sqlite3") as base:
            with self.assertRaises(sqlite3.IntegrityError):
                base.execute("DELETE FROM evenements")
            with self.assertRaises(sqlite3.IntegrityError):
                base.execute("UPDATE depots SET auteur='altération'")

    def test_attestation_ligne_vide_et_binaire_non_homologue(self):
        vide = "Source — OK.   \n" + "\n".join(f"{s} — OK. Essai." for s in CONTROLES[1:])
        with self.assertRaisesRegex(ValueError, "Source"):
            controles_audites(vide)
        self.attaquer()
        erreur = self.cli("controler-lean", self.cycle, "formaliseur", sys.executable,
                          self.fiche, "resultat", succes=False)
        self.assertIn("absent du manifeste", erreur)

    @unittest.skipUnless(LEAN, "Définir PNP_LEAN pour la recette avec noyau Lean 4.")
    def test_sans_cible_niveau_trois_disponible(self):
        self.attaquer()
        source = self.racine / "Cas.lean"
        source.write_text("theorem resultat : True := True.intro\n")
        self.cli("controler-lean", self.cycle, "formaliseur", LEAN, source, "resultat")
        self.avancer()
        self.fiche.write_text("\n".join(f"{s} — OK. Essai." for s in CONTROLES))
        self.depot("audit", "auditeur")
        self.assertIn("cible formelle", self.cli("decider", self.cycle, "direction", "poursuivre",
                                                "4", "Essai.", succes=False))
        self.cli("decider", self.cycle, "direction", "poursuivre", "3", "Revue effectuée.")

    @unittest.skipUnless(LEAN, "Définir PNP_LEAN pour la recette avec noyau Lean 4.")
    def test_noyau_reel_et_archive(self):
        cible_formelle = self.racine / "cible.txt"
        cible_formelle.write_text("∀ (α : Type u) (n : α), n = n\n")
        self.cli("figer-cible", self.cycle, "specification", cible_formelle)
        self.attaquer()
        self.assertIn("avant la phase", self.cli("figer-cible", self.cycle, "autre",
                                                 cible_formelle, succes=False))
        source = self.racine / "Cas.lean"
        source.write_text("axiom postulat : False\ntheorem resultat : False := postulat\n")
        def controler(succes):
            return self.cli("controler-lean", self.cycle, "formaliseur", LEAN,
                            source, "resultat", succes=succes)
        erreur = self.cli("controler-lean", self.cycle, "specification", LEAN, source,
                          "resultat", succes=False)
        self.assertIn("indépendante", erreur)
        self.assertIn("Axiomes non admis", controler(False))
        source.write_text("theorem resultat : ∀ (α : Type u) (n : α), Subsingleton α → n = n "
                          ":= by intros; rfl\n")
        self.assertIn("cible figée", controler(False))
        source.write_text("theorem resultat : ∀ (α : Type) (n : α), n = n := by intros; rfl\n")
        self.assertIn("cible figée", controler(False))
        source.write_text("theorem resultat : ∀ (α : Type u) (n : α), n = n := by intros; rfl\n")
        controler(True)
        self.avancer()
        empreinte = hashlib.sha256(cible_formelle.read_bytes()).hexdigest()
        lignes = [f"{s} — OK. Essai de recette documenté." for s in CONTROLES]
        lignes[-1] += f" Cible relue {empreinte}."
        self.fiche.write_text("\n".join(lignes) + "\n")
        self.depot("audit", "auditeur")
        self.cli("decider", self.cycle, "direction", "poursuivre", "4", "Réception de l’outil.")
        self.cli("verifier", self.cycle)
        cible = self.racine / "05_PROOFS" / "VERIFIED" / self.cycle / "preuve.lean"
        self.assertEqual(cible.read_bytes(), source.read_bytes())
        self.assertEqual((cible.parent / "cible.lean.txt").read_bytes(), cible_formelle.read_bytes())
        recu = json.loads((cible.parent / "verification.json").read_text())
        self.assertIn("sha256_cible", recu)
        cible.unlink()
        self.assertIn("Archive absente", self.cli("verifier", self.cycle, succes=False))
        self.cli("reprendre", self.cycle)
        cible.chmod(0o600)
        cible.write_text("Altération volontaire d’une copie de test.")
        self.assertIn("Archive altérée", self.cli("verifier", self.cycle, succes=False))
        self.assertIn("Archive altérée", self.cli("reprendre", self.cycle, succes=False))


if __name__ == "__main__":
    unittest.main()
