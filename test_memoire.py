"""Vérifie la recherche dans des index temporaires produits par le véritable indexeur."""

import io
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import memoire


class RechercheParOrigine(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporaire = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temporaire.cleanup)
        racine = cls.racine = Path(temporaire.name)
        dossier = racine / "memoire"
        dossier.mkdir()
        for attribut, chemin in (("RACINE", racine), ("MEMOIRE", dossier)):
            remplacement = patch.object(memoire, attribut, chemin)
            remplacement.start()
            cls.addClassCleanup(remplacement.stop)
        concepts = {c: {"nom": c, "expressions": []} for c in ("parité", "circuits")}
        relations = [["openai-math-001/README", "compare les marges de", "experience"],
                     ["experience", "compare les équations de", "ancienne"]]
        for nom, valeur in (("concepts", concepts), ("relations", relations),
                            ("types-relations", {"compare": {"debut": ["compare"]}})):
            (dossier / f"{nom}.json").write_text(json.dumps(valeur), encoding="utf-8")

        def fiche(ident, concept, titre, texte):
            chemin = racine / "fiches" / f"{ident}.md"
            chemin.parent.mkdir(exist_ok=True, parents=True)
            chemin.write_text(f"# {titre}\nStatut — Relevé\nRelevé — 2026-11-28\n"
                              f"Mots-clés — commun\nConcepts — {concept}\n\n{texte}\n", encoding="utf-8")

        cls.question = "Comment retrouver une orientation cachée ?"
        cls.annotations = [
            {"question": cls.question, "reponse": "La boussole indique le nord."},
            {"question": "Quelle mesure confirme le cap ?", "reponse": "Deux relevés concordent."},
        ]
        fiche("experience", "parité", "Une expérience", "\n".join([
            "commun sinus baryon", "", "## Questions et réponses annexes", "",
            "**Quelle archive conserver ?** Le registre.", "",
            "## Questions et réponses", "",
            *(f"**{qr['question']}** {qr['reponse']}\n" for qr in cls.annotations),
            "## Sources", "", "**Quel instrument choisir ?** Le compas.",
        ]))
        fiche("ancienne", "circuits", "Une autre question", "commun")
        for i in range(1, 14):
            titre = "Sinus baryon" if i == 1 else "Sinus"
            fiche(f"openai-math-{i:03}/README", "parité", titre, "commun sinus cosinus")
        with redirect_stdout(io.StringIO()):
            memoire.indexer()

    def test_mots_exacts_et_ensemble_par_defaut(self):
        total = memoire.par_mots("commun")
        self.assertEqual(total, memoire.par_mots("commun", "ensemble"))
        self.assertEqual(len(total), 15)
        for origine in ("laboratoire", "veille"):
            self.assertEqual(memoire.par_mots("commun", origine),
                             [s for s in total if memoire.origine_fiche(s.split(" · ")[0]) == origine])

    def test_repli_apres_filtrage_et_rarete_locale(self):
        # Sinus + cosinus est exact en veille. Sinus est rare uniquement au laboratoire.
        self.assertEqual(memoire.chercher_mots("sinus cosinus", "laboratoire"),
                         (["experience · Une expérience"], False))
        self.assertEqual(memoire.chercher_mots("cosinus absent", "veille"), ([], False))
        self.assertEqual(len(memoire.chercher_mots("sinus cosinus", "veille")[0]), 13)

    def test_repli_filtre_avant_la_limite(self):
        with patch.object(memoire, "PROCHES", 1):
            ensemble, exactes = memoire.chercher_mots("baryon absent")
            self.assertFalse(exactes)
            self.assertEqual(ensemble, ["openai-math-001/README · Sinus baryon"])
            self.assertEqual(memoire.chercher_mots("baryon absent", "laboratoire"),
                             (["experience · Une expérience"], False))

    def test_sens_origines_et_renvois(self):
        total, avis_total = memoire.chercher_sens("parité")
        self.assertEqual((total, avis_total), memoire.chercher_sens("parité", "ensemble"))
        self.assertIn("Concept très général", avis_total)
        relation = "  openai-math-001/README → compare les marges de → experience  [compare]"
        self.assertIn(relation, total)
        local, avis = memoire.chercher_sens("parité", "laboratoire")
        self.assertEqual(avis, "")
        self.assertEqual(local, ["experience · Une expérience (parité)",
                                 "  experience → compare les équations de → ancienne  [compare]"])
        for origine in ("laboratoire", "veille"):
            with self.subTest(origine=origine):
                seules = memoire.par_sens("parité", origine)
                suivies = memoire.par_sens("parité", origine, renvois_croises=True)
                self.assertNotIn(relation, seules)
                self.assertIn(relation, suivies)
                self.assertEqual([s for s in seules if not s.startswith("  ")],
                                 [s for s in suivies if not s.startswith("  ")])
        self.assertIn("openai-math-001/README → compare les marges de → experience",
                      memoire.par_type("compare"))

    def test_annotation_limitee_a_la_rubrique_et_projection_optionnelle(self):
        graphe = memoire.charger_json("sens.json")
        notes = memoire.fiches(graphe["concepts"])
        self.assertEqual(notes["experience"]["questions_reponses"], self.annotations)
        self.assertEqual(notes["ancienne"]["questions_reponses"], [])
        self.assertEqual(graphe["fiches"]["experience"], {
            "titre": "Une expérience", "statut": "Relevé", "concepts": ["parité"],
            "questions_reponses": self.annotations,
        })
        self.assertEqual(graphe["fiches"]["ancienne"], {
            "titre": "Une autre question", "statut": "Relevé", "concepts": ["circuits"],
        })

    def test_reformulation_sans_concept_origine_et_renvois(self):
        requete = "Où trouver une direction dissimulée ?"
        locales = memoire.par_sens(requete, "laboratoire")
        texte = "\n".join(locales)
        self.assertIn("experience · Une expérience", texte)
        self.assertIn(self.question, texte)
        self.assertNotIn(self.annotations[1]["question"], texte)
        self.assertIn("experience → compare les équations de → ancienne", texte)
        self.assertNotIn("openai-math-001/README", texte)
        self.assertEqual(memoire.par_sens(requete, "veille"), [])
        avec_veille = memoire.par_sens(requete, "laboratoire", renvois_croises=True)
        self.assertIn("openai-math-001/README → compare les marges de → experience",
                      "\n".join(avec_veille))

    def test_questions_hors_sujet_ou_generiques(self):
        for requete in ("Comment retrouver une recette de clafoutis ?", "Comment peut-on ?",
                        "Quelle archive conserver ?", "Quel instrument choisir ?"):
            with self.subTest(requete=requete):
                self.assertEqual(memoire.par_sens(requete), [])

    def test_recherche_dans_un_ancien_index_sans_annotations(self):
        ancien = memoire.charger_json("sens.json")
        for note in ancien["fiches"].values():
            note.pop("questions_reponses", None)
        with patch.object(memoire, "charger_json", return_value=ancien):
            self.assertEqual(memoire.par_sens("direction dissimulée"), [])
            self.assertIn("experience · Une expérience (parité)",
                          memoire.par_sens("parité", "laboratoire"))

    def test_restauration_verifie_les_annotations_des_sources(self):
        scripts = Path(__file__).resolve().parent / "laboratoire"
        with tempfile.TemporaryDirectory() as temporaire:
            copie = Path(temporaire) / "projet"
            shutil.copytree(self.racine, copie)
            racine_labo = copie / "laboratoire"
            for script, action in (("labo.py", "cycles"), ("affirmations.py", "exporter")):
                subprocess.run([sys.executable, "-B", scripts / script, "--racine", racine_labo, action],
                               check=True, capture_output=True, text=True)

            def verifier():
                return subprocess.run([sys.executable, "-B", scripts / "verifier_restauration.py", copie],
                                      capture_output=True, text=True)

            complet = verifier()
            self.assertEqual(complet.returncode, 0, complet.stderr)
            index = copie / "memoire" / "sens.json"
            for anomalie in ("rubrique omise", "réponse falsifiée"):
                with self.subTest(anomalie=anomalie):
                    graphe = memoire.charger_json("sens.json")
                    note = graphe["fiches"]["experience"]
                    if anomalie == "rubrique omise":
                        del note["questions_reponses"]
                    else:
                        note["questions_reponses"][0]["reponse"] = "Aucun relevé."
                    index.write_text(json.dumps(graphe), encoding="utf-8")
                    retour = verifier()
                    self.assertNotEqual(retour.returncode, 0)
                    self.assertIn("Fiche différente de l’index par sens : experience", retour.stderr)

            # Reconstituer une copie antérieure à la rubrique de questions.
            chemin = copie / "fiches" / "experience.md"
            texte = chemin.read_text(encoding="utf-8").split("\n## Questions et réponses\n")[0]
            chemin.write_text(texte, encoding="utf-8")
            with patch.object(memoire, "RACINE", copie), patch.object(memoire, "MEMOIRE", index.parent):
                with redirect_stdout(io.StringIO()):
                    memoire.indexer()
                self.assertNotIn("questions_reponses", memoire.charger_json("sens.json")["fiches"]["experience"])
            ancienne = verifier()
            self.assertEqual(ancienne.returncode, 0, ancienne.stderr)

    def test_commandes(self):
        for arguments, attendu in ((["mots", "--origine", "laboratoire", "sinus", "cosinus"],
                                    "Fiches les plus proches"),
                                   (["sens", "parité", "--origine", "veille", "--renvois-croises"],
                                    "compare les marges de → experience")):
            with self.subTest(arguments=arguments), patch.object(sys, "argv", ["memoire.py", *arguments]):
                sortie = io.StringIO()
                with redirect_stdout(sortie):
                    memoire.main()
                self.assertIn(attendu, sortie.getvalue())


if __name__ == "__main__":
    unittest.main()
