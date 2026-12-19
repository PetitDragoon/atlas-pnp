"""Étendre le catalogue des outils à toute la bibliothèque (décision de l'auteur, 3 décembre 2026).

Usage, depuis la racine du projet :
    python3 -I memoire/catalogue/etendre.py plan                     # sources, pages, lots prévus
    python3 -I memoire/catalogue/etendre.py lancer [--paralleles 4] [--source CLE] [--max-lots N]
    python3 -I memoire/catalogue/etendre.py bilan                    # lots faits, lignes, énoncés couverts

Chaîne, la même que pour le témoin O'Donnell (memoire/catalogue-outils.md) :
  1. extraction du texte page par page (extraire_enonces.py), rangée dans bibliotheque/.extraits/
     (hors git : c'est le texte des livres) ;
  2. lots de pages consécutives donnés à GPT, sans outils ni fichiers (cataloguer.py) ;
  3. contrôle automatique de chaque ligne (codes MSC, pages, types, source) ;
  4. réponses et bilans rangés dans memoire/catalogue/lots/<source>/ (nos descriptions, dans le dépôt) ;
     les journaux de GPT, qui contiennent le texte des pages, restent dans bibliotheque/.extraits/.
La fusion (fusionner.py) et l'audit par échantillon viennent après, séparément.
Les sources viennent de memoire/catalogue/sources.json (statut « a-cataloguer » ou « preuve-refutee »,
couche de texte « oui ») ; aucune sélection selon l'utilité supposée. Ordre : par taille croissante,
pour mesurer tôt le coût et corriger la consigne avant les gros livres.
"""
import json
import re
import subprocess
import sys
import threading
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
sys.path.insert(0, str(ICI))
import cataloguer  # noqa: E402

SOURCES = ICI / "sources.json"
EXTRAITS = RACINE / "bibliotheque" / ".extraits"
LOTS = ICI / "lots"
TAILLE_LOT = 30
NOTE_REFUTEE = ("\nATTENTION : ce texte est une preuve publiée puis reconnue fausse par son auteur. Catalogue ses "
                "énoncés comme les autres, mais commence chaque « Énoncé en mots » par « [preuve réfutée] ».\n")
verrou = threading.Lock()


def slug(cle):
    t = unicodedata.normalize("NFKD", cle).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def sources():
    return [s for s in json.loads(SOURCES.read_text(encoding="utf-8"))
            if s["statut"] in ("a-cataloguer", "preuve-refutee") and s.get("couche_texte", "oui") == "oui"]


def extraire(s):
    dossier = EXTRAITS / slug(s["cle"])
    if not (dossier / "enonces.json").exists():
        subprocess.run([sys.executable, "-I", str(ICI / "extraire_enonces.py"), str(RACINE / s["fichier"]),
                        str(dossier)], check=True, capture_output=True)
    return dossier


def lots_de(s):
    dossier = extraire(s)
    n = len(list((dossier / "pages").glob("p*.txt")))
    return [(s, dossier, p, min(p + TAILLE_LOT - 1, n)) for p in range(1, n + 1, TAILLE_LOT)]


def chemin_lot(s, premiere, derniere):
    return LOTS / slug(s["cle"]) / f"lot-p{premiere:04d}-{derniere:04d}"


def faire_lot(s, dossier, premiere, derniere):
    base = chemin_lot(s, premiere, derniere)
    if base.with_suffix(".reponse.tsv").exists():
        return f"{s['cle']} p. {premiere}-{derniere} : déjà fait"
    base.parent.mkdir(parents=True, exist_ok=True)
    journaux = dossier / "journaux"
    journaux.mkdir(exist_ok=True)
    codes = cataloguer.msc()
    texte, enonces = cataloguer.consigne(dossier, premiere, derniere, s["cle"], codes)
    if s["statut"] == "preuve-refutee":
        texte = texte.replace("\nFAMILLES (", NOTE_REFUTEE + "\nFAMILLES (", 1)
    try:
        reponse = cataloguer.lancer(texte, journaux / f"{base.name}.jsonl")
    except SystemExit as e:
        return f"{s['cle']} p. {premiere}-{derniere} : ÉCHEC {e}"
    valides, remarques = cataloguer.controler(reponse, codes, premiere, derniere, s["cle"])
    numeros = {e["numero"] for e in enonces}
    couverts = {x for x in numeros if any(re.search(rf"\b{re.escape(x)}\b", v["Outil"]) for v in valides)}
    base.with_suffix(".reponse.tsv").write_text(reponse, encoding="utf-8")
    base.with_suffix(".bilan.txt").write_text(
        f"{len(valides)} lignes ; énoncés numérotés couverts {len(couverts)}/{len(numeros)}\n"
        + "\n".join(remarques) + "\n", encoding="utf-8")
    return f"{s['cle']} p. {premiere}-{derniere} : {len(valides)} lignes, énoncés {len(couverts)}/{len(numeros)}"


