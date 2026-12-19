"""Étape 4 — graphe combiné, projection 3D, groupes, ponts cachés.
Lit donnees/corpus.json et donnees/vecteurs.npy, écrit donnees/analyse.json (tout ce dont l'interface a besoin,
sauf les noms de groupes et les phrases des ponts, ajoutés par pipeline/assembler.py).

.venv/bin/python -I pipeline/analyser.py
"""
import json, os, re, sys, warnings
from collections import Counter, defaultdict
import numpy as np

warnings.filterwarnings("ignore")
ICI = os.path.dirname(os.path.abspath(__file__)); ATELIER = os.path.dirname(ICI); D = os.path.join(ATELIER, "donnees")
K_SEM, K_CANDIDATS, GRAINE = 8, 15, 42
sys.path.insert(0, ICI); import reglages  # module voisin (python -I n'ajoute pas le dossier du script)
R = reglages.lire()

corpus = json.load(open(os.path.join(D, "corpus.json")))
ordre = json.load(open(os.path.join(D, "vecteurs_notes.json")))["notes"]
V = np.load(os.path.join(D, "vecteurs.npy")).astype(np.float32)
assert sorted(ordre) == sorted(corpus["notes"]), "vecteurs périmés : relance pipeline/plonger.py"
notes = ordre; n = len(notes); idx = {r: i for i, r in enumerate(notes)}
meta = corpus["notes"]; hubs = set(corpus["hubs"])
est_hub = np.array([r in hubs for r in notes])

# --- liens explicites (non orientés) et voisins hors hubs
explicite = defaultdict(set)
for a, b in corpus["liens"]:
    if a in idx and b in idx: explicite[idx[a]].add(idx[b]); explicite[idx[b]].add(idx[a])
voisins_sans_hub = {i: {j for j in explicite[i] if not est_hub[j]} for i in range(n)}

# --- similarité, voisins sémantiques
S = V @ V.T; np.fill_diagonal(S, -1)
ordre_sim = np.argsort(-S, axis=1)
haut = np.triu_indices(n, 1); toutes = S[haut]
mu, sigma = float(toutes.mean()), float(toutes.std())
p99 = float(np.percentile(toutes, 99))
# « généralité » d'une note : sa similarité moyenne à ses 10 plus proches voisins (une note qui ressemble à tout
# a des voisins proches sans que cela dise quoi que ce soit) ; sert à corriger le score des ponts (méthode CSLS)
r10 = np.take_along_axis(S, ordre_sim[:, :10], 1).mean(1)

# --- origine (pour écarter les ponts triviaux) et pilier dominant
PILIER = re.compile(R["pilier"])
MEME = [d.strip("/") + "/" for d in R["dossiers_meme_origine"]]
def sous_dossier_meme(r):  # « Vidéos/Analyses/<vidéo>/… » -> « <vidéo> »
    for d in MEME:
        if r.startswith(d) and "/" in r[len(d):]: return r[len(d):].split("/")[0]
    return None
def origine(r):
    m = meta[r]
    if m["source"]: return "src:" + m["source"]
    s = sous_dossier_meme(r)
    return "vid:" + s if s else "note:" + r
def auteur(r):
    m = meta[r]; base = m["source"] or os.path.basename(r)[:-3]
    p = r.split("/")
    if m["source"] or "Sources" in p or p[0] in R["familles_a_auteur"] or re.search(r" - .*\(\d{4}", base):
        a = re.split(r"\s+-\s+|\s+&\s+|,", base)[0].strip().lower()
        s = sous_dossier_meme(r)
        if s: a = re.split(r"\s+-\s+", s)[0].strip().lower()
        a = a.split()[0] if a else ""  # premier mot : « CFA Institute » et « CFA », « He et al. » et « He, Lv… »
        return a if len(a) > 1 else None
    return None
# notes « méta » (audits, comptes rendus de lots de lecture, racine) : visibles, mais jamais candidates aux ponts
# Dans un coffre surtout à plat, les notes à la racine sont les vraies notes : les écarter ne laisserait aucun pont.
motif_meta = R["meta"]
if motif_meta == reglages.DEFAUTS["meta"] and sum("/" not in r for r in notes) * 2 >= len(notes):
    motif_meta = r"^Audits[^/]*/|/Lisez-moi\.md$|/_[^/]+/"
    print("Coffre surtout à plat : les notes à la racine restent candidates.")
