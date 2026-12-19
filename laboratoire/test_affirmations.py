"""Vérifier la CLI, l’historique, les témoins et la migration sur des copies temporaires."""

import hashlib
import json
from contextlib import closing, contextmanager
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

import affirmations as registre
import labo


LABO = Path(__file__).resolve().parent


@contextmanager
def connexion(chemin):
    with closing(sqlite3.connect(chemin, uri=True)) as base, base:
        yield base


class Registre(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.projet = Path(temp.name)
        self.racine = self.projet / "laboratoire"
        self.dossier = self.racine / "08_DECISIONS"
        self.dossier.mkdir(parents=True)
        self.db = self.dossier / "labo.sqlite3"
        with connexion(self.db) as base:
            base.executescript(labo.SCHEMA)
            base.execute("INSERT INTO cycles(titre,phase) VALUES ('essai',4)")
            base.execute("INSERT INTO hypotheses(cycle,titre,auteur,origine,etat) "
                         "VALUES (1,'H','direction','spécification','active')")
            base.execute("INSERT INTO depots VALUES (1,'exploration-a','A','scellé',?)", (labo.empreinte("scellé"),))
        self.source = self.projet / "calcul.txt"
        self.source.write_text("Calcul initial.\n", encoding="utf-8")
        self.qualification = dict(auteur="lecteur", statut="inconnu", justification="À examiner.",
                                  pieces=["calcul.txt"])
        self.fiche = dict(enonce="P(x) vaut pour tout x.", domaine="Entiers naturels.", cycle="CYC-0001",
                          qualification=self.qualification)
        self.qrefute = self.qualification | dict(
            statut="refute", echec={"temoin": "x=0", "motif": "P(0) est faux.", "cause": "contre-exemple",
            "detecteur": "lecteur indépendant", "portee": "Le quantificateur inclut zéro.",
            "reexamen": "Étudier le domaine des entiers strictement positifs."})

    def cli(self, *args, attendu=0):
        commande = [sys.executable, "-B", str(LABO / "affirmations.py"), "--racine", str(self.racine), *args]
        proc = subprocess.run(commande, capture_output=True, text=True)
        self.assertEqual(proc.returncode, attendu, proc.stderr or proc.stdout)
        return proc.stderr if attendu else proc.stdout

    def fichier(self, objet):
        chemin = self.projet / "saisie.json"
        chemin.write_text(json.dumps(objet), encoding="utf-8")
        return str(chemin)

    def creer(self, ident="C-001", fiche=None, attendu=0):
        return self.cli("creer", ident, self.fichier(self.fiche if fiche is None else fiche), attendu=attendu)

    def qualifier(self, fiche, depuis=1, attendu=0):
        return self.cli("qualifier", "C-001", str(depuis), self.fichier(fiche), attendu=attendu)

    def test_notice_hors_cycle_et_integrite_binaire(self):
        self.creer()
        dossier = self.racine / "04_HYPOTHESES/hors-cycle"
        dossier.mkdir()
        pdf = self.projet / "article.pdf"
        pdf.write_bytes(b"%PDF-1.7\n%\xff")
        notice = dict(date="2026-12-19", notice=self.source.name,
                      pieces={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.source, pdf)},
                      affirmations=[dict(id="HC-TEST-A", enonce="Résultat local.",
                                         portee="Relecture interne.", pieces=[pdf.name])])
        fichier = dossier / "test.json"
        fichier.write_text(json.dumps(notice), encoding="utf-8")
        self.cli("exporter")
        self.assertIn("HC-TEST-A", self.cli("lister"))
        self.assertIsNone(json.loads(self.cli("historique", "HC-TEST-A"))["cycle"])
        self.assertIn("1 affirmations, 1 qualifications", self.cli("verifier"))
        with connexion(self.db) as base:
            self.assertEqual(base.execute("SELECT COUNT(*) FROM cycles").fetchone()[0], 1)
        pdf.write_bytes(b"autre")
        self.assertIn("modifiée", self.cli("verifier", attendu=1))
        notice["pieces"]["../ailleurs"] = "0" * 64
        fichier.write_text(json.dumps(notice), encoding="utf-8")
        self.assertIn("interdit", self.cli("exporter", attendu=1))

    def test_six_statuts_et_justificatifs(self):
        for i, statut in enumerate(registre.STATUTS, 1):
            with self.subTest(statut=statut):
                q = self.qualification | {"statut": statut}
                if statut == "etabli":
                    self.assertIn("référence", self.creer(fiche=self.fiche | {"qualification": q}, attendu=1))
                    q["reference"] = "Article et numéro de théorème."
                if statut == "refute":
                    q = self.qrefute
                self.creer(f"C-{i:03d}", self.fiche | {"qualification": q})
        self.assertIn("6 affirmations", self.cli("verifier"))
        sans_detecteur = self.qrefute["echec"].copy()
        del sans_detecteur["detecteur"]
        self.assertIn("detecteur", self.creer("C-007", self.fiche | {
            "qualification": self.qrefute | {"echec": sans_detecteur}}, attendu=1))
        self.assertIn("exige", self.creer("C-007", self.fiche | {
            "qualification": self.qrefute | {"statut": "inconnu"}}, attendu=1))
        self.assertIn("inconnue", self.cli("historique", "C-007", attendu=1))

    def test_dependances_propagation_et_cycle(self):
        for i in (1, 2, 3):
            self.creer(f"C-00{i}", self.fiche | {"enonce": f"P{i}"})
        self.cli("dependre", "C-002@1", "C-001@1", "lecteur", "reprend le lemme")
        self.cli("dependre", "C-003@1", "C-002@1", "lecteur", "applique le théorème")
        self.assertIn("circulaire", self.cli("dependre", "C-001@1", "C-003@1", "lecteur", "boucle", attendu=1))
        self.assertIn("elle-même", self.cli("dependre", "C-001@1", "C-001@1", "lecteur", "soi", attendu=1))
        self.assertIn("déjà", self.cli("dependre", "C-002@1", "C-001@1", "lecteur", "bis", attendu=1))
        rapport = json.loads(self.cli("dependances", "C-003"))
        self.assertEqual([x["id"] for x in rapport["amont"]], ["C-002", "C-001"])
        self.assertEqual([x["id"] for x in json.loads(self.cli("dependances", "C-001"))["aval"]], ["C-002", "C-003"])
        self.assertIn("Aucune", self.cli("fragiles"))
        self.qualifier(self.qrefute)
        fragiles = json.loads(self.cli("fragiles"))
        self.assertEqual([f["id"] for f in fragiles], ["C-002", "C-003"])
        self.assertIn("S’appuie sur", (self.racine / "04_HYPOTHESES" / "CLAIM_LEDGER.md").read_text())
        self.assertIn("affirmations", self.cli("verifier"))

    def test_refutation_revision_et_vue(self):
        self.creer()
        self.creer()
        self.qualifier(self.qrefute)
        self.qualifier(self.qrefute)
        self.assertIn("périmée", self.qualifier(self.qualification, attendu=1))
        self.assertIn("Réfutation conservée", self.qualifier(self.qualification, depuis=2, attendu=1))
        self.assertIn("déjà attribué", self.creer(fiche=self.fiche | {"enonce": "Q(x)"}, attendu=1))
        self.assertIn("origine absente", self.creer("C-002", self.fiche | {"origine": "C-001@3"}, attendu=1))
        self.creer("C-002", self.fiche | {"origine": "C-001@2", "domaine": "Entiers strictement positifs."})
        ent = json.loads(self.cli("historique", "C-001"))
        self.assertEqual([q["revision"] for q in ent["versions"]], [1, 2])
        historique = json.loads(self.cli("historique", "C-002"))
        self.assertEqual((historique["origine"], historique["revision_origine"]), ("C-001", 2))
        vue = self.racine / "04_HYPOTHESES/MEMOIRE_NEGATIVE.md"
        original = vue.read_bytes()
        self.assertIn("C-001@2", original.decode())
        vue.write_bytes(b"")
        self.assertIn("Vue à régénérer", self.cli("verifier", attendu=1))
        self.cli("exporter")
        self.assertEqual(vue.read_bytes(), original)
        with connexion(self.db) as base:
            for sql in ("UPDATE qualifications SET statut='inconnu'", "DELETE FROM affirmations",
                        "DELETE FROM pieces_affirmations"):
                with self.assertRaises(sqlite3.IntegrityError):
                    base.execute(sql)
        self.source.write_text("Version de travail modifiée.\n", encoding="utf-8")
        h = ent["versions"][0]["pieces"][0]["sha256"]
        self.assertEqual(self.cli("lire-piece", h), "Calcul initial.\n")
        self.assertIn("2 affirmations, 3 qualifications", self.cli("verifier"))

    def test_resume_versionne_et_reessai(self):
        self.creer()
        with connexion(self.db) as base:
            # Reprendre une base créée avant l'introduction des résumés.
            base.execute("DROP TABLE resumes_qualifications")
        initiale = json.loads(self.cli("historique", "C-001"))["versions"][0]
        self.assertNotIn("resume", initiale)
        resume = "P(x) sous les hypothèses A | B."
        q = self.qualification | {"resume": resume}
        self.qualifier(q)
        self.qualifier(q)
        self.assertIn("périmée", self.qualifier(self.qualification, attendu=1))
        self.assertIn("périmée", self.qualifier(q | {"resume": "Autre résumé."}, attendu=1))
        self.qualifier(self.qualification, depuis=2)
        self.qualifier(self.qualification, depuis=2)
        fiche_avec_resume = self.fiche | {"qualification": q | {"resume": "Résumé dès la création."}}
        self.creer("C-002", fiche_avec_resume)
        self.creer("C-002", fiche_avec_resume)
        self.assertIn("déjà attribué", self.creer("C-002", attendu=1))
        self.creer("C-003")
        entree = json.loads(self.cli("historique", "C-001"))
        self.assertEqual(entree["enonce"], self.fiche["enonce"])
        self.assertEqual(entree["versions"][0], initiale)
        self.assertEqual([v["resume"] for v in entree["versions"][1:]], [resume, resume])
        self.assertEqual(self.cli("lister").splitlines(), [
            f"C-001 · Inconnu · {resume}", "C-002 · Inconnu · Résumé dès la création.",
            f"C-003 · Inconnu · {self.fiche['enonce']}"])
        vue = (self.racine / "04_HYPOTHESES/CLAIM_LEDGER.md").read_text(encoding="utf-8")
        self.assertIn(r"[C-001](#c-001) | P(x) sous les hypothèses A \| B. |", vue)
        self.assertIn(f"## C-001\n\n{resume}\n", vue)
        self.assertIn(f"[C-003](#c-003) | {self.fiche['enonce']} |", vue)
        self.assertIn("résumé", self.qualifier(q | {"resume": " "}, depuis=3, attendu=1))
        self.assertIn("3 affirmations, 5 qualifications", self.cli("verifier"))
        with connexion(self.db) as base:
            for sql in ("UPDATE resumes_qualifications SET resume='Autre'", "DELETE FROM resumes_qualifications"):
                with self.assertRaises(sqlite3.IntegrityError):
                    base.execute(sql)

    def test_sources_hypotheses_et_annulation_atomique(self):
        for pieces, message in ((["absent.md"], "absente"), (["../exterieur.md"], "relatif"),
                                (["depot:CYC-0001/exploration-a"], "scellée"),
                                (["calcul.txt", "absent.md"], "absente")):
            avec_pieces = self.qualification | {"pieces": pieces}
            self.assertIn(message, self.creer(fiche=self.fiche | {"qualification": avec_pieces}, attendu=1))
        self.assertIn("Hypothèse inconnue", self.creer(fiche=self.fiche | {"hypothese": "HYP-0002"}, attendu=1))
        self.assertIn("divergent", self.creer(fiche=self.fiche | {
            "hypothese": "HYP-0001", "qualification": self.qrefute}, attendu=1))
        with connexion(self.db) as base:
            self.assertEqual(base.execute("SELECT count(*) FROM pieces_affirmations").fetchone()[0], 0)
        self.creer(fiche=self.fiche | {"hypothese": "HYP-0001"})
        with connexion(self.db) as base:
            base.execute("UPDATE hypotheses SET etat='rejetee' WHERE id=1")
        self.assertIn("divergent", self.cli("verifier", attendu=1))
        self.qualifier(self.qrefute)
        self.assertIn("1 affirmation", self.cli("verifier"))

    def test_resultat_valide_exige_revision_auditee(self):
        self.creer(fiche=self.fiche | {"qualification": self.qualification | {"statut": "reproduit"}})
        self.assertIn("ultérieur audité", self.qualifier(self.qualification, attendu=1))
        with connexion(self.db) as base:
            base.execute("INSERT INTO cycles(titre,phase,clos,niveau) VALUES ('Audit sans lien',8,1,3)")
            base.execute("INSERT INTO cycles(titre,phase,clos,niveau) VALUES ('Audit suivant',8,1,3)")
            for i, contenu in ((2, "Relecture de X."), (3, "Avis sur C-001@2. Correction étayée.")):
                base.execute("INSERT INTO depots VALUES (?,'audit','auditeur',?,?)", (i, contenu, labo.empreinte(contenu)))
        for i, code in ((2, 1), (3, 0)):
            cycle = f"CYC-{i:04d}"
            q = self.qualification | {"cycle": cycle, "pieces": [f"depot:{cycle}/audit"]}
            self.qualifier(q, attendu=code)
        self.assertEqual(json.loads(self.cli("historique", "C-001"))["versions"][-1]["cycle"], 3)

    def test_migration_sur_les_dix_sept_depots_et_amorcage_rejouable(self):
        # Repartir des données documentées uniquement, sans importer le nouveau registre.
        self.db.unlink()  # uniquement la base synthétique de cette recette temporaire
        with connexion(self.db) as base:
            base.executescript(labo.SCHEMA)
            uri = (LABO / "08_DECISIONS/labo.sqlite3").as_uri() + "?mode=ro"
            base.execute("ATTACH DATABASE ? AS archive", (uri,))
            for table in ("cycles", "depots", "hypotheses", "evenements"):
                base.execute(f"INSERT INTO {table} SELECT * FROM archive.{table}")
            etat = {t: base.execute(f"SELECT * FROM {t} ORDER BY rowid").fetchall()
                    for t in ("cycles", "depots", "hypotheses", "evenements")}
        for src in ("fiches/17-clauses-mixtes.md", "experiences/clauses-mixtes.json",
                    "fiches/19-comptage-structure.md", "laboratoire/04_HYPOTHESES/REJECTED/CYC-0001-addition.md"):
            dest = self.projet / src
            dest.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(LABO.parent / src, dest)
        self.cli("amorcer")
        self.cli("amorcer")
        self.assertIn("5 affirmations, 5 qualifications", self.cli("verifier"))
        with connexion(self.db) as base:
            for table, lignes in etat.items():
                self.assertEqual(base.execute(f"SELECT * FROM {table} ORDER BY rowid").fetchall(), lignes)
        r = self.cli("lister")
        self.assertIn("C-003 · Conjecture", r)
        self.assertNotIn("Résultat nouveau candidat", r)


if __name__ == "__main__":
    unittest.main()