def plan():
    total = 0
    for s in sorted(sources(), key=lambda s: s["pages"]):
        n = -(-int(s["pages"]) // TAILLE_LOT)
        total += int(s["pages"])
        print(f"{s['cle']:40s} {s['pages']:>5} p. {n:>3} lots  {s['statut']}")
    print(f"Total : {total} pages")


def lancer(paralleles, cle=None, max_lots=None):
    choisies = [s for s in sorted(sources(), key=lambda s: int(s["pages"])) if cle is None or s["cle"] == cle]
    travail = [l for s in choisies for l in lots_de(s)]
    if max_lots:
        travail = travail[:max_lots]
    with ThreadPoolExecutor(paralleles) as ex:
        for ligne in ex.map(lambda x: faire_lot(*x), travail):
            with verrou:
                print(ligne, flush=True)


def bilan():
    for d in sorted(LOTS.iterdir()):
        lignes = couverts = attendus = 0
        for b in d.glob("*.bilan.txt"):
            m = re.match(r"(\d+) lignes ; énoncés numérotés couverts (\d+)/(\d+)", b.read_text(encoding="utf-8"))
            if m:
                lignes += int(m[1]); couverts += int(m[2]); attendus += int(m[3])
        print(f"{d.name:32s} {len(list(d.glob('*.bilan.txt'))):>3} lots  {lignes:>5} lignes  énoncés {couverts}/{attendus}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["plan"]:
        plan()
    elif a[:1] == ["lancer"]:
        lancer(int(a[a.index("--paralleles") + 1]) if "--paralleles" in a else 4,
               a[a.index("--source") + 1] if "--source" in a else None,
               int(a[a.index("--max-lots") + 1]) if "--max-lots" in a else None)
    elif a[:1] == ["bilan"]:
        bilan()
    elif a[:1] == ["audit"]:
        pass  # traité en bas du fichier, après la définition d'echantillon_audit
    else:
        print(__doc__)


# --- Audit par échantillon (règle de memoire/catalogue-outils.md, fixée le 3 décembre 2026) ---
def echantillon_audit(cle, sortie, taille=20, graine=20261203):
    import random
    # La version cataloguée (pas une autre version du même travail, statut « meme-travail ») :
    # erreur trouvée au troisième audit, où l'échantillon de Fleming 2019 désignait le mauvais PDF.
    s = next(x for x in json.loads(SOURCES.read_text(encoding="utf-8"))
             if x["cle"] == cle and x["statut"] in ("a-cataloguer", "preuve-refutee", "fait"))
    codes = cataloguer.msc()
    lignes = []
    for r in sorted((LOTS / slug(cle)).glob("*.reponse.tsv")):
        p, q = map(int, re.findall(r"p(\d+)-(\d+)", r.name)[0])
        valides, _ = cataloguer.controler(r.read_text(encoding="utf-8"), codes, p, q, cle)
        lignes += valides
    tirees = random.Random(graine).sample(lignes, min(taille, len(lignes)))
    Path(sortie).write_text(json.dumps({"source": cle, "fichier": s["fichier"], "lignes_total": len(lignes),
                                        "echantillon": tirees}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{cle} : {len(tirees)} lignes tirées sur {len(lignes)}")


if __name__ == "__main__" and sys.argv[1:2] == ["audit"]:
    echantillon_audit(sys.argv[2], sys.argv[3])
