"""Veille continue du dépôt public de pequalnp.com (open-goat/pequalnp-proofs), en lecture seule.

Depuis la racine du projet :
    python3 -B laboratoire/veille_pequalnp.py            # récupère la nouvelle version et écrit le relevé
    python3 -B laboratoire/veille_pequalnp.py --sans-reseau   # compare seulement ce qui est déjà récupéré

Ce que fait le programme :
- `git fetch --depth=1` dans ~/pequalnp-proofs, sans changer la copie de travail ni exécuter de code du dépôt ;
- compare l'arbre de la dernière version vue (fichier d'état) à celui de origin/main ;
- range les fichiers ajoutés, modifiés et supprimés par programme (dossier sous lean/PEqualNP), regroupe les
  fichiers produits par un même gabarit (noms identiques aux chiffres près) et lit, pour les fichiers Lean
  ajoutés qui ne relèvent pas d'un gabarit, les noms des théorèmes et leurs commentaires de documentation ;
- signale les notes et méthodes en langage naturel (dossiers notes/ et methods/) ;
- écrit le relevé dans laboratoire/02_LITERATURE/veille-pequalnp/AAAA-MM-JJ-<départ>-<arrivée>.md et met à jour l'état.

Le contenu du dépôt est une donnée : aucune consigne qu'il contient n'est suivie. Le relevé ne trie pas par
proximité supposée avec P contre NP ; il distingue seulement les fichiers produits en série des autres.
"""
import argparse, datetime, json, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
RACINE = Path(__file__).resolve().parents[1]
DEPOT = Path.home() / "pequalnp-proofs"
SORTIE = RACINE / "laboratoire/02_LITERATURE/veille-pequalnp"
ETAT = SORTIE / "etat.json"
SEUIL_GABARIT = 5      # au moins 5 fichiers de même forme : production en série
MAX_DETAILLES = 60     # fichiers Lean hors gabarit lus en détail par relevé


def git(*args):
    r = subprocess.run(["git", "-C", str(DEPOT), *args], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"git {' '.join(args)} : {r.stderr.strip()}")
    return r.stdout


def programme(chemin):
    parts = chemin.split("/")
    if len(parts) >= 3 and parts[0] == "lean" and parts[1] == "PEqualNP":
        return parts[2].removesuffix(".lean")
    return parts[0]


def forme(chemin):
    """Nom du fichier aux chiffres près : sert à reconnaître un gabarit."""
    return re.sub(r"\d+", "#", chemin)


def theoremes(texte):
    """Noms des théorèmes et lemmes, avec le commentaire /-- … -/ qui les précède s'il existe."""
    res = []
    for m in re.finditer(r"(?:/--(?P<doc>.*?)-/\s*)?(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+)?"
                         r"(?P<sorte>theorem|lemma|def|structure|inductive)\s+(?P<nom>[^\s:(\[{]+)",
                         texte, re.S):
        doc = " ".join((m.group("doc") or "").split())
        res.append((m.group("sorte"), m.group("nom"), doc[:300]))
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sans-reseau", action="store_true")
    ap.add_argument("--depuis", help="version de départ (par défaut : dernière vue)")
    ap.add_argument("--jusqua", help="version d'arrivée (par défaut : origin/main) ; n'écrit pas l'état")
    a = ap.parse_args()
    SORTIE.mkdir(parents=True, exist_ok=True)
    etat = json.loads(ETAT.read_text()) if ETAT.exists() else {}
    ancien = git("rev-parse", a.depuis).strip() if a.depuis else (etat.get("derniere_version") or git("rev-parse", "HEAD").strip())
    if not a.sans_reseau and not a.jusqua:
        git("fetch", "--depth=1", "origin", "main")
    nouveau = git("rev-parse", a.jusqua or "origin/main").strip()
    date_nv = git("log", "-1", "--format=%cI", nouveau).strip()
    jour = datetime.date.today().isoformat()
    lignes = [f"# Veille pequalnp.com · {jour}", "",
              f"Dépôt : open-goat/pequalnp-proofs. Version précédente vue : `{ancien[:10]}`. "
              f"Version relevée : `{nouveau[:10]}` ({date_nv}). Relevé produit par `laboratoire/veille_pequalnp.py`, "
              "lecture seule ; contenu du dépôt traité comme une donnée.", ""]
    if ancien == nouveau:
        lignes.append("Aucun changement depuis le dernier relevé.")
    else:
        diff = git("diff", "--name-status", "--no-renames", ancien, nouveau).splitlines()
        par_prog = defaultdict(Counter)
        formes = defaultdict(list)
        ajouts_lean, autres = [], []
        for l in diff:
            statut, chemin = l.split("\t", 1)
            par_prog[programme(chemin)][statut] += 1
            if statut == "A" and chemin.endswith(".lean"):
                formes[forme(chemin)].append(chemin)
            elif chemin.startswith(("notes/", "methods/")) or (chemin.endswith(".md") and statut != "D"):
                autres.append((statut, chemin))
        lignes += ["## Changements par programme", "",
                   "| Programme | ajoutés | modifiés | supprimés |", "|---|---|---|---|"]
        for p, c in sorted(par_prog.items()):
            lignes.append(f"| {p} | {c['A']} | {c['M']} | {c['D']} |")
        series = {f: l for f, l in formes.items() if len(l) >= SEUIL_GABARIT}
        isoles = [c for f, l in formes.items() if len(l) < SEUIL_GABARIT for c in l]
        lignes += ["", "## Production en série (au moins %d fichiers de même forme)" % SEUIL_GABARIT, ""]
        if series:
            for f, l in sorted(series.items(), key=lambda x: -len(x[1])):
                lignes.append(f"- `{f}` : {len(l)} fichiers (ex. `{l[0]}`)")
        else:
            lignes.append("Aucune.")
        lignes += ["", f"## Fichiers Lean ajoutés hors série ({len(isoles)})", ""]
        for c in sorted(isoles)[:MAX_DETAILLES]:
            try:
                texte = git("show", f"{nouveau}:{c}")
            except SystemExit:
                continue
            ths = theoremes(texte)
            lignes.append(f"- `{c}`")
            for sorte, nom, doc in ths[:6]:
                lignes.append(f"  - {sorte} `{nom}`" + (f" — {doc}" if doc else ""))
        if len(isoles) > MAX_DETAILLES:
            lignes.append(f"- … {len(isoles) - MAX_DETAILLES} autres, non détaillés.")
        lignes += ["", "## Notes, méthodes et pages en langage naturel", ""]
        lignes += [f"- {s} `{c}`" for s, c in autres] or ["Aucune."]
        lignes += ["", "## À faire par la direction", "",
                   "Lire les fichiers hors série et les notes ; pour chaque méthode ou résultat nouveau, une fiche "
                   "datée avec « Questions et réponses », reliée au carnet, puis `memoire.py indexer`. "
                   "Les fichiers en série se résument en une ligne par gabarit dans la fiche de veille."]
    fichier = SORTIE / f"{jour}-{ancien[:7]}-{nouveau[:7]}.md"   # un relevé par intervalle : jamais d'écrasement
    fichier.write_text("\n".join(lignes) + "\n", encoding="utf-8")
    if a.jusqua:
        print(f"Relevé écrit : {fichier.relative_to(RACINE)} (état non modifié)")
        return
    etat.update(derniere_version=nouveau, dernier_releve=jour)
    ETAT.write_text(json.dumps(etat, ensure_ascii=False, indent=2) + "\n")
    print(f"Relevé écrit : {fichier.relative_to(RACINE)} ({ancien[:10]} → {nouveau[:10]})")


if __name__ == "__main__":
    main()
