"""PNP : étape ajoutée au modèle de la skill — ponts des fiches de blocage.

Une fiche de blocage décrit son obstacle deux fois : avec le vocabulaire du cycle, et dans une section
« En mots simples » écrite pour un lecteur d'un autre domaine. Comparée en entier, la fiche ne trouve que
des voisines de sa propre série. Cette étape compare donc la seule section en mots simples à toutes les
notes du coffre, puis écarte la série : les notes à deux liens d'auteur au plus, les plus proches par la
fiche entière, les notes de navigation et les autres blocages. Ce qui reste est une liste de candidats à
lire, pas de liens établis.

Lit donnees/corpus.json, donnees/vecteurs.npy et donnees/vecteurs_notes.json (étapes corpus et plonger).
Écrit donnees/ponts_blocages.json, donnees/lecture/ponts_blocages_a_lire.json et « Ponts des blocages.md ».
Les lectures se déposent dans donnees/lecture/ponts_blocages_lus*.json :
    [{"blocage": "<chemin>", "note": "<chemin>", "verdict": "fort|evident|faible", "phrase": "…"}]

.venv/bin/python -I pipeline/ponts_blocages.py
"""
import glob, json, os, re, sys, urllib.parse, urllib.request
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__)); ATELIER = os.path.dirname(ICI); D = os.path.join(ATELIER, "donnees")
sys.path.insert(0, ICI); import reglages  # module voisin
from texte import nettoyer

R = reglages.lire(); MODELE, HOTE = R["modele"], R["hote"]
MOTIF = re.compile(R.get("blocages", r"-blocage-"))          # notes de blocage, reconnues à leur chemin
SECTION = R.get("section_simple", "En mots simples")          # section comparée
EXCLUS = int(R.get("blocages_voisins_exclus", 25))            # plus proches par la fiche entière, tenus pour la série
GARDES = int(R.get("blocages_candidats", 8))                  # candidats gardés par blocage
A_LIRE = int(R.get("blocages_a_lire", 3))                     # candidats proposés à la lecture par blocage
assert urllib.parse.urlparse(HOTE).hostname in ("127.0.0.1", "localhost")

corpus = json.load(open(os.path.join(D, "corpus.json"))); COFFRE = corpus["coffre"]; infos = corpus["notes"]
noms = json.load(open(os.path.join(D, "vecteurs_notes.json")))["notes"]; rang_de = {n: i for i, n in enumerate(noms)}
V = np.load(os.path.join(D, "vecteurs.npy")); V = V / np.linalg.norm(V, axis=1, keepdims=True)
hubs = set(corpus["hubs"])
voisins = {}
for a, b in corpus["liens"]:
    voisins.setdefault(a, set()).add(b); voisins.setdefault(b, set()).add(a)

def serie(note):
    """Notes à deux liens d'auteur au plus, sans traverser une note de navigation."""
    un = {v for v in voisins.get(note, ()) if v not in hubs}
    return un | {w for v in un for w in voisins.get(v, ()) if w not in hubs}

def section_simple(chemin):
    texte = open(os.path.join(COFFRE, chemin), encoding="utf-8").read()
    m = re.search(rf"^## {re.escape(SECTION)}[ \t]*\n(.*?)(?=^## |\Z)", texte, re.S | re.M)
    return nettoyer(m.group(1)).strip() if m else ""

def plonger(texte):
    req = urllib.request.Request(HOTE + "/api/embed", data=json.dumps({"model": MODELE, "input": [texte]}).encode(),
                                 headers={"Content-Type": "application/json"})
    try: v = np.asarray(json.load(urllib.request.urlopen(req, timeout=300))["embeddings"][0], np.float32)
    except OSError: raise SystemExit("Ollama ne répond pas : le démarrer, puis relancer cette étape.")
    return v / np.linalg.norm(v)

lus = {}
for f in sorted(glob.glob(os.path.join(D, "lecture", "ponts_blocages_lus*.json"))):
    for p in json.load(open(f, encoding="utf-8")): lus[(p["blocage"], p["note"])] = p

