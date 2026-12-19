"""Étape 1 — lecture seule du coffre (chemin dans atelier.json) : périmètre, métadonnées, liens explicites, hubs.
Écrit donnees/corpus.json (notes + liens) et affiche un résumé chiffré. Ne modifie rien dans le coffre.

python3 -I pipeline/corpus.py
"""
import json, os, re, statistics, sys, unicodedata, urllib.parse
from collections import Counter, defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
ATELIER = os.path.dirname(ICI)
sys.path.insert(0, ICI); import reglages  # module voisin (python -I n'ajoute pas le dossier du script)
R = reglages.lire()
COFFRE = R["coffre"]
SORTIE = os.path.join(ATELIER, "donnees", "corpus.json")
os.makedirs(os.path.dirname(SORTIE), exist_ok=True)
N = lambda s: unicodedata.normalize("NFC", s)

# --- périmètre : les filtres d'Obsidian, lus dans app.json (chaîne = préfixe de chemin, /…/ = regex)
# Un dossier jamais ouvert dans Obsidian n'a pas ce fichier, et un coffre sans filtre n'a pas cette clé.
try:
    filtres = json.load(open(os.path.join(COFFRE, ".obsidian", "app.json"))).get("userIgnoreFilters", [])
except (OSError, ValueError):
    filtres = []
prefixes = [N(f) for f in filtres if not (f.startswith("/") and f.endswith("/") and len(f) > 1)]
regexes = [re.compile(f[1:-1]) for f in filtres if f.startswith("/") and f.endswith("/") and len(f) > 1]
def ignore(rel):
    return any(rel.startswith(p) for p in prefixes) or any(r.search(rel) for r in regexes)

notes, ignores, vides = {}, 0, []
for d, ds, fs in os.walk(COFFRE):
    ds[:] = [x for x in ds if not x.startswith(".")]
    for f in fs:
        if not f.endswith(".md"): continue
        p = os.path.join(d, f); rel = N(os.path.relpath(p, COFFRE))
        if ignore(rel): ignores += 1; continue
        txt = N(open(p, encoding="utf-8", errors="replace").read())
        if not txt.strip(): vides.append(rel); continue
        notes[rel] = txt
if not notes:
    sys.exit(f"Aucune note dans le périmètre : vérifier le chemin du coffre dans atelier.json ({COFFRE}).")
print(f"{len(notes)} notes dans le périmètre ({ignores} .md ignorés par les filtres, {len(vides)} vides : {vides[:5]})")

# --- métadonnées depuis la structure
def famille(rel): return rel.split("/")[0] if "/" in rel else "(racine)"
def source(rel):
    parts = rel.split("/")
    return parts[1] if parts[0] in R["dossiers_ouvrages"] and len(parts) > 2 else None
def titre(rel, txt):
    m = re.search(r"^#\s+(.+?)\s*$", txt, re.M)
    return m[1].strip() if m else os.path.basename(rel)[:-3]
TAG = re.compile(r"(?<![\w&/#])#([A-Za-zÀ-ÿ][\w\-/À-ÿ]*)")
AUTO = re.compile(r"\n## Liens Obsidian\s*\n.*?(?=\n## |\Z)", re.S)

# --- résolution des liens, comme Obsidian : chemin complet, puis fin de chemin, puis nom unique
par_chemin = {r[:-3]: r for r in notes}
par_nom = defaultdict(list)
for r in notes: par_nom[os.path.basename(r)[:-3]].append(r)
def resoudre_wiki(cible, depuis):
    c = N(cible.split("|")[0].split("#")[0].split("^")[0].strip().rstrip("\\"))  # PNP : barre d'alias échappée dans un tableau
    if not c: return depuis  # [[#ancre]] : lien interne à la note
    c = c[:-3] if c.endswith(".md") else c
    if c in par_chemin: return par_chemin[c]
    fin = [r for k, r in par_chemin.items() if k.endswith("/" + c)]
    if len(fin) == 1: return fin[0]
    cands = par_nom.get(os.path.basename(c), [])
    if len(cands) == 1: return cands[0]
    if cands:  # ambigu : Obsidian prend la plus proche du dossier courant
        dd = os.path.dirname(depuis)
        return max(cands, key=lambda r: len(os.path.commonprefix([os.path.dirname(r), dd])))
    return None

