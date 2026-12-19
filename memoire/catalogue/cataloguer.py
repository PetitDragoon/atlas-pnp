"""Faire cataloguer par GPT les outils d'un passage d'ouvrage, puis contrôler les lignes.

Usage :
  python3 -I memoire/catalogue/cataloguer.py DOSSIER_EXTRAIT PREMIERE DERNIERE SOURCE SORTIE.tsv [--etiquette NOM]

DOSSIER_EXTRAIT est la sortie de extraire_enonces.py (pages/ et enonces.json). PREMIERE et
DERNIERE sont des pages PDF ; SOURCE est la clé « Nom année » de bibliographie.csv. La consigne
suit memoire/catalogue-outils.md. GPT ne reçoit que le texte des pages et les listes de
vocabulaire ; il n'a ni outil, ni fichier, ni réseau. Le programme contrôle ensuite chaque
code MSC dans memoire/msc2020.tsv (un code inexistant devient « ? ») et la page dans
l'intervalle, puis écrit les lignes valides dans SORTIE.tsv et le compte rendu à côté.
"""
import csv
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
COLONNES = ["Outil", "Type", "Énoncé en mots", "Fournit", "Hypothèses", "Cadre", "Famille", "MSC",
            "Source", "Page", "Formule à lire sur l'image"]
# Codes de MSC 2010 supprimés en 2020, avec leur successeur officiel : remplacés et signalés.
CORRESPONDANCES_2010 = {"94C10": "94C11"}
TYPES = {"définition", "théorème", "lemme", "proposition", "corollaire", "inégalité", "construction",
         "technique", "exemple", "fait", "conjecture"}


def msc():
    lignes = list(csv.reader(open(RACINE / "memoire/msc2020.tsv", encoding="utf-8"), delimiter="\t"))[1:]
    return {code: libelle for code, libelle in lignes}


def familles():
    texte = (RACINE / "memoire/familles-methodes.md").read_text(encoding="utf-8")
    partie = texte.split("## Familles de méthodes", 1)[1].split("\n## ", 1)[0]
    return partie.strip()


def consigne(dossier, premiere, derniere, source, codes):
    pages = []
    for p in range(premiere, derniere + 1):
        f = Path(dossier) / "pages" / f"p{p:04d}.txt"
        if f.exists():
            pages.append(f"=== PAGE PDF {p} ===\n" + " ".join(f.read_text(encoding="utf-8", errors="replace").split()))
    enonces = [e for e in json.loads((Path(dossier) / "enonces.json").read_text(encoding="utf-8"))
               if premiere <= e["page_pdf"] <= derniere and e["type"] != "exercice"]
    niveaux = "\n".join(f"{c} {l}" for c, l in codes.items() if len(c) == 5 and (c.endswith("-XX") or c.endswith("xx")))
    return f"""Tu catalogues les outils mathématiques d'un passage d'ouvrage pour le carnet d'un projet de recherche. Écris en français. Tu n'as que le texte ci-dessous : n'utilise aucun outil, ne consulte rien d'autre.

But : une ligne par outil du passage, SANS AUCUN TRI selon son utilité supposée. Un outil est une définition, un théorème, un lemme, une proposition, un corollaire, un fait, une inégalité, une construction ou une technique nommée. Les exemples ne sont retenus que s'ils introduisent un objet réutilisé ensuite (une fonction nommée, une construction). Les exercices ne sont pas retenus. Un énoncé numéroté repéré par le script figure dans la liste plus bas : chacun doit avoir sa ligne, sauf s'il s'agit d'un simple renvoi. Ajoute aussi les outils non numérotés que le texte énonce ou définit, puis utilise. Ne crée pas de ligne pour ce qui n'est pas un outil : une remarque historique, un théorème seulement cité sans être énoncé, une notation, une sous-règle d'une définition déjà cataloguée, un usage ordinaire d'un raisonnement courant (récurrence, absurde). On écarte ainsi ce qui n'est pas un outil, jamais un outil jugé peu utile.

Format de sortie : uniquement un tableau TSV (tabulations), sans bloc de code, avec cet en-tête exact :
{chr(9).join(COLONNES)}

Règles par colonne :
- Outil : le nom et le numéro que donne la source (« Theorem 9.28 », « Bonami Lemma »), dans la langue de la source. Si la source ne donne aucun nom, un nom descriptif court entre crochets (« [borne sur le nombre de racines] »), jamais les premiers mots d'une phrase.
- Type : un mot parmi {", ".join(sorted(TYPES))}.
- Énoncé en mots : une ou deux phrases en français, fidèles au passage. Ne recopie aucune formule depuis ce texte extrait : il abîme indices, exposants et sommes. Quand une borne ou une égalité est le contenu même de l'outil, décris-la en mots, avec sa forme et son ordre de grandeur (« le nombre de points diffère de q+1 d'au plus deux fois le genre fois la racine de q ») ; « [à compléter] » ne sert qu'aux constantes ou indices exacts illisibles. Si la page ne fait que nommer un outil énoncé ailleurs, n'en restitue pas l'énoncé de mémoire : écris « nommé seulement ; énoncé ailleurs dans la source » ou ne crée pas de ligne. N'ajoute rien qui ne figure pas dans le passage, même si c'est vrai (une hypothèse plus forte, un ordre de grandeur, une conséquence connue). Décris l'outil lui-même, pas le texte (« Toute fonction … vérifie … », et non « Le passage énonce que … »). Si l'énoncé et une propriété de l'outil sont sur deux pages différentes, indique la page de l'énoncé et cite l'autre page dans l'énoncé en mots.
- Fournit : ce que l'outil fabrique, par sa fonction, en mots neutres, sans nom d'auteur, de méthode ni de théorème. Exemple de forme : « une borne sur la variance d'une fonction par la somme de ses sensibilités locales, pour toute fonction sur le cube ».
- Hypothèses : ce qui rend l'outil applicable, en mots.
- Cadre : l'objet sur lequel il porte.
- Famille : une ou deux familles exactement, prises dans la liste des familles ci-dessous, séparées par une virgule.
- MSC : un code principal de MSC 2020 au niveau le plus fin que tu peux justifier (par exemple 06E30 ou 42C10), puis éventuellement des codes secondaires séparés par des virgules. Les deux premiers niveaux sont listés ci-dessous ; un code à cinq caractères doit exister dans MSC 2020. En cas de doute, écris le niveau à lettre (par exemple 68Qxx) ou « ? ». N'invente aucun code.
- Source : écris exactement {source}.
- Page : la page PDF du passage où l'outil est énoncé (le numéro « PAGE PDF » ci-dessous).
- Formule à lire sur l'image : « oui » si l'énoncé exact dépend d'une formule que ce texte ne rend pas fidèlement, sinon « non ».
Aucune tabulation ni retour à la ligne à l'intérieur d'une cellule. Rien d'inventé : si un énoncé est incomplet dans le texte, écris « [à compléter] » dans la cellule concernée.

FAMILLES (memoire/familles-methodes.md) :
{familles()}

MSC 2020, DEUX PREMIERS NIVEAUX :
{niveaux}

ÉNONCÉS NUMÉROTÉS REPÉRÉS PAR LE SCRIPT (type, numéro, page PDF) :
{chr(10).join(f"{e['type']} {e['numero']} p. {e['page_pdf']}" for e in enonces)}

TEXTE DU PASSAGE (extrait par Ghostscript, formules abîmées) :
{chr(10).join(pages)}
""", enonces


