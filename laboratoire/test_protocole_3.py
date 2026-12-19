"""Protocole 3, mobilisation exceptionnelle et utilité de la mémoire, dans un laboratoire temporaire.

Aucun de ces tests n'ouvre la base réelle : chaque test crée sa racine dans un dossier temporaire
et la passe à labo.py par --racine.
"""

from contextlib import contextmanager
import json
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import conduire
import labo
import pilotage

SCEAU_P = "SCEAU-PROPOSITIONS-41b9"  # marqueur des propositions : il ne doit jamais atteindre C


@contextmanager
def ouvrir(chemin):
    base = sqlite3.connect(chemin)
    try:
        with base:
            yield base
    finally:
        base.close()


def propositions(n=10, apostrophe="’", marqueur=SCEAU_P, sauf=None, vide=None):
    blocs = []
    for k in range(1, n + 1):
        champs = {c: f"{c} de P{k} {marqueur}" for c in labo.CHAMPS_PROPOSITION}
        lignes = [f"### P{k} — Idée {k}"]
        for c, contenu in champs.items():
            if (k, c) == sauf:
                continue
            nom = c.replace("'", apostrophe)
            lignes.append(f"{nom} —" if (k, c) == vide else f"{nom} — {contenu}")
        blocs.append("\n".join(lignes))
    return "Préambule libre.\n\n" + "\n\n".join(blocs) + "\n"


def recuperation(sauf=None, vide=None):
    parties = []
    for r in labo.RUBRIQUES_RECUPERATION:
        if r == sauf:
            continue
        parties.append(f"## {r}\n" + ("" if r == vide else "aucun"))
    return "\n\n".join(parties) + "\n"


def rapport(marqueur=""):
    return "\n".join(f"## {s}\nÉlément de recette {marqueur}." for s in conduire.SECTIONS)


class Base(unittest.TestCase):
    protocole = None

    def setUp(self):
        dossier = TemporaryDirectory()
        self.addCleanup(dossier.cleanup)
        self.racine = Path(dossier.name)
        options = ("--protocole", str(self.protocole)) if self.protocole else ()
        self.cycle = conduire.moteur(self.racine, "creer", "Essai du protocole", *options).strip()
        self.deposer("spec", "direction", "DOCUMENT-spec")
        self.cli("avancer")

    def cli(self, commande, *args, cycle=True):
        return conduire.moteur(self.racine, commande, *((self.cycle,) if cycle else ()), *args)

    def statut(self):
        return json.loads(self.cli("statut", "--json"))

    def deposer(self, genre, auteur, texte=None):
        source = self.racine / f"{genre}-{auteur}.md"
        source.write_text(texte if texte is not None else f"DOCUMENT-{genre}")
        return self.cli("deposer", genre, auteur, str(source))

    def jusqu_a_la_phase_5(self, avec_propositions=True):
        if avec_propositions:
            self.deposer("propositions-1", "generateur-1", propositions())
        self.deposer("exploration-c", "agent-c", rapport())
        self.deposer("litterature", "bibliotheque")
        self.cli("avancer")
        self.deposer("carte", "analyste")
        self.cli("avancer")
        self.deposer("exploration-a", "agent-a", rapport())
        self.deposer("exploration-b", "agent-b", rapport())
        self.cli("avancer")
        self.deposer("recherche-c", "bibliotheque",
                     "Requêtes : mots de C.\nVerdict — non retrouvée après la seconde recherche\nTest — un cas.")


