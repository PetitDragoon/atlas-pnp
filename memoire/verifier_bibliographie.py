"""Contrôle de la bibliographie maîtresse du carnet : aucune référence citée ne doit manquer.

Depuis la racine du projet :
    python3 -B memoire/verifier_bibliographie.py                 # bilan général
    python3 -B memoire/verifier_bibliographie.py --manquants 40   # les 40 références manquantes les plus citées
    python3 -B memoire/verifier_bibliographie.py --registre memoire/bibliographie-a-integrer/X.csv <fichiers>
                                                   # compte aussi un registre en attente (mêmes colonnes)
    python3 -B memoire/verifier_bibliographie.py fiches/X.md      # contrôle d'un ou plusieurs fichiers

Le programme lit les fiches (`fiches/`) et les dossiers de littérature et de preuve du laboratoire. Il y repère
trois sortes de citations : identifiants arXiv, DOI et ISBN ; citations « Auteur (année) » ou « Auteur année »,
y compris « A, B et C (année) ». Il les compare à `memoire/bibliographie.csv`, une ligne par travail, dont la
colonne « Clés » donne les formes « Nom année » sous lesquelles le travail est cité. Les citations par nom et
année sont repérées par motif : la liste des manquants est à relire, elle peut contenir de faux positifs. Le
programme ne modifie aucun fichier.
"""
import csv, re, sys, unicodedata
from urllib.parse import unquote
from collections import defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
RACINE = Path(__file__).resolve().parents[1]
BIBLIO = RACINE / "memoire/bibliographie.csv"
COLONNES = ["ID", "Clés", "Auteurs", "Année", "Titre", "Publication", "Identifiants", "Accès", "URL légale",
            "Prix", "Statut de lecture", "Vérification", "Fiche dédiée", "Blocages servis", "Remarques"]
DOSSIERS = ["fiches", "laboratoire/02_LITERATURE", "laboratoire/05_PROOFS", "laboratoire/03_EXPLORATION",
            "laboratoire/08_DECISIONS/SESSION_REPORTS"]
NOM = r"(?:[A-Z]['’])?[A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ'’]+(?:[-–][A-ZÀ-ÖØ-Þ][a-zà-öø-ÿ'’]+)*"  # O'Donnell, D'Alembert
CITATION = re.compile(rf"(?<![\w-])({NOM}(?:(?:, | et | and |–)(?:{NOM}))*?)(?: et al\.?)?,? \(?((?:1[5-9]|20)\d\d)\b")
ARXIV = re.compile(r"(?:arXiv[: ]|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}|[a-z\-]+/\d{7})", re.I)
# Parenthèses équilibrées admises (« 10.1016/0022-0000(91)90024-Y ») ; %28 et %29 décodés plus bas
# (correctif du 4 décembre 2026 : l'ancien motif coupait ces DOI à la première parenthèse).
DOI = re.compile(r"\b(10\.\d{4,9}/(?:[^\s\[\]()<>,;]|\([^\s()<>]*\))+)")
ISBN = re.compile(r"ISBN[:\s]*((?:97[89][-\s]?)?\d[\d\-\s]{8,15}[\dX])")
# Lignes « | Auteurs, *Titre* | année | … » des tableaux de travaux antérieurs : non contrôlées (voir LIMITE).
LIGNE_TRAVAIL = re.compile(r"^\|[^|\n]+\|\s*(?:1[5-9]|20)\d\d\s*\|", re.M)
LIMITE = ("Limite connue (2 décembre 2026, fiabilisation prévue) : ce contrôle ne repère ni les lignes de tableau "
          "« Auteurs, Titre | année », ni la plupart des citations en prose sans « Nom année » ni identifiant. "
          "« Manquantes : 0 » ne prouve donc pas que la bibliographie est complète : relire à la main les "
          "travaux cités autrement.")
# Mots capitalisés qui précèdent une année sans être des auteurs.
NON_AUTEURS = set("""Relevé Statut Version Cycle Famille Familles Fiche Fiches Note Notes Lot Table Tableau Théorème
Lemme Corollaire Proposition Définition Section Chapitre Partie Page Annexe Figure Exemple Conjecture Remarque
Janvier Février Mars Avril Mai Juin Juillet Août Septembre Octobre Novembre Décembre January February March April
May June July August September October November December Le La Les Un Une Des En Dans Depuis Avant Après Vers
Entre Pour Sur Selon Avec Sans Au Aux Du De Et Ou Il Elle On Ce Cet Cette Ces Mise Mis Relu Lu Écrit Publié Annoncé
Prépublication Prépublications Lecture Contrôle Calcul Revue Veille Carnet Direction Auteur Auteurs Source Sources
Arité Niveau Phase Thèse Étape Point Article Articles Livre Livres Cours Exposé Séminaire Actes Compte Annales Bulletin
Journal Proceedings Communications Mathematics Math Annals Inventiones Acta Duke Mémoire Mémoires Lecture Notes
Springer Cambridge Princeton Oxford Wiley Dover Birkhäuser Hermann Astérisque Numdam Gallica Clay Lean Mathlib
OpenAI Anthropic Google DeepMind Claude Codex Opus Sonnet Fable Astra GPT ICM STOC FOCS CCC SODA ICALP ITCS LICS
ECCC Cela Ici Là Toute Tout Tous Toutes Chaque Aucun Aucune Seul Seule Mesure Mesuré Total Bilan Coût Durée Date
Relevés Mise Points Cas Hypothèse Hypothèses Résultat Résultats Question Questions Réponse Réponses Objet
Press Letters Logic Science Symposium Kinokuniya Tokyo Kyoto Waterloo Rutgers Budapest Corvallis Elsevier Dover
Wiley Wiley-Interscience Addison-Wesley Combinatorica Computing Apply Corroboration""".split())


