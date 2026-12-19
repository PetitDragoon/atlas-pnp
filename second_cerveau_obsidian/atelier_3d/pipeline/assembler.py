"""Étape 5 — assemble les données de l'interface (app/data.js) et l'export « Ponts cachés.md ».
Lit donnees/analyse.json, les noms de groupes et les phrases des ponts écrits après lecture des notes
(donnees/lecture/noms_lot*.json, ponts_phrases_lot*.json), et un court extrait de chaque note (lecture seule du coffre).

Les noms sont gardés d'une relance à l'autre dans donnees/noms_groupes.json, avec la liste des notes du groupe :
si les groupes bougent après une mise à jour du coffre, chaque nouveau groupe reprend le nom du groupe nommé
qui partage le plus de notes avec lui (indice de Jaccard ≥ 0,5), sinon il est signalé « à nommer ».

.venv/bin/python -I pipeline/assembler.py
"""
import glob, json, os, re, sys
from collections import Counter

ICI = os.path.dirname(os.path.abspath(__file__)); ATELIER = os.path.dirname(ICI); D = os.path.join(ATELIER, "donnees")
sys.path.insert(0, ICI); from texte import nettoyer; import reglages  # modules voisins (python -I n'ajoute pas le dossier du script)
R = reglages.lire()

a = json.load(open(os.path.join(D, "analyse.json")))
corpus = json.load(open(os.path.join(D, "corpus.json"))); COFFRE = corpus["coffre"]
notes = a["notes"]; N = [x["r"] for x in notes]; idx = {r: i for i, r in enumerate(N)}

# --- noms des groupes : lectures du jour, puis mémoire des relances précédentes
memo_f = os.path.join(D, "noms_groupes.json")
memo = json.load(open(memo_f)) if os.path.exists(memo_f) else []
lus = {}
for f in sorted(glob.glob(os.path.join(D, "lecture", "noms_lot*.json"))):
    for g in json.load(open(f)): lus[g["id"]] = g
membres = {g["id"]: sorted(N[i] for i, x in enumerate(notes) if x["g"] == g["id"]) for g in a["groupes"]}
nouveau_memo, a_nommer = [], []
for g in a["groupes"]:
    m = set(membres[g["id"]])
    l = lus.get(g["id"])
    best = max((e for e in memo if e["nom"] != "À nommer"),
               key=lambda e: len(m & set(e["membres"])) / len(m | set(e["membres"])), default=None)
    j = len(m & set(best["membres"])) / len(m | set(best["membres"])) if best else 0
    # une lecture vaut pour ce groupe si la plupart des notes lues en font toujours partie
    if l and sum(r in m for r in l["notes_lues"]) >= 0.6 * len(l["notes_lues"]): nom, desc = l["nom"], l["description"]
    elif j >= 0.5: nom, desc = best["nom"], best["description"]
    else:
        nom, desc = "À nommer", "Groupe pas encore nommé : pipeline/a_relire.py prépare ses notes à lire."; a_nommer.append(g["id"])
    g["nom"], g["description"] = nom, desc
    if nom == "À nommer":  # nom provisoire affiché : la famille la plus présente, jamais présenté comme un vrai nom
        g["nom"] = f"À nommer · {g['familles'][0][0]}" if g.get("familles") else nom
    nouveau_memo.append(dict(nom=nom, description=desc, membres=sorted(m)))
json.dump(nouveau_memo, open(memo_f, "w"), ensure_ascii=False, indent=0)

# --- ponts : phrases écrites après lecture des deux notes ; Top 20 = « fort » puis « évident », par score
phr = {}
for f in sorted(glob.glob(os.path.join(D, "lecture", "ponts_phrases_lot*.json"))):
    for p in json.load(open(f)): phr[frozenset((p["a"], p["b"]))] = p
ponts = a["ponts"]
for p in ponts:
    q = phr.get(frozenset((N[p["a"]], N[p["b"]])))
    if q: p.update(verdict=q["verdict"], raison=q.get("raison_verdict", ""), phrase=q["phrase"], usage=q.get("usage", q.get("usage_livre", "")))
rang_v = {"fort": 0, "evident": 1}
lus_p = sorted([p for p in ponts if p.get("verdict") in rang_v], key=lambda p: (rang_v[p["verdict"]], -p["score"]))
top = lus_p[:20]
for p in ponts: p["top"] = 0
for k, p in enumerate(top, 1): p["top"] = k

# --- extraits (lecture seule)
def extrait(r):
    t = nettoyer(open(os.path.join(COFFRE, r), encoding="utf-8").read())
    t = re.sub(r"^#+ .*$", "", t, flags=re.M)  # sans les titres
    t = re.sub(r"\s+", " ", t).strip()
    return t[:420] + ("…" if len(t) > 420 else "")
for x in notes: x["e"] = extrait(x["r"])

data = dict(notes=notes, explicites=a["explicites"], semantiques=a["semantiques"], groupes=a["groupes"],
            ponts=ponts, stats=a["stats"], non_resolus=len(corpus["non_resolus"]),
            occurrences_non_resolues=sum(c for _, c in corpus["non_resolus"]),
            reglages=dict(titre=R["titre"], surtitre=R["surtitre"], nom_obsidian=R["nom_obsidian"]))
os.makedirs(os.path.join(ATELIER, "app"), exist_ok=True)
with open(os.path.join(ATELIER, "app", "data.js"), "w") as f:
    f.write("window.ATELIER = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")

# --- export Markdown du Top 20
def pil(i): return notes[i]["p"] or "—"
lignes = ["# Ponts cachés — Top 20", "",
          "*Généré par `pipeline/assembler.py`. Deux notes très proches par le sens (plongements `bge-m3`), sans lien direct "
          "ni voisin commun hors hubs, de sources différentes. Chaque phrase a été écrite après lecture des deux notes : "
          "c'est une hypothèse de lien, pas un fait.*", "",
          "Score de surprise = (z de la similarité + 10 × similarité corrigée de la généralité des notes) × 1,2 si les familles "
          "diffèrent × 1,4 si les piliers diffèrent. Détails dans `references/explorer.md` de la skill.", ""]
for p in top:
    i, j = p["a"], p["b"]
    lignes += [f"## {p['top']}. {notes[i]['t']} ↔ {notes[j]['t']}", "",
               f"- **A** : `{N[i]}` ({pil(i)})", f"- **B** : `{N[j]}` ({pil(j)})",
               f"- **Scores** : similarité {p['sim']:.3f} · surprise {p['score']:.2f} · verdict à la lecture : {p['verdict']}", "",
               f"{p['phrase']}", "", f"*Usage* : {p['usage']}", ""]
open(os.path.join(ATELIER, "Ponts cachés.md"), "w").write("\n".join(lignes))

v = Counter(p.get("verdict", "non lu") for p in ponts[:200])
print(f"data.js : {len(notes)} notes, {len(a['explicites'])} + {len(a['semantiques'])} arêtes, {len(a['groupes'])} groupes "
      f"({len(a_nommer)} à nommer), {len(ponts)} ponts (verdicts : {dict(v)}), Top 20 : {len(top)}")
print(f"taille : {os.path.getsize(os.path.join(ATELIER, 'app', 'data.js')) / 1e6:.1f} Mo")