class Protocole3(Base):
    def test_protocole_courant_et_facultatifs_annonces(self):
        self.assertEqual(labo.PROTOCOLE_COURANT, 3)
        etat = self.statut()
        self.assertEqual(etat["protocole"], 3)
        self.assertEqual(etat["anticipables"], ["exploration-c"])
        self.assertEqual(etat["facultatifs"], list(labo.PROPOSITIONS))
        texte = self.cli("statut")
        self.assertIn("Facultatif avant la phase 4, jamais lu par C : propositions-1", texte)
        # Les phases 6 à 8 et la phase 5 obligatoire sont celles du protocole 2.
        self.assertEqual(labo.phases(3), labo.phases(2))

    def test_forme_des_propositions(self):
        refus = {
            "de 10 à 20": propositions(9),
            "de 10 à 20 ": propositions(21),
            "Mécanisme": propositions(sauf=(4, "Mécanisme")),
            "est vide": propositions(vide=(7, "Hypothèse décisive")),
            "numéro distinct": propositions().replace("### P2 ", "### P1 "),
        }
        for motif, texte in refus.items():
            with self.subTest(motif=motif), self.assertRaisesRegex(RuntimeError, motif.strip()):
                self.deposer("propositions-1", "generateur-1", texte)
        # Apostrophe droite ou typographique, puces et gras admis ; 20 propositions au plus.
        self.deposer("propositions-1", "generateur-1", propositions(10, apostrophe="'"))
        gras = propositions(20).replace("Transformation —", "- **Transformation** —")
        self.deposer("propositions-2", "generateur-2", gras)
        self.assertEqual(self.statut()["facultatifs"], ["propositions-3"])

    def test_propositions_aux_phases_2_et_3_seulement(self):
        ancien = conduire.moteur(self.racine, "creer", "Phase 1").strip()
        source = self.racine / "p.md"
        source.write_text(propositions())
        with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
            conduire.moteur(self.racine, "deposer", ancien, "propositions-1", "generateur-1", str(source))
        self.deposer("exploration-c", "agent-c", rapport())
        self.deposer("litterature", "bibliotheque")
        self.cli("avancer")
        self.deposer("propositions-1", "generateur-1", propositions())  # phase 3
        self.deposer("carte", "analyste")
        self.cli("avancer")
        self.assertEqual(self.statut()["facultatifs"], [])
        with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
            self.deposer("propositions-2", "generateur-2", propositions())
        with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
            self.deposer("recuperation", "lecteur", recuperation())
        # Facultatives : le cycle passe en phase 4 sans elles (ici, avec un seul générateur).
        self.assertEqual(self.statut()["phase"], 4)

    def test_auteurs_distincts_de_c_et_entre_generateurs(self):
        self.deposer("propositions-1", "generateur-1", propositions())
        with self.assertRaisesRegex(RuntimeError, "indépendante"):
            self.deposer("propositions-2", "Generateur-1", propositions())
        with self.assertRaisesRegex(RuntimeError, "indépendante"):
            self.deposer("exploration-c", "generateur-1", rapport())
        self.deposer("exploration-c", "agent-c", rapport())
        with self.assertRaisesRegex(RuntimeError, "indépendante"):
            self.deposer("propositions-2", "agent-c", propositions())
        self.deposer("propositions-2", "generateur-2", propositions())

    def test_c_ne_lit_jamais_les_propositions(self):
        self.deposer("propositions-1", "generateur-1", propositions())
        # Avant le rapport de C : aucune lecture des propositions, par personne.
        with self.assertRaisesRegex(RuntimeError, "jamais les propositions"):
            self.cli("lire", "propositions-1")
        # Le lanceur ne transmet à C que l'énoncé, même quand des propositions sont déposées.
        h = self.cli("hypothese", "direction", "Question", str(self.racine / "spec-direction.md")).strip()
        self.cli("classer", h, "direction", "active", "Examen.")
        plan = {cle: "Motif de test." for cle in pilotage.CRITERES}
        plan.update(plafond_appels=20)
        with pilotage.transaction(self.racine, True) as base:
            pilotage.orienter(base, 1, h, plan)
        envois = {}

        def rediger(consigne, modele, fin):
            envois["exploration-c"] = consigne
            return rapport(), {"duree_s": 1, "jetons_fournisseur": None}

        with patch.object(conduire, "mission", side_effect=rediger):
            conduire.conduire(self.racine, self.cycle, 5, 1)
        self.assertEqual(list(envois), ["exploration-c"])
        self.assertIn("DOCUMENT-spec", envois["exploration-c"])
        self.assertNotIn(SCEAU_P, envois["exploration-c"])
        self.assertNotIn("propositions", envois["exploration-c"])
        auteur_c = f"Codex-{self.cycle}-exploration-c"
        # Après le rapport de C : lecture permise à la direction, toujours refusée à l'auteur de C.
        self.assertIn(SCEAU_P, self.cli("lire", "propositions-1", "--lecteur", "direction"))
        with self.assertRaisesRegex(RuntimeError, "jamais les propositions"):
            self.cli("lire", "propositions-1", "--lecteur", auteur_c.upper())
        # Aucun dossier de C ne peut contenir de propositions, à aucun protocole.
        for version in labo.PROTOCOLES:
            self.assertFalse(set(conduire.dossiers(version, "exploration-c", labo.PROPOSITIONS)) & set(labo.PROPOSITIONS))
        with patch.dict(conduire.DOSSIERS, {"exploration-c": ("spec", "propositions-1")}):
            with self.assertRaisesRegex(ValueError, "jamais transmises à C"):
                conduire.dossiers(3, "exploration-c")

    def test_recuperation_exigee_par_la_confrontation_si_propositions(self):
        self.jusqu_a_la_phase_5()
        self.assertEqual(self.statut()["manquants"], ["recuperation", "confrontation"])
        self.assertIn("## Lemme récupérable", self.cli("statut"))
        with self.assertRaisesRegex(RuntimeError, "recuperation"):
            self.deposer("confrontation", "direction", "## Idée de C\nTexte.")
        for motif, texte in (("Combinaison de deux échecs", recuperation(sauf="Combinaison de deux échecs")),
                             ("est vide", recuperation(vide="Lemme récupérable"))):
            with self.subTest(motif=motif), self.assertRaisesRegex(RuntimeError, motif):
                self.deposer("recuperation", "lecteur", texte)
        for auteur in ("agent-a", "agent-b", "agent-c", "generateur-1"):
            with self.subTest(auteur=auteur), self.assertRaisesRegex(RuntimeError, "indépendante"):
                self.deposer("recuperation", auteur, recuperation())
        self.deposer("recuperation", "lecteur", recuperation())
        self.assertEqual(self.statut()["manquants"], ["confrontation"])
        # Le lanceur transmet la récupération à la confrontation.
        self.assertIn("recuperation", conduire.dossiers(3, "confrontation", self.statut()["depots"]))
        self.deposer("confrontation", "direction", "## Idée de C\nTexte.")
        self.cli("avancer")
        self.assertEqual(self.statut()["manquants"], ["demonstration", "experience"])

    def test_recuperation_facultative_sans_propositions_et_avant_confrontation(self):
        self.jusqu_a_la_phase_5(avec_propositions=False)
        etat = self.statut()
        self.assertEqual((etat["manquants"], etat["facultatifs"]), (["confrontation"], ["recuperation"]))
        self.assertNotIn("recuperation", conduire.dossiers(3, "confrontation", etat["depots"]))
        self.deposer("confrontation", "direction", "## Idée de C\nTexte.")
        self.assertEqual(self.statut()["facultatifs"], [])
        with self.assertRaisesRegex(RuntimeError, "avant la confrontation"):
            self.deposer("recuperation", "lecteur", recuperation())


