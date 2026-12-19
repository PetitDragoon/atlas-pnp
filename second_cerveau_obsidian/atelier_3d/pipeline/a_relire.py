"""Après une mise à jour du coffre : prépare ce qui doit être relu par un agent.
Écrit donnees/lecture/groupes_a_nommer.json (groupes sans nom valable) et donnees/lecture/ponts_a_lire.json
(ponts du Top 40 sans phrase). Les réponses vont dans de nouveaux fichiers noms_lot*.json et ponts_phrases_lot*.json,
au même format que les précédents, puis on relance pipeline/assembler.py.

.venv/bin/python -I pipeline/a_relire.py
"""
import glob, json, os

ICI = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(os.path.dirname(ICI), "donnees")
a = json.load(open(os.path.join(D, "analyse.json"))); N = [x["r"] for x in a["notes"]]

memo = json.load(open(os.path.join(D, "noms_groupes.json"))) if os.path.exists(os.path.join(D, "noms_groupes.json")) else []
nommes = [set(e["membres"]) for e in memo if e["nom"] != "À nommer"]
groupes = []
for g in a["groupes"]:
    m = {N[i] for i, x in enumerate(a["notes"]) if x["g"] == g["id"]}
    if not any(len(m & e) / len(m | e) >= 0.5 for e in nommes):
        groupes.append({k: g[k] for k in ("id", "taille", "familles", "sources", "centraux", "bord")})

lus = set()
for f in glob.glob(os.path.join(D, "lecture", "ponts_phrases_lot*.json")):
    for p in json.load(open(f)): lus.add(frozenset((p["a"], p["b"])))
ponts = [dict(rang=p["top"], a=N[p["a"]], b=N[p["b"]], pilier_a=a["notes"][p["a"]]["p"], pilier_b=a["notes"][p["b"]]["p"],
              sim=p["sim"], score=p["score"])
         for p in sorted((p for p in a["ponts"] if p["top"]), key=lambda p: p["top"]) if frozenset((N[p["a"]], N[p["b"]])) not in lus]

os.makedirs(os.path.join(D, "lecture"), exist_ok=True)
json.dump(groupes, open(os.path.join(D, "lecture", "groupes_a_nommer.json"), "w"), ensure_ascii=False, indent=1)
json.dump(ponts, open(os.path.join(D, "lecture", "ponts_a_lire.json"), "w"), ensure_ascii=False, indent=1)
print(f"{len(groupes)} groupe(s) à nommer, {len(ponts)} pont(s) à lire")
