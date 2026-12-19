"""Étape 3 — plongements bge-m3 (Ollama local) de chaque note du périmètre, avec cache par morceau.
Lit donnees/corpus.json, nettoie le Markdown, découpe en morceaux, plonge ce qui n'est pas en cache,
puis écrit donnees/vecteurs.npy (une ligne par note, normalisée) et donnees/vecteurs_notes.json.
Une relance ne recalcule que les morceaux nouveaux ou modifiés.

.venv/bin/python -I pipeline/plonger.py [--essai 20]
"""
import argparse, hashlib, json, os, re, sqlite3, sys, time, urllib.parse, urllib.request
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__)); ATELIER = os.path.dirname(ICI); D = os.path.join(ATELIER, "donnees")
sys.path.insert(0, ICI); import reglages  # module voisin
_R = reglages.lire(); MODELE, HOTE = _R["modele"], _R["hote"]
TAILLE, CHEVAUCHEMENT, MAX_MORCEAUX, LOT = 4000, 400, 30, 8

ap = argparse.ArgumentParser(); ap.add_argument("--essai", type=int, default=0, help="ne traiter que N notes")
a = ap.parse_args()
assert urllib.parse.urlparse(HOTE).hostname in ("127.0.0.1", "localhost")
corpus = json.load(open(os.path.join(D, "corpus.json")))
COFFRE = corpus["coffre"]; notes = sorted(corpus["notes"])
if a.essai: notes = notes[:a.essai]

from texte import nettoyer  # module voisin (python -I n'ajoute pas le dossier du script)

def decouper(t):
    sections = re.split(r"\n(?=#{1,4} )", t); morceaux, cour = [], ""
    for s in sections:
        while len(s) > TAILLE:  # section trop longue : coupe aux paragraphes, sinon net
            cut = s.rfind("\n\n", 0, TAILLE); cut = cut if cut > TAILLE // 2 else TAILLE
            if cour: morceaux.append(cour); cour = ""
            morceaux.append(s[:cut]); s = s[max(0, cut - CHEVAUCHEMENT):]
        if len(cour) + len(s) > TAILLE and cour:
            morceaux.append(cour); cour = cour[-CHEVAUCHEMENT:]
        cour += ("\n" if cour else "") + s
    if cour.strip(): morceaux.append(cour)
    if len(morceaux) > MAX_MORCEAUX:  # notes géantes : échantillon régulier
        idx = np.linspace(0, len(morceaux) - 1, MAX_MORCEAUX).round().astype(int)
        morceaux = [morceaux[i] for i in sorted(set(idx))]
    return morceaux

cache = sqlite3.connect(os.path.join(D, "cache_plongements.sqlite"))
cache.execute("create table if not exists v(cle text primary key, vec blob)")
cle = lambda txt: hashlib.sha256((MODELE + "\x00" + txt).encode()).hexdigest()

plan = []  # (note, [(texte, clé)])
for r in notes:
    m = corpus["notes"][r]
    entete = f"{m['titre']} — {m['famille']}" + (f" — {m['source']}" if m["source"] else "") + "\n"
    ms = [entete + x for x in decouper(nettoyer(open(os.path.join(COFFRE, r), encoding="utf-8").read())) if x.strip()]
    if not ms: ms = [entete]
    plan.append((r, [(x, cle(x)) for x in ms]))
tous = {k: x for _, ms in plan for x, k in ms}
connus = {k for (k,) in cache.execute("select cle from v")}
a_faire = [(k, x) for k, x in tous.items() if k not in connus]
print(f"{len(plan)} notes, {len(tous)} morceaux, {len(a_faire)} à calculer ({len(tous) - len(a_faire)} en cache)", flush=True)

def plonger(textes):
    req = urllib.request.Request(HOTE + "/api/embed", data=json.dumps({"model": MODELE, "input": textes}).encode(),
                                 headers={"Content-Type": "application/json"})
    for essai in range(5):
        try: return json.load(urllib.request.urlopen(req, timeout=900))["embeddings"]
        except Exception as e:
            print(f"  erreur Ollama ({e}), nouvel essai dans {10 * (essai + 1)} s", flush=True); time.sleep(10 * (essai + 1))
    raise SystemExit("Ollama ne répond plus : relance le script, le cache garde ce qui est fait.")

t0 = time.time()
for i in range(0, len(a_faire), LOT):
    lot = a_faire[i:i + LOT]
    vs = plonger([x for _, x in lot])
    cache.executemany("insert or replace into v values(?,?)", [(k, np.asarray(v, np.float32).tobytes()) for (k, _), v in zip(lot, vs)])
    cache.commit()
    n = i + len(lot); dt = time.time() - t0
    if n % 200 < LOT or n == len(a_faire):
        reste = (len(a_faire) - n) / (n / dt) if n else 0
        print(f"  {n}/{len(a_faire)} morceaux · {n / dt:.2f}/s · reste ≈ {reste / 60:.0f} min", flush=True)

V = []
for r, ms in plan:
    vs = [np.frombuffer(cache.execute("select vec from v where cle=?", (k,)).fetchone()[0], np.float32) for _, k in ms]
    w = np.array([len(x) for x, _ in ms], np.float32)
    v = (np.stack(vs) * w[:, None]).sum(0) / w.sum()
    V.append(v / np.linalg.norm(v))
V = np.stack(V)
suffixe = f"_essai{a.essai}" if a.essai else ""
np.save(os.path.join(D, f"vecteurs{suffixe}.npy"), V)
json.dump({"modele": MODELE, "notes": [r for r, _ in plan], "morceaux": {r: len(ms) for r, ms in plan}},
          open(os.path.join(D, f"vecteurs_notes{suffixe}.json"), "w"), ensure_ascii=False)
print(f"Terminé : {V.shape[0]} notes × {V.shape[1]} dimensions en {(time.time() - t0) / 60:.1f} min", flush=True)