class Protocole2Inchange(Base):
    protocole = 2

    def test_aucun_depot_du_protocole_3(self):
        etat = self.statut()
        self.assertEqual(etat["protocole"], 2)
        self.assertNotIn("facultatifs", etat)
        self.assertNotIn("Facultatif", self.cli("statut"))
        with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
            self.deposer("propositions-1", "generateur-1", propositions())
        self.jusqu_a_la_phase_5(avec_propositions=False)
        etat = self.statut()
        self.assertEqual(etat["manquants"], ["confrontation"])
        self.assertNotIn("facultatifs", etat)
        with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
            self.deposer("recuperation", "lecteur", recuperation())
        self.assertEqual(conduire.dossiers(2, "confrontation", etat["depots"]),
                         conduire.DOSSIERS_PROTOCOLE[2]["confrontation"])
        # Les contrôles de forme du protocole 3 ne s'appliquent pas : une confrontation sans récupération passe.
        self.deposer("confrontation", "direction", "## Idée de C\nTexte.")
        self.assertEqual(self.cli("statut").splitlines()[-1], "Dépôts requis présents. Prochaine commande : avancer.")


class Protocole1Inchange(Base):
    protocole = 1

    def test_aucun_depot_des_protocoles_2_et_3(self):
        etat = self.statut()
        self.assertEqual((etat["protocole"], etat["anticipables"]), (1, []))
        self.assertNotIn("facultatifs", etat)
        for genre, texte in (("propositions-1", propositions()), ("exploration-c", rapport())):
            with self.assertRaisesRegex(RuntimeError, "ne correspond pas"):
                self.deposer(genre, "quelqu-un", texte)
        self.assertEqual(self.cli("statut").splitlines()[1], "À déposer : litterature")
        self.assertEqual(labo.phases(1), labo.PHASES)