WIKI = re.compile(r"!?\[\[([^\]\n]+?)\]\]")
MDLINK = re.compile(r"(?<!!)\[[^\]\n]*\]\(([^)\s]+?\.md)(#[^)\s]*)?\)")
CODE = re.compile(r"```.*?```", re.S)
liens, non_resolus, hors_coffre = set(), Counter(), 0
nb_wiki = nb_md = 0; auto_notes = 0; tags_total = Counter(); auto_liens = set()
meta = {}
for rel, txt in notes.items():
    corps = CODE.sub("", txt)
    m_auto = AUTO.search(corps)
    if m_auto and "liaisons_obsidian.py" in corps: auto_notes += 1
    for m in WIKI.finditer(corps):
        nb_wiki += 1; t = resoudre_wiki(m[1], rel)
        if t is None: non_resolus[m[1].split("|")[0]] += 1
        elif t != rel:
            liens.add((rel, t))
            if m_auto and m_auto.start() <= m.start() < m_auto.end(): auto_liens.add((rel, t))
    for m in MDLINK.finditer(corps):
        u = m[1]
        if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", u): continue  # PNP : toute adresse à schéma (http, https, file) est externe
        nb_md += 1
        # Comme commun.resoudre : depuis le dossier de la note, puis depuis la racine du coffre
        # (liens écrits depuis la racine, règle « Noms et liens », et réglage « chemin absolu » d'Obsidian).
        u_dec = urllib.parse.unquote(u)
        if u_dec.startswith("/"): hors_coffre += 1; continue
        candidats = [N(os.path.normpath(os.path.join(os.path.dirname(rel), u_dec))), N(os.path.normpath(u_dec))]
        cible = next((c for c in candidats if c in notes), None)
        if cible is None:
            if candidats[0].startswith("..") and candidats[1].startswith(".."): hors_coffre += 1
            else: non_resolus[u] += 1
            continue
        if cible != rel: liens.add((rel, cible))
    tg = sorted(set(TAG.findall(re.sub(r"`[^`]*`", "", corps)))); tags_total.update(tg)
    meta[rel] = dict(titre=titre(rel, txt), famille=famille(rel), source=source(rel), tags=tg,
                     taille=len(txt), auto=bool(m_auto))

# --- degrés et hubs
voisins = defaultdict(set)
for a, b in liens: voisins[a].add(b); voisins[b].add(a)
deg = {r: len(voisins[r]) for r in notes}
STRUCT = re.compile(R["struct"], re.I)
d = sorted(deg.values()); q3 = d[int(len(d) * .75)]; q1 = d[int(len(d) * .25)]
seuil = q3 + 3 * (q3 - q1)  # valeur aberrante (règle de Tukey, très loin)
# les fiches concepts de fort degré restent des voisins valables (deux notes reliées au même concept sont déjà
# reliées par ton travail) : seul le degré des autres notes (agrégations d'ouvrages, fiches-index) en fait un hub
CONCEPTS = R["dossier_concepts"].strip("/") + "/"
hubs = sorted(r for r in notes if STRUCT.search(os.path.basename(r)) or (deg[r] > seuil and not r.startswith(CONCEPTS)))

tailles = sorted(m["taille"] for m in meta.values())
fam = Counter(m["famille"] for m in meta.values())
doublons_titres = {k: v for k, v in par_nom.items() if len(v) > 1}
json.dump(dict(coffre=COFFRE, notes=meta, liens=sorted(liens), liens_auto=sorted(auto_liens), hubs=hubs,
               seuil_hub=seuil, non_resolus=non_resolus.most_common()), open(SORTIE, "w"), ensure_ascii=False, indent=0)

print(f"\nFamilles : " + ", ".join(f"{k} {v}" for k, v in fam.most_common()))
print(f"Tailles (caractères) : médiane {statistics.median(tailles):,.0f} · 90e centile {tailles[int(len(tailles)*.9)]:,} · max {tailles[-1]:,} ({max(meta, key=lambda r: meta[r]['taille'])})")
print(f"Noms de fichiers en double : {len(doublons_titres)} (ex. {list(doublons_titres)[:6]})")
print(f"Tags en ligne : {len(tags_total)} distincts, top {tags_total.most_common(8)}")
print(f"\nWikiliens : {nb_wiki} · liens Markdown internes : {nb_md} (dont {hors_coffre} hors du coffre)")
print(f"Liens non résolus : {sum(non_resolus.values())} occurrences, {len(non_resolus)} cibles distinctes")
print(f"Arêtes explicites (paires orientées distinctes) : {len(liens)} · dont venant de « ## Liens Obsidian » : {len(auto_liens)} · notes avec cette section : {auto_notes}")
print(f"Degré : médiane {statistics.median(d)} · seuil hub {seuil} · hubs {len(hubs)}")
for r in sorted(notes, key=lambda r: -deg[r])[:8]: print(f"   {deg[r]:4}  {r}")
isoles = [r for r in notes if deg[r] == 0]
print(f"Notes sans aucun lien : {len(isoles)}")