blocages = [n for n in noms if MOTIF.search(n)]
resultats, sans_section = [], []
for b in blocages:
    simple = section_simple(b)
    if not simple: sans_section.append(b); continue
    s = V @ plonger(simple); entier = V @ V[rang_de[b]]
    proches = {noms[j] for j in np.argsort(-entier)[:EXCLUS + 1]}
    ecartes = {b} | serie(b) | proches | hubs | set(blocages)
    z = (s - s.mean()) / s.std()
    ordre_entier = {noms[j]: k for k, j in enumerate(np.argsort(-entier))}   # rang 0 = la fiche elle-même
    candidats = []
    for j in np.argsort(-s):
        n = noms[j]
        if n in ecartes: continue
        lu = lus.get((b, n), {})
        candidats.append({"note": n, "titre": infos[n]["titre"], "famille": infos[n]["famille"],
                          "sim_simple": round(float(s[j]), 3), "z": round(float(z[j]), 2),
                          "sim_fiche": round(float(entier[j]), 3), "rang_fiche": ordre_entier[n],
                          "verdict": lu.get("verdict", "non lu"), "phrase": lu.get("phrase", "")})
        if len(candidats) == GARDES: break
    # Un pont lu puis relié par l'auteur rejoint la série : il sort des candidats, mais sa lecture reste affichée.
    gardes = {c["note"] for c in candidats}
    relies = [{"note": n, "titre": infos[n]["titre"] if n in infos else n, "verdict": p.get("verdict", ""), "phrase": p.get("phrase", "")}
              for (bb, n), p in lus.items() if bb == b and n not in gardes]
    resultats.append({"blocage": b, "titre": infos[b]["titre"], "mots_simples": simple,
                      "ecartes": len(ecartes & set(noms)), "candidats": candidats, "relies": relies})

json.dump({"modele": MODELE, "section": SECTION, "voisins_exclus": EXCLUS, "blocages": resultats, "sans_section": sans_section},
          open(os.path.join(D, "ponts_blocages.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
a_lire = [{"blocage": r["blocage"], "note": c["note"], "sim_simple": c["sim_simple"], "z": c["z"]}
          for r in resultats for c in r["candidats"][:A_LIRE] if c["verdict"] == "non lu"]
os.makedirs(os.path.join(D, "lecture"), exist_ok=True)
json.dump(a_lire, open(os.path.join(D, "lecture", "ponts_blocages_a_lire.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

L = ["# Ponts des blocages", "",
     f"*Généré par `pipeline/ponts_blocages.py`. Pour chaque fiche de blocage, la seule section « {SECTION} » est comparée "
     f"à toutes les notes du coffre (plongements `{MODELE}`). Sont écartées : les notes à deux liens d'auteur au plus, les "
     f"{EXCLUS} plus proches par la fiche entière, les notes de navigation et les autres blocages. Un candidat est une note à lire, "
     "pas un lien établi ; une phrase n'apparaît qu'après lecture des deux notes, et reste une hypothèse.*", "",
     "« z » situe la proximité du candidat parmi toutes les notes du coffre pour ce blocage. « Rang par la fiche entière » dit où "
     "la note se trouvait avant de ne garder que les mots simples.", ""]
for r in resultats:
    L += [f"## {r['titre']}", "", f"`{r['blocage']}` · {r['ecartes']} notes écartées comme série ou navigation", "",
          "> " + r["mots_simples"].replace("\n", " "), "",
          "| Candidat | Famille | Proximité | z | Rang par la fiche entière | Lecture |", "|---|---|---|---|---|---|"]
    for c in r["candidats"]:
        L.append(f"| {c['titre'].replace('|', '/')} · `{os.path.basename(c['note'])}` | {c['famille']} | {c['sim_simple']:.3f} | "
                 f"{c['z']:.2f} | {c['rang_fiche']} | {c['verdict']} |")
    L.append("")
    for c in r["candidats"]:
        if c["phrase"]: L += [f"- **{c['titre']}** ({c['verdict']}) : {c['phrase']}"]
    if any(c["phrase"] for c in r["candidats"]): L.append("")
    if r["relies"]:
        L += ["**Ponts lus, sortis des candidats** (reliés depuis par l'auteur, ou passés sous le seuil) :", ""]
        L += [f"- **{c['titre']}** ({c['verdict']}) : {c['phrase']}" for c in r["relies"]] + [""]
if sans_section:
    L += ["## Blocages sans section en mots simples", ""] + [f"- `{b}`" for b in sans_section] + [""]
open(os.path.join(ATELIER, "Ponts des blocages.md"), "w", encoding="utf-8").write("\n".join(L))
print(f"Ponts des blocages : {len(resultats)} blocage(s), {sum(len(r['candidats']) for r in resultats)} candidat(s), "
      f"{len(a_lire)} à lire, {len(sans_section)} sans section « {SECTION} »")
