"""Fusionner des réponses de catalogage dans memoire/catalogue-outils.csv.

Usage : python3 -I memoire/catalogue/fusionner.py PASSAGE.reponse.tsv [PASSAGE.reponse.tsv …]
        python3 -I memoire/catalogue/fusionner.py vague [--essai]   # toutes les sources d'etendre.py

Chaque réponse brute de GPT est recontrôlée par cataloguer.controler (codes MSC, pages, types).
Les lignes d'une source déjà présente dans le catalogue sont remplacées, ce qui permet de rejouer
une fusion. Un outil déjà catalogué depuis une autre source sous le même nom normalisé reçoit
« Doublon de ». Les identifiants OUT-nnnnn suivent l'ordre d'arrivée et ne sont jamais réattribués.
"""
import csv
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import cataloguer  # noqa: E402

CATALOGUE = cataloguer.RACINE / "memoire" / "catalogue-outils.csv"
ENTETE = ["ID", "Outil", "Type", "Énoncé en mots", "Fournit", "Hypothèses", "Cadre", "Famille", "MSC",
          "Source", "Page", "Formule à lire sur l'image", "Doublon de", "Statut", "Page imprimée", "Contrôles"]


def cle(outil):
    # Accents retirés, lettres grecques et autres lettres non latines gardées : avant le
    # 3 décembre 2026, « ψ(x) » et « ϑ(x) » donnaient la même clé et passaient pour doublons.
    texte = "".join(c for c in unicodedata.normalize("NFKD", outil) if not unicodedata.combining(c)).casefold()
    return re.sub(r"[\W_]+", " ", texte).strip()