class Mobilisation(Base):
    def proposer(self, *args, critere="obstacle collectif réduit", budget="200000", cycle=None):
        cible = (cycle or self.cycle,)
        return conduire.moteur(self.racine, "mobilisation", *cible, "direction", "--critere", critere,
                               "--objectif", "Lever le lemme 3.", "--budget", budget,
                               "--arret", "Arrêter si le lemme 3 résiste à deux attaques.", *args)

    def test_liste_fermee_et_budget(self):
        with self.assertRaises(RuntimeError):
            self.proposer(critere="intuition forte")
        with self.assertRaisesRegex(RuntimeError, "strictement positif"):
            self.proposer(budget="0")
        with self.assertRaises(RuntimeError):
            self.proposer(budget="beaucoup")
        self.assertIn("Aucune mobilisation", self.cli("mobilisations", cycle=False))

    def test_une_seule_mobilisation_ouverte(self):
        second = conduire.moteur(self.racine, "creer", "Autre cycle").strip()
        self.assertIn("MOB-0001 proposée", self.proposer())
        with self.assertRaisesRegex(RuntimeError, "attend déjà"):
            self.proposer()
        with self.assertRaisesRegex(RuntimeError, "distinct"):
            self.cli("mobilisation-decision", "direction", "accordee", "Même auteur.")
        with self.assertRaises(RuntimeError):
            self.cli("mobilisation-decision", "auteur-du-carnet", "peut-etre", "Hors liste.")
        self.assertIn("accordée", self.cli("mobilisation-decision", "auteur-du-carnet", "accordee", "Critère tenu."))
        self.proposer(critere="théorème devenu applicable", cycle=second)
        with self.assertRaisesRegex(RuntimeError, "déjà accordée et ouverte"):
            conduire.moteur(self.racine, "mobilisation-decision", second, "auteur-du-carnet", "accordee", "Second.")
        with self.assertRaisesRegex(RuntimeError, "Aucune mobilisation accordée"):
            conduire.moteur(self.racine, "mobilisation-cloture", second, "direction", "Rien à clore.")
        self.assertIn("close", self.cli("mobilisation-cloture", "direction", "Lemme 3 levé, voir la démonstration."))
        conduire.moteur(self.racine, "mobilisation-decision", second, "auteur-du-carnet", "accordee", "Second.")
        self.proposer()
        self.cli("mobilisation-decision", "auteur-du-carnet", "refusee", "Budget trop élevé.")
        liste = self.cli("mobilisations", cycle=False)
        self.assertIn(f"MOB-0001 | {self.cycle} | close | obstacle collectif réduit | 200000", liste)
        self.assertIn("MOB-0002 | CYC-0002 | accordée | théorème devenu applicable", liste)
        self.assertIn("MOB-0003 | CYC-0001 | refusée", liste)
        natures = [json.loads(l)["nature"] for l in self.cli("journal").splitlines()]
        for nature in ("mobilisation-proposee", "mobilisation-decision", "mobilisation-cloture"):
            self.assertIn(nature, natures)
        # La base elle-même refuse deux mobilisations accordées.
        with ouvrir(self.racine / "08_DECISIONS" / "labo.sqlite3") as base:
            with self.assertRaises(sqlite3.IntegrityError):
                base.execute("UPDATE mobilisations SET statut='accordée' WHERE id=3")
            with self.assertRaises(sqlite3.DatabaseError):
                base.execute("DELETE FROM mobilisations WHERE id=1")
            with self.assertRaises(sqlite3.DatabaseError):
                base.execute("UPDATE mobilisations SET budget=1 WHERE id=1")


