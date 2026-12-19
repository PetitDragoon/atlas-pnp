"""Carte des transferts documentés entre branches des mathématiques, d'après zbMATH Open.

Pour chaque grande branche A de MSC 2020 (code à deux chiffres) et chaque autre branche B, compte
les documents dont le code principal est dans A et qui portent aussi un code de B
(requête « cc:*A & cc:B » de l'interface zbMATH Open). Aucune sélection : toutes les paires.

Usage : python3 -I memoire/catalogue/carte_msc.py [--cache FICHIER.json] [--pause 1.0]

Conditions : interface zbMATH Open acceptée par l'auteur du carnet le 3 décembre 2026 ; données
sous licence CC-BY-SA 4.0 (attribution : zbMATH Open, FIZ Karlsruhe). Débit raisonnable : une
requête par seconde par défaut. Les requêtes ne contiennent que des codes MSC. Le cache permet de
reprendre après une coupure sans refaire les requêtes déjà servies.
"""
import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
URL = "https://api.zbmath.org/v1/document/_search?search_string={}&page=0&results_per_page=1"
AGENT = "pnp-carnet/0.1 (carte de recherche, debit 1 req/s)"
SORTIE = RACINE / "memoire" / "carte-transformations-msc.tsv"
LICENCE = ("Données : zbMATH Open (FIZ Karlsruhe), licence CC-BY-SA 4.0, interrogées le {date}. "
           "Comptes de documents par code principal (ligne) et code présent (colonne).")


def branches():
    lignes = list(csv.reader(open(RACINE / "memoire/msc2020.tsv", encoding="utf-8"), delimiter="\t"))[1:]
    return [(code[:2], libelle) for code, libelle in lignes if code.endswith("-XX")]


def compter(requete, pause):
    url = URL.format(urllib.parse.quote(requete))
    for essai in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=60) as r:
                etat = json.load(r)["status"]
            time.sleep(pause)
            if etat.get("internal_code") == "ok":
                return etat["nr_total_results"]
            return 0  # « No results found »
        except urllib.error.HTTPError as erreur:
            # Une paire sans document répond 404 avec « No results found » : c'est un compte nul.
            corps = erreur.read().decode("utf-8", "replace")
            if erreur.code == 404 and "No results found" in corps:
                time.sleep(pause)
                return 0
            attente = pause * 10 * (essai + 1)
            print(f"  {requete} : {erreur} ; nouvel essai dans {attente:.0f} s", file=sys.stderr)
            time.sleep(attente)
        except Exception as erreur:  # réseau ou surcharge : on attend de plus en plus longtemps
            attente = pause * 10 * (essai + 1)
            print(f"  {requete} : {erreur} ; nouvel essai dans {attente:.0f} s", file=sys.stderr)
            time.sleep(attente)
    raise RuntimeError(f"Échec répété pour {requete}")


def main():
    cache_chemin = Path(sys.argv[sys.argv.index("--cache") + 1]) if "--cache" in sys.argv else \
        RACINE / "memoire" / "catalogue" / "cache-carte-msc.json"
    pause = float(sys.argv[sys.argv.index("--pause") + 1]) if "--pause" in sys.argv else 1.0
    cache = json.loads(cache_chemin.read_text()) if cache_chemin.exists() else {}
    codes = branches()
    requetes = [f"cc:*{a}" for a, _ in codes] + [f"cc:*{a} & cc:{b}" for a, _ in codes for b, _ in codes if a != b]
    restantes = [q for q in requetes if q not in cache]
    print(f"{len(codes)} branches ; {len(requetes)} requêtes ; {len(restantes)} à faire", flush=True)
    for n, q in enumerate(restantes, 1):
        cache[q] = compter(q, pause)
        if n % 50 == 0 or n == len(restantes):
            cache_chemin.write_text(json.dumps(cache, ensure_ascii=False))
            print(f"  {n}/{len(restantes)}", flush=True)
    date = time.strftime("%Y-%m-%d")
    with open(SORTIE, "w", encoding="utf-8", newline="") as f:
        f.write("# " + LICENCE.format(date=date) + "\n")
        w = csv.writer(f, delimiter="\t")
        w.writerow(["principal", "libelle", "total"] + [b for b, _ in codes])
        for a, libelle in codes:
            w.writerow([a, libelle, cache[f"cc:*{a}"]] + [cache.get(f"cc:*{a} & cc:{b}", "") if a != b else ""
                                                         for b, _ in codes])
    print(f"Écrit : {SORTIE}")


if __name__ == "__main__":
    main()