def main():
    reponses = [Path(p) for p in sys.argv[1:]]
    if not reponses:
        sys.exit(__doc__)
    codes = cataloguer.msc()
    existant = list(csv.DictReader(open(CATALOGUE, encoding="utf-8"), delimiter=";")) if CATALOGUE.exists() else []
    nouvelles, remarques = [], []
    for reponse in reponses:
        pages = [int(p) for p in re.findall(r"\d+", reponse.stem)] or [0]
        lignes, notes = cataloguer.controler(reponse.read_text(encoding="utf-8"), codes, 0, 10**6, None)
        remarques += [f"{reponse.name} : {n}" for n in notes if "source" not in n and "hors du passage" not in n]
        nouvelles += lignes
    sources = {l["Source"] for l in nouvelles}
    gardees = [l for l in existant if l["Source"] not in sources]
    ids = {(l["Source"], l["Outil"], l["Page"]): l["ID"] for l in existant}
    suivant = max([int(l["ID"][4:]) for l in existant] or [0]) + 1
    noms = {cle(l["Outil"]): l["ID"] for l in gardees if not l["Doublon de"]}
    for l in nouvelles:
        ident = ids.get((l["Source"], l["Outil"], l["Page"]))
        if not ident:
            ident, suivant = f"OUT-{suivant:05d}", suivant + 1
        l["ID"], l["Statut"] = ident, "catalogué"
        k = cle(l["Outil"])
        l["Doublon de"] = noms.get(k, "") if not re.search(r"\d", k) else ""
        noms.setdefault(k, ident)
    with open(CATALOGUE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ENTETE, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(sorted(gardees + nouvelles, key=lambda l: l["ID"]))
    print(f"{len(nouvelles)} lignes fusionnées ; catalogue : {len(gardees) + len(nouvelles)} outils")
    print("\n".join(remarques))


# --- Fusion de la vague (3 décembre 2026, après les quatre audits) ---
# Contrôles mécaniques reportés par les audits 3 et 4 (memoire/catalogue/audits/2026-12-03-*-lot.md),
# écrits dans la colonne « Contrôles », séparés par « ; ». Ils signalent, ils ne corrigent rien :
#   a_completer        l'énoncé, les hypothèses ou « Fournit » portent « [à compléter] » ;
#   msc_inconnu        un code MSC proposé n'existait pas (« ? ») ;
#   remplissage        valeur de remplissage (« PLACEHOLDER ») ;
#   renvoi_page:N      l'énoncé cite une page N au-delà de la voisine ;
#   page_hors_lot      la page n'est pas dans le lot de 30 pages d'où vient la ligne ;
#   rappel_de:OUT-…    résultat numéroté (« Theorem 2.5.6 ») déjà catalogué à une page antérieure de la
#                      même source : la ligne cite probablement le résultat au lieu de l'énoncer ;
#   fournit_double:OUT-…  même « Fournit », mot pour mot, qu'une autre ligne de la même source.
# « Page » reste la page du PDF. « Page imprimée » vient d'un décalage estimé par source à partir des
# numéros lus en haut et en bas des pages extraites (decalages.json) ; vide si l'estimation est faible.
NUMERO = re.compile(r"\b(theorem|lemma|proposition|corollary|definition|claim|conjecture|fact|remark|"
                    r"exercise|problem|th[ée]or[èe]me|lemme|corollaire|d[ée]finition)s?\s+"
                    r"([A-Z]?\d+(?:\.\d+)*[a-z]?)", re.I)
RENVOI = re.compile(r"\b(?:p\.|pp\.|pages?)\s*(\d{1,4})", re.I)


def decalage(dossier):
    """Mode de (page PDF − numéro lu en tête ou en pied de page), avec sa part de pages qui l'appuient."""
    from collections import Counter
    votes, n = Counter(), 0
    for f in sorted((dossier / "pages").glob("p*.txt")):
        pdf = int(f.stem[1:])
        lignes = [l for l in f.read_text(encoding="utf-8", errors="ignore").splitlines() if l.strip()]
        if not lignes:
            continue
        n += 1
        vus = set()
        for l in lignes[:3] + lignes[-3:]:
            for m in re.findall(r"(?<![\d.\-])\(?(\d{1,4})\)?(?![\d.\-])", l):
                d = pdf - int(m)
                if -60 <= d <= 200 and d not in vus:
                    vus.add(d)
                    votes[d] += 1
    if not votes:
        return None, 0.0
    d, k = votes.most_common(1)[0]
    return d, round(k / max(n, 1), 3)


def vague(essai=False):
    import json
    import etendre
    codes = cataloguer.msc()
    existant = list(csv.DictReader(open(CATALOGUE, encoding="utf-8"), delimiter=";")) if CATALOGUE.exists() else []
    choisies = sorted(etendre.sources(), key=lambda s: s["cle"])
    cles = {s["cle"] for s in choisies}
    gardees = [l for l in existant if l["Source"] not in cles]
    # Une liste par clé : deux lignes d'une source peuvent partager nom et page ; chacune garde
    # son identifiant d'une fusion à l'autre (erreur corrigée le 3 décembre 2026).
    ids = {}
    for l in existant:
        ids.setdefault((l["Source"], l["Outil"], l["Page"]), []).append(l["ID"])
    suivant = max([int(l["ID"][4:]) for l in existant] or [0]) + 1
    decal, nouvelles, ecartees = {}, [], 0
    for s in choisies:
        d, part = decalage(etendre.EXTRAITS / etendre.slug(s["cle"]))
        decal[s["cle"]] = {"decalage": d, "appui": part, "retenu": d is not None and part >= 0.3}
        lignes_source = []
        for r in sorted((etendre.LOTS / etendre.slug(s["cle"])).glob("*.reponse.tsv")):
            p, q = map(int, re.findall(r"p(\d+)-(\d+)", r.name)[0])
            lignes, notes = cataloguer.controler(r.read_text(encoding="utf-8"), codes, p, q, s["cle"])
            ecartees += sum("écartée" in x for x in notes)
            for l in lignes:
                ctl = []
                if l["Page"].isdigit() and not p <= int(l["Page"]) <= q:
                    ctl.append("page_hors_lot")
                lignes_source.append((l, ctl))
        lignes_source.sort(key=lambda x: (int(x[0]["Page"]) if x[0]["Page"].isdigit() else 10**6))
        numeros, fournit = {}, {}
        for l, ctl in lignes_source:
            libres = ids.get((l["Source"], l["Outil"], l["Page"]), [])
            ident = libres.pop(0) if libres else None
            if not ident:
                ident, suivant = f"OUT-{suivant:05d}", suivant + 1
            l["ID"] = ident
            l["Statut"] = "preuve réfutée" if s["statut"] == "preuve-refutee" else "catalogué"
            texte = " ".join(l.get(c, "") for c in ("Énoncé en mots", "Hypothèses", "Fournit"))
            if "[à compléter]" in texte:
                ctl.append("a_completer")
            if "?" in l["MSC"]:
                ctl.append("msc_inconnu")
            if "PLACEHOLDER" in " ".join(l.values()):
                ctl.append("remplissage")
            if l["Page"].isdigit():
                pg = int(l["Page"])
                loin = sorted({int(m) for m in RENVOI.findall(l.get("Énoncé en mots", "") + " " + l.get("Hypothèses", ""))
                               if abs(int(m) - pg) > 1 and abs(int(m) - pg + (d or 0)) > 1})
                ctl += [f"renvoi_page:{m}" for m in loin]
            m = NUMERO.search(l["Outil"])
            if m:
                k = (m.group(1).lower()[:4], m.group(2))
                if k in numeros and numeros[k][1] != l["Page"]:
                    ctl.append(f"rappel_de:{numeros[k][0]}")
                numeros.setdefault(k, (ident, l["Page"]))
            f = cle(l.get("Fournit", ""))
            if f and len(f) > 15:
                if f in fournit:
                    ctl.append(f"fournit_double:{fournit[f]}")
                fournit.setdefault(f, ident)
            l["Page imprimée"] = (str(int(l["Page"]) - d) if decal[s["cle"]]["retenu"] and l["Page"].isdigit()
                                  and int(l["Page"]) - d > 0 else "")
            l["Contrôles"] = "; ".join(ctl)
            nouvelles.append(l)
    noms = {cle(l["Outil"]): l["ID"] for l in gardees if not l.get("Doublon de")}
    generiques = {"claim", "lemma", "theorem", "proposition", "corollary", "definition", "remark", "fact",
                  "example", "exercise", "conjecture", "problem", "lemme", "theoreme", "corollaire", "remarque"}
    for l in sorted(nouvelles, key=lambda l: l["ID"]):
        k = cle(l["Outil"])
        # Pas de doublon pour un nom numéroté, un nom générique (« Claim ») ou trop court (« P »).
        l["Doublon de"] = (noms.get(k, "") if not re.search(r"\d", k) and k not in generiques and len(k) >= 3
                           else "")
        noms.setdefault(k, l["ID"])
    tout = sorted(gardees + nouvelles, key=lambda l: l["ID"])
    from collections import Counter
    comptes = Counter(c.split(":")[0] for l in nouvelles for c in l["Contrôles"].split("; ") if c)
    print(f"{len(nouvelles)} lignes de {len(choisies)} sources ; {ecartees} lignes écartées (cellules) ; "
          f"catalogue : {len(tout)} outils ; doublons de nom : {sum(1 for l in tout if l.get('Doublon de'))}")
    print("contrôles :", dict(comptes.most_common()))
    print("décalages retenus :", sum(v["retenu"] for v in decal.values()), "sur", len(decal))
    if essai:
        return
    with open(CATALOGUE, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=ENTETE, delimiter=";", extrasaction="ignore")
        w.writeheader()
        w.writerows(tout)
    (Path(__file__).resolve().parent / "decalages.json").write_text(
        json.dumps(decal, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:2] == ["vague"]:
        vague("--essai" in sys.argv)
    else:
        main()