class MemoireUtile(Base):
    def noter(self, niveau="transfert démontré", effet="a modifié une démonstration", cycle=None):
        return conduire.moteur(self.racine, "memoire-utile", cycle or self.cycle, "direction",
                               "--fiche", "2026-12-03-resolution-these-de-tate.md", "--requete", "dualité locale",
                               "--niveau", niveau, "--effet", effet, "--piece", "depot:CYC-0001/demonstration")

    def test_listes_fermees_et_bilan(self):
        for niveau, effet in (("intuition", "aucun effet"), ("analogie plausible", "a tout changé")):
            with self.subTest(niveau=niveau), self.assertRaisesRegex(RuntimeError, "parmi"):
                self.noter(niveau, effet)
        self.noter()
        self.noter("transfert décisif", "a changé une décision de recherche")
        self.noter("analogie plausible", "a permis d’appliquer un théorème extérieur")  # apostrophe typographique
        bilan = self.cli("bilan-memoire", cycle=False)
        self.assertIn(f"{self.cycle} · 3 usage(s) de la mémoire", bilan)
        self.assertIn("transfert décisif 1", bilan)
        self.assertIn("a permis d'appliquer un théorème extérieur 1", bilan)
        self.assertIn("Total · 3 usage(s) sur 1 cycle(s)", bilan)
        self.assertIn("proximité sémantique 0", bilan)  # le total montre toutes les valeurs
        with ouvrir(self.racine / "08_DECISIONS" / "labo.sqlite3") as base:
            with self.assertRaises(sqlite3.DatabaseError):
                base.execute("UPDATE memoire_utile SET niveau='transfert décisif'")

    def test_idee_de_c_seulement_apres_le_bon_verdict(self):
        with self.assertRaisesRegex(RuntimeError, "recherche-c absente"):
            self.cli("idee-c-absente", "direction", "Codage par graphes d’expansion.")
        self.deposer("exploration-c", "agent-c", rapport())
        self.deposer("litterature", "bibliotheque")
        self.cli("avancer")
        self.deposer("carte", "analyste")
        self.cli("avancer")
        self.deposer("exploration-a", "agent-a", rapport())
        self.deposer("exploration-b", "agent-b", rapport())
        self.cli("avancer")
        self.deposer("recherche-c", "bibliotheque", "Requêtes : x.\nVerdict — déjà dans le carnet\nTest — un cas.")
        with self.assertRaisesRegex(RuntimeError, "déjà dans le carnet"):
            self.cli("idee-c-absente", "direction", "Codage par graphes d’expansion.")
        autre = conduire.moteur(self.racine, "creer", "Autre").strip()
        with ouvrir(self.racine / "08_DECISIONS" / "labo.sqlite3") as base:
            base.row_factory = sqlite3.Row
            base.execute("UPDATE cycles SET phase=5 WHERE id=2")
            labo.depot(base, 2, "recherche-c", "bibliotheque",
                       "Verdict — non retrouvée après la seconde recherche\nTest — un cas.")
        conduire.moteur(self.racine, "idee-c-absente", autre, "direction", "Codage par graphes d’expansion.")
        bilan = self.cli("bilan-memoire", cycle=False)
        self.assertIn("CYC-0002 · 0 usage(s) de la mémoire", bilan)
        self.assertIn("    - Codage par graphes d’expansion.", bilan)
        self.assertIn("Idées de C absentes du carnet : 1", bilan.split("Total")[1])


class Migration(unittest.TestCase):
    def test_schema_additif_et_idempotent(self):
        tables_anciennes = ("cycles", "depots", "evenements", "hypotheses")
        with TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "labo.sqlite3"
            with ouvrir(chemin) as base:
                # Base au schéma d'avant le 11 décembre : seulement les quatre tables d'origine.
                base.executescript(labo.SCHEMA)
                for table in ("mobilisations", "memoire_utile", "idees_c_absentes"):
                    base.execute(f"DROP TABLE {table}")
                base.execute("INSERT INTO cycles(titre) VALUES('Ancien')")
                labo.journal(base, 1, "creation", "direction", titre="Ancien", protocole=2)
            for _ in range(2):
                with ouvrir(chemin) as base:
                    base.executescript(labo.SCHEMA)
            with ouvrir(chemin) as base:
                tables = {r[0] for r in base.execute("SELECT name FROM sqlite_master WHERE type='table'")}
                self.assertTrue(set(tables_anciennes) | {"mobilisations", "memoire_utile", "idees_c_absentes"} <= tables)
                self.assertEqual(base.execute("SELECT titre FROM cycles").fetchone()[0], "Ancien")
                self.assertEqual(labo.protocole(base, 1), 2)
                self.assertEqual(base.execute("PRAGMA integrity_check").fetchone()[0], "ok")


if __name__ == "__main__":
    unittest.main()
