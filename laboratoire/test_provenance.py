"""Vérifier les reçus de dépôt et les relectures sur un laboratoire temporaire."""

from contextlib import redirect_stdout
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

import conduire
import labo
import pilotage


LABO = Path(__file__).resolve().parent


class Provenance(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.projet = Path(temp.name)
        self.racine = self.projet / "laboratoire"
        self.rapport = self.projet / "rapport.md"
        self.rapport.write_text("Document synthétique.\n", encoding="utf-8")
        self.cycle = self.cli("labo", "creer", "Essai synthétique").strip()

    def cli(self, script, *args, code=0):
        cmd = [sys.executable, "-B", str(LABO / (script + ".py")), "--racine", str(self.racine), *args]
        proc = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(proc.returncode, code, proc.stderr or proc.stdout)
        return proc.stderr if code else proc.stdout

    def recu(self, genre):
        return json.loads(self.cli("labo", "provenance", self.cycle, genre))

    def test_depot_manuel_rejouable_et_anciens_recus(self):
        args = ("labo", "deposer", self.cycle, "spec", "rédacteur", self.rapport)
        options = ("--session", "session-exemple", "--modele-rapporte", "modele-exemple")
        self.cli(*args, *options)
        self.cli(*args, *options)
        self.cli(*args)
        self.assertIn("Provenance", self.cli(*args, "--session", "autre-session", code=1))
        recu = self.recu("spec")
        self.assertEqual((recu["session"], recu["modele_rapporte"]), ("session-exemple", "modele-exemple"))
        self.assertIsNone(recu["paquet"])
        self.assertEqual(recu["sha256"], labo.empreinte(self.rapport.read_text()))
        self.cli("labo", "avancer", self.cycle)
        self.cli("labo", "deposer", self.cycle, "litterature", "rôle uniquement", self.rapport)
        ancien = self.recu("litterature")
        self.assertIsNone(ancien["session"])
        self.assertIsNone(ancien["modele_rapporte"])
        self.assertEqual(ancien["auteur"], "rôle uniquement")
        self.assertIn("2 instantanés", self.cli("labo", "verifier", self.cycle))

    def test_anciens_recus_consecutifs_et_non_ambigus_en_lecture_seule(self):
        cas = {"exploration-a": "mesure", "exploration-b": "sans-mesure", "exploration-c": "intercale",
               "demonstration": "double", "critique": "autre-auteur", "confrontation": "mauvais-poste"}
        with pilotage.transaction(self.racine, True) as base:
            for poste, scenario in cas.items():
                reserve = "autre-poste" if scenario == "mauvais-poste" else poste
                labo.journal(base, 1, "appel-reserve", "lanceur", poste=reserve, modele_demande="demandé",
                             sources_sha256={"spec": labo.empreinte("Énoncé synthétique.")})
                numero = base.execute("SELECT last_insert_rowid()").fetchone()[0]
                labo.depot(base, 1, poste, "rôle", "Ancienne pièce synthétique.")
                if scenario == "intercale":
                    labo.journal(base, 1, "checkpoint", "direction", note="Événement intermédiaire.")
                mesures = {"session": "session-rapportée", "modele_rapporte": "rapporté"} if scenario == "mesure" else {}
                auteur = "autre rôle" if scenario == "autre-auteur" else "rôle"
                labo.journal(base, 1, "appel-termine", auteur, poste=poste, reservation=numero,
                             resultat="depose", mesures=mesures)
                if scenario == "double":
                    labo.journal(base, 1, "appel-termine", auteur, poste=poste, reservation=numero,
                                 resultat="depose", mesures=mesures)
        db = self.racine / "08_DECISIONS" / "labo.sqlite3"
        avant = db.read_bytes()
        for poste, scenario in cas.items():
            with self.subTest(scenario=scenario):
                recu = self.recu(poste)
                if scenario in ("mesure", "sans-mesure"):
                    self.assertEqual(recu["liaison"], "journal-consecutif")
                    self.assertEqual(recu["paquet"]["modele_demande"], "demandé")
                    self.assertIsInstance(recu["reservation"], int)
                else:
                    self.assertIsNone(recu["paquet"])
                    self.assertIsNone(recu["reservation"])
                if scenario == "mesure":
                    self.assertEqual((recu["session"], recu["modele_rapporte"]), ("session-rapportée", "rapporté"))
                else:
                    self.assertIsNone(recu["session"])
                    self.assertIsNone(recu["modele_rapporte"])
        self.assertEqual(db.read_bytes(), avant)

    def test_lanceur_lie_recu_paquet_et_evenements_client(self):
        for genre in ("spec", "litterature", "carte"):
            self.cli("labo", "deposer", self.cycle, genre, "direction", self.rapport)
            self.cli("labo", "avancer", self.cycle)
        hyp = self.cli("labo", "hypothese", self.cycle, "direction", "Essai", self.rapport).strip()
        self.cli("labo", "classer", self.cycle, hyp, "direction", "active", "Test synthétique")
        plan = dict.fromkeys(pilotage.CRITERES, "critère synthétique")
        plan.update(plafond_appels=1, modeles={"exploration-a": "modele-demande"})
        with pilotage.transaction(self.racine, True) as base:
            pilotage.orienter(base, 1, hyp, plan)

        def faux_client(commande, **options):
            sortie = Path(commande[commande.index("-o") + 1])
            sortie.write_text("\n".join(f"## {titre}\nTexte fictif." for titre in conduire.SECTIONS))
            client = Mock(returncode=0)
            evenements = [
                {"type": "thread.started", "thread_id": "session-exemple"},
                {"type": "turn.completed", "model": "modele-rapporte", "usage": {"input_tokens": 12}},
            ]
            client.communicate.return_value = ("\n".join(map(json.dumps, evenements)), "")
            return client

        mission = conduire.mission

        def mission_locale(consigne, modele, fin):
            with patch.object(conduire.subprocess, "Popen", side_effect=faux_client):
                return mission(consigne, modele, fin)

        with patch.object(conduire, "mission", side_effect=mission_locale), redirect_stdout(io.StringIO()):
            conduire.conduire(self.racine, self.cycle, 1, 1)
        recu = self.recu("exploration-a")
        self.assertEqual((recu["session"], recu["modele_rapporte"]), ("session-exemple", "modele-rapporte"))
        self.assertIsInstance(recu["reservation"], int)
        paquet = recu["paquet"]
        self.assertEqual(paquet["modele_demande"], "modele-demande")
        self.assertEqual(set(paquet["sources_sha256"]), {"spec", "litterature"})
        self.assertEqual(paquet["sources_sha256"]["spec"], self.recu("spec")["sha256"])
        self.assertIn("scellées", self.cli("labo", "lire", self.cycle, "exploration-a", code=1))

    def test_mesures_absentes_ambigues_et_texte_du_rapport(self):
        evenements = [{"type": "item.completed", "thread_id": "ignoré", "model": "ignoré"}]
        mesures = conduire.mesures_client("[]\ninvalide\n" + json.dumps(evenements[0]))
        self.assertIsNone(mesures["modele_rapporte"])
        self.assertIsNone(mesures["session"])
        for nom in ("un", "deux"):
            evenements.extend([{"type": "thread.started", "thread_id": nom},
                               {"type": "turn.completed", "model": nom, "usage": {"input_tokens": 2}}])
        mesures = conduire.mesures_client("\n".join(map(json.dumps, evenements)))
        self.assertIsNone(mesures["session"])
        self.assertIsNone(mesures["modele_rapporte"])
        self.assertEqual(mesures["jetons_fournisseur"], {"input_tokens": 4})

    def test_sessions_identiques_sous_signatures_distinctes(self):
        for genre in ("spec", "litterature", "carte"):
            self.cli("labo", "deposer", self.cycle, genre, "direction", self.rapport)
            self.cli("labo", "avancer", self.cycle)
        cmd = ("labo", "deposer", self.cycle)
        self.cli(*cmd, "exploration-a", "rôle A", self.rapport, "--session", "session-commune")
        erreur = self.cli(*cmd, "exploration-b", "rôle B", self.rapport, "--session", "session-commune", code=1)
        self.assertIn("même session", erreur)
        self.assertIn("Dépôt absent", self.cli("labo", "provenance", self.cycle, "exploration-b", code=1))
        self.cli(*cmd, "exploration-b", "rôle B", self.rapport, "--session", "autre-session")
        self.cli(*cmd, "exploration-c", "rôle C", self.rapport)
        self.assertIsNone(self.recu("exploration-c")["session"])

    def test_relecture_versionnee_sans_promotion(self):
        fiche = self.projet / "saisie.json"
        q = dict(statut="inconnu", auteur="auteur synthétique", justification="À vérifier.", pieces=["rapport.md"])
        essai = dict(cycle=self.cycle, domaine="Domaine synthétique.", enonce="Énoncé de test.", qualification=q)
        fiche.write_text(json.dumps(essai))
        self.cli("affirmations", "creer", "C-001", fiche)
        preuve = labo.empreinte(self.rapport.read_text())
        self.rapport.write_text("Autre version de travail.\n")
        seconde_preuve = labo.empreinte(self.rapport.read_text())
        fiche.write_text(json.dumps(q))
        self.cli("affirmations", "qualifier", "C-001", "1", fiche)
        with pilotage.transaction(self.racine, True) as base:
            base.execute("UPDATE cycles SET clos=1,niveau=3,phase=8,decision='poursuivre' WHERE id=1")
        statut = self.cli("labo", "statut", self.cycle, "--json")
        compte_rendu = self.projet / "relecture.md"
        compte_rendu.write_text("Compte rendu synthétique.\n")
        avis = ("humain", "lectrice déclarée", "Une hypothèse manque.", "relecture.md")
        cmd = ("affirmations", "relire", "C-001@1")
        self.assertIn("pièce figée", self.cli(*cmd, seconde_preuve, *avis, code=1))
        self.assertIn("absente", self.cli(*cmd, preuve, *avis[:-1], "inexistant.md", code=1))
        self.cli(*cmd, preuve, *avis)
        self.cli(*cmd, preuve, *avis)
        h = json.loads(self.cli("affirmations", "historique", "C-001"))
        premiere, seconde = h["versions"]
        self.assertEqual((premiere["statut"], seconde["statut"], seconde["relectures"]), ("inconnu", "inconnu", []))
        self.assertEqual(len(premiere["relectures"]), 1)
        relecture = premiere["relectures"][0]
        self.assertEqual((relecture["origine"], relecture["auteur"], relecture["resultat"]), avis[:3])
        self.assertEqual(relecture["preuve_sha256"], preuve)
        self.assertEqual((relecture["affirmation"], relecture["revision"]), ("C-001", 1))
        compte_rendu.write_text("Modifié ensuite.\n")
        self.assertEqual(self.cli("affirmations", "lire-piece", relecture["piece"]["sha256"]), "Compte rendu synthétique.\n")
        self.assertIn("Relecture de C-001@1", (self.racine / "04_HYPOTHESES/CLAIM_LEDGER.md").read_text())
        self.assertEqual(self.cli("labo", "statut", self.cycle, "--json"), statut)
        self.cli("affirmations", "verifier")


if __name__ == "__main__":
    unittest.main()