def lancer(texte, journal):
    with tempfile.TemporaryDirectory(prefix="pnp-catalogue-") as tmp:
        sortie = Path(tmp) / "reponse.md"
        commande = ["codex", "-a", "never", "exec", "--ephemeral", "--skip-git-repo-check",
                    "--sandbox", "read-only", "--disable", "shell_tool", "--disable", "unified_exec",
                    "--disable", "apps", "--disable", "plugins", "--disable", "browser_use",
                    "-m", "gpt-6.2-astra", "-c", "model_reasoning_effort=xhigh",
                    "-C", tmp, "--json", "-o", str(sortie), "-"]
        proc = subprocess.run(commande, input=texte, capture_output=True, text=True)
        Path(journal).write_text(proc.stdout + proc.stderr, encoding="utf-8")
        if proc.returncode or not sortie.exists():
            sys.exit(f"Codex a échoué (code {proc.returncode}). Journal : {journal}")
        return sortie.read_text(encoding="utf-8")


def controler(reponse, codes, premiere, derniere, source):
    lignes = [l for l in reponse.splitlines() if "\t" in l]
    if not lignes or lignes[0].split("\t") != COLONNES:
        sys.exit("En-tête absent ou différent : réponse non conforme.")
    valides, remarques = [], []
    for n, l in enumerate(lignes[1:], 2):
        c = dict(zip(COLONNES, [x.strip() for x in l.split("\t")]))
        if len(l.split("\t")) != len(COLONNES):
            remarques.append(f"ligne {n} : {len(l.split(chr(9)))} cellules, écartée")
            continue
        corriges = []
        for code in [x.strip() for x in c["MSC"].split(",") if x.strip()]:
            if code in CORRESPONDANCES_2010:
                remarques.append(f"ligne {n} ({c['Outil']}) : code MSC 2010 {code} remplacé par {CORRESPONDANCES_2010[code]}")
                code = CORRESPONDANCES_2010[code]
            ok = code == "?" or code in codes
            corriges.append(code if ok else "?")
            if not ok:
                remarques.append(f"ligne {n} ({c['Outil']}) : code MSC {code} inexistant, remplacé par ?")
        c["MSC"] = ", ".join(corriges) or "?"
        if not c["Page"].isdigit() or not premiere <= int(c["Page"]) <= derniere:
            remarques.append(f"ligne {n} ({c['Outil']}) : page {c['Page']} hors du passage")
        if source is not None and c["Source"] != source:
            remarques.append(f"ligne {n} : source {c['Source']} corrigée en {source}")
            c["Source"] = source
        if c["Type"] not in TYPES:
            remarques.append(f"ligne {n} ({c['Outil']}) : type « {c['Type']} » hors liste")
        valides.append(c)
    return valides, remarques


def main():
    if len(sys.argv) < 6:
        sys.exit(__doc__)
    dossier, premiere, derniere, source, sortie = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], Path(sys.argv[5])
    codes = msc()
    texte, enonces = consigne(dossier, premiere, derniere, source, codes)
    reponse = lancer(texte, sortie.with_suffix(".journal.jsonl"))
    sortie.with_suffix(".reponse.tsv").write_text(reponse, encoding="utf-8")
    valides, remarques = controler(reponse, codes, premiere, derniere, source)
    with open(sortie, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES, delimiter="\t")
        w.writeheader()
        w.writerows(valides)
    numeros = {e["numero"] for e in enonces}
    couverts = {n for n in numeros if any(re.search(rf"\b{re.escape(n)}\b", v["Outil"]) for v in valides)}
    bilan = (f"{len(valides)} lignes ; énoncés numérotés couverts {len(couverts)}/{len(numeros)}"
             + (f" ; manquants : {', '.join(sorted(numeros - couverts))}" if numeros - couverts else ""))
    sortie.with_suffix(".bilan.txt").write_text(bilan + "\n" + "\n".join(remarques) + "\n", encoding="utf-8")
    print(bilan)
    print("\n".join(remarques[:30]))


if __name__ == "__main__":
    main()