META = re.compile(motif_meta)
orig = [origine(r) for r in notes]; aut = [auteur(r) for r in notes]
est_meta = [bool(META.search(r)) for r in notes]
# sources et auteurs déjà reliés à une note par ton travail : un pont vers une autre note de la même source est trivial
orig_reliees = [{orig[k] for k in explicite[i]} for i in range(n)]
aut_relies = [{aut[k] for k in explicite[i] if aut[k]} for i in range(n)]
fam = [meta[r]["famille"] for r in notes]

pilier = []
for i, r in enumerate(notes):
    if PILIER.match(fam[i]): pilier.append(fam[i]); continue
    c = Counter(fam[j] for j in voisins_sans_hub[i] if PILIER.match(fam[j]))
    if not c:  # pas de lien vers un pilier : on regarde les 10 plus proches voisins sémantiques
        c = Counter(fam[j] for j in ordre_sim[i, :10] if PILIER.match(fam[j]))
    pilier.append(c.most_common(1)[0][0] if c else None)

# --- projection et groupes
import umap
from sklearn.cluster import HDBSCAN
# réglages pensés pour ~1 000 à 2 000 notes, réduits automatiquement pour un petit coffre
VOIS = min(15, n - 1); INIT = "spectral" if n >= 50 else "random"
X3 = umap.UMAP(n_components=3, n_neighbors=VOIS, min_dist=0.4, spread=1.6, metric="cosine", init=INIT, random_state=GRAINE).fit_transform(V)
X10 = umap.UMAP(n_components=min(10, n - 2), n_neighbors=VOIS, min_dist=0.0, metric="cosine", init=INIT, random_state=GRAINE).fit_transform(V)
lab = HDBSCAN(min_cluster_size=max(3, min(14, n // 25)), min_samples=min(5, max(2, n // 50))).fit_predict(X10)
if (lab < 0).all(): lab[:] = 0  # coffre trop petit ou trop homogène : un seul groupe
bruit = lab < 0
# le bruit est rattaché au groupe le plus proche (centre en 10 dimensions) et signalé « en bordure »
centres = {g: X10[lab == g].mean(0) for g in set(lab) if g >= 0}
gs = sorted(centres); C = np.stack([centres[g] for g in gs])
for i in np.where(bruit)[0]: lab[i] = gs[int(np.argmin(((C - X10[i]) ** 2).sum(1)))]
# renumérotation par taille décroissante
taille = Counter(lab); renum = {g: k for k, (g, _) in enumerate(taille.most_common())}
lab = np.array([renum[g] for g in lab]); ng = len(renum)
X3 = (X3 - X3.mean(0)); X3 = X3 / np.abs(X3).max() * 100

# --- échantillons pour nommer les groupes : les plus centraux (vecteur moyen) et quelques-uns en bordure
groupes = []
for g in range(ng):
    m = np.where(lab == g)[0]
    c = V[m].mean(0); c /= np.linalg.norm(c); sc = V[m] @ c
    o = m[np.argsort(-sc)]
    centraux = [notes[i] for i in o if not est_hub[i]][:10]
    bord = [notes[i] for i in o[::-1] if not est_hub[i]][:3]
    groupes.append(dict(id=g, taille=int(len(m)), bordure=int(bruit[m].sum()),
                        familles=Counter(fam[i] for i in m).most_common(4),
                        sources=Counter(meta[notes[i]]["source"] for i in m if meta[notes[i]]["source"]).most_common(4),
                        centraux=centraux, bord=bord,
                        centre3=X3[m].mean(0).round(2).tolist()))

# --- ponts cachés
cands = set()
for i in range(n):
    for j in ordre_sim[i, :K_CANDIDATS]:
        if S[i, j] >= p99: cands.add((min(i, j), int(max(i, j))))
ponts, ecartes = [], Counter()
for i, j in cands:
    if est_hub[i] or est_hub[j]: ecartes["hub"] += 1; continue
    if est_meta[i] or est_meta[j]: ecartes["note méta"] += 1; continue
    if j in explicite[i]: ecartes["lien direct"] += 1; continue
    if voisins_sans_hub[i] & voisins_sans_hub[j]: ecartes["voisin commun"] += 1; continue
    if orig[i] == orig[j]: ecartes["même source"] += 1; continue
    if aut[i] and aut[i] == aut[j]: ecartes["même auteur"] += 1; continue
    if orig[j] in orig_reliees[i] or orig[i] in orig_reliees[j] or (aut[j] and aut[j] in aut_relies[i]) \
            or (aut[i] and aut[i] in aut_relies[j]): ecartes["source déjà reliée"] += 1; continue
    s = float(S[i, j]); csls = s - (r10[i] + r10[j]) / 2
    w_fam = 1.0 if fam[i] == fam[j] else 1.2
    w_pil = 1.4 if (pilier[i] and pilier[j] and pilier[i] != pilier[j]) else 1.0
    z = (s - mu) / sigma
    score = (z + 10 * csls) * w_fam * w_pil
    ponts.append(dict(a=i, b=j, sim=round(s, 4), z=round(z, 2), csls=round(float(csls), 4), w_fam=w_fam, w_pil=w_pil,
                      score=round(score, 3)))
ponts.sort(key=lambda p: -p["score"])
# Top 20 varié : une note apparaît au plus deux fois
# Top varié : une note au plus deux fois, et une seule paire par couple d'ouvrages (fiches d'un même livre dans deux piliers)
cle_t = lambda i: aut[i] or orig[i]
top, vus, couples = [], Counter(), set()
for p in ponts:
    c = frozenset((cle_t(p["a"]), cle_t(p["b"])))
    if vus[p["a"]] < 2 and vus[p["b"]] < 2 and c not in couples:
        top.append(p); vus[p["a"]] += 1; vus[p["b"]] += 1; couples.add(c)
    if len(top) == 40: break  # 40 candidats relus ; les 20 meilleurs après lecture forment le Top 20
for k, p in enumerate(ponts): p["top"] = next((r + 1 for r, q in enumerate(top) if q is p), 0)

# --- arêtes sémantiques affichées : les K_SEM plus proches voisins au-dessus du 90e centile
p90 = float(np.percentile(toutes, 90))
sem = {}
for i in range(n):
    for j in ordre_sim[i, :K_SEM]:
        if S[i, j] >= p90: sem[(min(i, j), int(max(i, j)))] = round(float(S[i, j]), 4)
exp_aretes = sorted({(min(a, b), max(a, b)) for a in explicite for b in explicite[a]})

def court(r):
    m = meta[r]; base = os.path.basename(r)[:-3]; p = r.split("/")
    parent = m["source"] or (p[-2] if len(p) > 1 else "")
    return base, parent

out = dict(
    notes=[dict(r=r, t=meta[r]["titre"], f=fam[i], s=meta[r]["source"], p=pilier[i], h=bool(est_hub[i]),
                g=int(lab[i]), b=bool(bruit[i]), x=X3[i].round(2).tolist(), deg=len(explicite[i]),
                v=[[int(j), round(float(S[i, j]), 3)] for j in ordre_sim[i, :K_SEM]]) for i, r in enumerate(notes)],
    explicites=exp_aretes, semantiques=[[a, b, s] for (a, b), s in sorted(sem.items())],
    groupes=groupes, ponts=ponts[:200],
    stats=dict(mu=mu, sigma=sigma, p90=p90, p99=p99, candidats=len(cands), ecartes=dict(ecartes), ponts=len(ponts),
               groupes=ng, bruit=int(bruit.sum()), hubs=int(est_hub.sum())))
json.dump(out, open(os.path.join(D, "analyse.json"), "w"), ensure_ascii=False, default=lambda o: o.item())

print(f"{n} notes · {len(exp_aretes)} arêtes explicites · {len(sem)} arêtes sémantiques (90e centile {p90:.3f})")
print(f"Similarité : moyenne {mu:.3f}, écart-type {sigma:.3f}, 99e centile {p99:.3f}")
print(f"Groupes : {ng} (bruit rattaché : {int(bruit.sum())}) · tailles {[g['taille'] for g in groupes]}")
print(f"Ponts : {len(cands)} paires candidates, écartées {dict(ecartes)}, retenues {len(ponts)}")
for p in top:
    print(f"  {p['score']:6.2f}  sim {p['sim']:.3f}  [{pilier[p['a']]} | {pilier[p['b']]}]\n     {notes[p['a']]}\n   ↔ {notes[p['b']]}")