def plat(texte):
    t = unicodedata.normalize("NFKD", texte)
    return "".join(c for c in t if not unicodedata.combining(c)).lower().replace("’", "'")


def cle(nom, annee):
    return f"{plat(nom.split('–')[0].split('-')[0])} {annee}"


def charger(supplementaires=()):
    """Registre maître, plus les registres en attente passés par --registre (mêmes colonnes)."""
    lignes = []
    for chemin in (BIBLIO, *supplementaires):
        if Path(chemin).exists():
            with Path(chemin).open(encoding="utf-8", newline="") as f:
                lignes += list(csv.DictReader(f, delimiter=";"))
    cles, ids = set(), set()
    for l in lignes:
        for c in (l.get("Clés") or "").split(","):
            c = c.strip()
            if c:
                nom, _, annee = c.rpartition(" ")
                cles.add(cle(nom, annee))
        for i in re.split(r"[,\s]+", l.get("Identifiants") or ""):
            if i:
                ids.add(i.lower().removeprefix("arxiv:").removeprefix("doi:").removeprefix("isbn:").replace("-", ""))
    return lignes, cles, ids


def citations(texte):
    vus = []
    for m in CITATION.finditer(texte):
        noms = re.split(r", | et | and |–", m.group(1))
        premier = noms[0]
        if premier in NON_AUTEURS or len(premier) < 3:
            continue
        vus.append(("nom", cle(premier, m.group(2)), f"{m.group(1)} {m.group(2)}"))
    for rx, sorte in ((ARXIV, "arXiv"), (DOI, "DOI"), (ISBN, "ISBN")):
        for m in rx.finditer(texte):
            ident = unquote(m.group(1)).rstrip(".").lower()
            vus.append((sorte, ident.replace("-", "").replace(" ", "") if sorte != "DOI" else ident, m.group(0)))
    return vus


def fichiers(args):
    if args:
        return [Path(a) for a in args]
    res = []
    for d in DOSSIERS:
        res += sorted((RACINE / d).rglob("*.md"))
    return res


def main():
    argv = sys.argv[1:]
    n_manquants = 25
    if "--manquants" in argv:
        i = argv.index("--manquants"); n_manquants = int(argv[i + 1]); del argv[i:i + 2]
    supplementaires = []
    while "--registre" in argv:
        i = argv.index("--registre"); supplementaires.append(argv[i + 1]); del argv[i:i + 2]
    lignes, cles, ids = charger(supplementaires)
    cites = defaultdict(set); formes = {}
    tableaux = defaultdict(int)
    for f in fichiers(argv):
        try:
            texte = f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):
            continue
        rel = str(f.resolve().relative_to(RACINE)) if f.resolve().is_relative_to(RACINE) else str(f)
        tableaux[rel] += len(LIGNE_TRAVAIL.findall(texte))
        for sorte, k, forme in citations(texte):
            cites[(sorte, k)].add(rel); formes.setdefault((sorte, k), forme)
    presents = {c for c in cites if (c[1] in cles if c[0] == "nom" else c[1].replace("-", "") in ids or c[1] in ids)}
    manquants = sorted((c for c in cites if c not in presents), key=lambda c: -len(cites[c]))
    print(f"Bibliographie maîtresse : {len(lignes)} travaux. Citations distinctes repérées : {len(cites)} "
          f"(par nom et année : {sum(1 for c in cites if c[0] == 'nom')} ; identifiants : "
          f"{sum(1 for c in cites if c[0] != 'nom')}). Présentes : {len(presents)} ; manquantes : {len(manquants)}.")
    for c in manquants[:n_manquants]:
        exemples = sorted(cites[c])
        print(f"  {c[0]:5} {formes[c][:60]:60} · cité par {len(exemples)} : {', '.join(exemples[:3])}")
    non_vus = {f: n for f, n in tableaux.items() if n}
    if non_vus:
        print(f"Lignes de tableau de travaux non contrôlées : {sum(non_vus.values())} dans {len(non_vus)} fichier(s), "
              f"par exemple {', '.join(sorted(non_vus)[:3])}.")
    print(LIMITE)
    return 1 if manquants and argv else 0


if __name__ == "__main__":
    sys.exit(main())
