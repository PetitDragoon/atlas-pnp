"""Test des corbeaux : confronter ce qui manque à chaque blocage au catalogue des outils.

Usage, depuis la racine du projet :
    python3 -I memoire/catalogue/corbeaux.py indexer             # plongements bge-m3 des 27 914 outils
    python3 -I memoire/catalogue/corbeaux.py chercher MANQUES.json SORTIE.json [--k 80]

Index par le sens : un plongement bge-m3 (Ollama local) par outil, sur le texte
« Outil. Énoncé. Fournit. Hypothèses. Cadre ». Il est rangé hors du dépôt, dans
bibliotheque/.extraits/_index-catalogue/ (vecteurs float32 et identifiants), car il se recalcule.
Recherche par les mots : BM25 sur le même texte, mots de plus de deux lettres, sans accents.
Fusion par les rangs (RRF, k = 60), comme mots_sens.py de la skill du second cerveau.
Le protocole qui emploie ce script est gelé dans memoire/evaluation/2026-12-03-corbeaux/protocole.md.
Depuis le 4 décembre 2026, chaque corbeau passe aussi un contrôle d'antériorité externe avant d'être
proposé comme piste : memoire/evaluation/2026-12-03-corbeaux/amendement-2026-12-04-anteriorite.md.
"""
import array
import csv
import json
import math
import re
import sys
import unicodedata
import urllib.request
from collections import Counter
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
CATALOGUE = RACINE / "memoire" / "catalogue-outils.csv"
INDEX = RACINE / "bibliotheque" / ".extraits" / "_index-catalogue"
MODELE = "bge-m3"


def outils():
    return list(csv.DictReader(open(CATALOGUE, encoding="utf-8"), delimiter=";"))


def texte(o):
    return ". ".join(o.get(c, "") for c in ("Outil", "Énoncé en mots", "Fournit", "Hypothèses", "Cadre"))


def plonger(textes):
    req = urllib.request.Request("http://localhost:11434/api/embed", method="POST",
                                 data=json.dumps({"model": MODELE, "input": textes}).encode(),
                                 headers={"Content-Type": "application/json"})
    vecs = json.load(urllib.request.urlopen(req, timeout=600))["embeddings"]
    out = []
    for v in vecs:
        n = math.sqrt(sum(x * x for x in v)) or 1.0
        out.append([x / n for x in v])
    return out


def indexer(lot=64):
    INDEX.mkdir(parents=True, exist_ok=True)
    os_ = outils()
    fait = INDEX / "ids.txt"
    deja = fait.read_text(encoding="utf-8").split() if fait.exists() else []
    vec = open(INDEX / "vecteurs.f32", "ab")
    ids = open(fait, "a", encoding="utf-8")
    reste = os_[len(deja):]
    for i in range(0, len(reste), lot):
        bloc = reste[i:i + lot]
        for o, v in zip(bloc, plonger([texte(o)[:2000] for o in bloc])):
            array.array("f", v).tofile(vec)
            ids.write(o["ID"] + "\n")
        vec.flush(); ids.flush()
        print(f"{len(deja) + i + len(bloc)}/{len(os_)}", flush=True)


def mots(t):
    t = "".join(c for c in unicodedata.normalize("NFKD", t) if not unicodedata.combining(c)).lower()
    return [m for m in re.findall(r"\w+", t) if len(m) > 2]


def bm25(requete, docs, k1=1.2, b=0.75):
    n = len(docs)
    moy = sum(len(d) for d in docs) / n
    df = Counter(m for d in docs for m in set(d))
    q = set(mots(requete))
    scores = []
    for i, d in enumerate(docs):
        tf = Counter(d)
        s = 0.0
        for m in q:
            if tf[m]:
                idf = math.log(1 + (n - df[m] + 0.5) / (df[m] + 0.5))
                s += idf * tf[m] * (k1 + 1) / (tf[m] + k1 * (1 - b + b * len(d) / moy))
        scores.append(s)
    return scores


def chercher(manques_json, sortie, k=80):
    os_ = outils()
    par_id = {o["ID"]: o for o in os_}
    ids = (INDEX / "ids.txt").read_text(encoding="utf-8").split()
    assert ids == [o["ID"] for o in os_], "index par le sens à refaire : catalogue changé"
    brut = array.array("f")
    brut.frombytes((INDEX / "vecteurs.f32").read_bytes())
    dim = len(brut) // len(ids)
    docs = [mots(texte(o)) for o in os_]
    resultat = {}
    for m in json.loads(Path(manques_json).read_text(encoding="utf-8")):
        q = plonger([m["requete"]])[0]
        sens = [sum(a * b for a, b in zip(q, brut[i * dim:(i + 1) * dim])) for i in range(len(ids))]
        lex = bm25(m["requete"] + " " + " ".join(m.get("mots_cles", [])), docs)
        rang_s = {i: r for r, i in enumerate(sorted(range(len(ids)), key=lambda i: -sens[i]))}
        rang_l = {i: r for r, i in enumerate(sorted(range(len(ids)), key=lambda i: -lex[i]))}
        fusion = sorted(range(len(ids)), key=lambda i: -(1 / (60 + rang_s[i]) + 1 / (60 + rang_l[i])))
        resultat[m["blocage"]] = [{"rang": r + 1, "ID": ids[i], "sens": round(sens[i], 4), "mots": round(lex[i], 3),
                                   **{c: par_id[ids[i]][c] for c in ("Outil", "Type", "Énoncé en mots", "Fournit",
                                                                     "Hypothèses", "Cadre", "MSC", "Source", "Page")}}
                                  for r, i in enumerate(fusion[:k])]
        print(m["blocage"], "→", resultat[m["blocage"]][0]["Outil"], flush=True)
    Path(sortie).write_text(json.dumps(resultat, ensure_ascii=False, indent=1), encoding="utf-8")


CHAMPS_JUGE = ("Outil", "Type", "Énoncé en mots", "Fournit", "Hypothèses", "Cadre", "Source", "Page")
CONSIGNE_JUGE = """Tu es juge, en posture adverse, d'un test de recherche mathématique. Réponds en français.

Un carnet de recherche bute sur un blocage : un ingrédient mathématique lui manque. Ci-dessous, le manque,
puis un test de reconnaissance, puis une liste d'outils mathématiques (théorèmes, lemmes, définitions,
techniques), chacun décrit par une ligne de catalogue tirée d'un livre ou d'un article, sous un code neutre.
Ces outils viennent de sources diverses ; certains peuvent n'avoir aucun rapport. Tu ne sais pas comment ils
ont été choisis. Juge chaque outil seul, sur sa ligne, sans supposer qu'au moins un convient.

Classe chaque outil :
- « fort » : l'outil, tel qu'énoncé, fournit une étape précise vers l'ingrédient manquant. Tu DOIS écrire
  (a) la traduction : quel objet du blocage joue quel rôle dans l'outil, et (b) le lemme qui resterait à
  démontrer pour conclure. Sans traduction précise, l'outil n'est pas fort. Une simple parenté de thème ne
  suffit jamais.
- « attendu » : l'outil touche le sujet et il est vrai, mais il n'apporte rien de précis au-delà de ce que
  le manque dit déjà, ou il est un fait général connu de quiconque travaille sur le blocage.
- « faible » : ressemblance de mots ou de thème seulement, ou aucun rapport.

Réponds uniquement par un objet JSON :
{"blocage": "<nom>", "verdicts": [{"code": "<code>", "verdict": "fort|attendu|faible",
  "raison": "<une ou deux phrases>", "traduction": "<si fort, sinon vide>", "reste": "<si fort, sinon vide>"}]}
avec un verdict pour chaque code, dans l'ordre de la liste.
"""


def paquets(candidats_json, tri_json, dossier, graine=20261203):
    import random
    dossier = Path(dossier)
    (dossier / "paquet-juge").mkdir(parents=True, exist_ok=True)
    cands = json.loads(Path(candidats_json).read_text(encoding="utf-8"))
    tri = json.loads(Path(tri_json).read_text(encoding="utf-8"))
    manques = {m["blocage"]: m for m in json.loads((dossier / "manques.json").read_text(encoding="utf-8"))}
    par_id = {o["ID"]: o for o in outils()}
    tous = sorted(par_id)
    hasard = random.Random(graine)
    cle, codes = {}, 0
    for b, liste in cands.items():
        t = [x["ID"] for x in tri.get(b, [])][:4]
        r = [x["ID"] for x in liste[:4]]
        leurres = []
        while len(leurres) < 2:
            i = hasard.choice(tous)
            if i not in t and i not in r and i not in leurres:
                leurres.append(i)
        bras = {}
        for nom, ids_ in (("T", t), ("R", r), ("L", leurres)):
            for i in ids_:
                bras.setdefault(i, []).append(nom)
        ordre = sorted(bras)
        random.Random(graine).shuffle(ordre)
        lignes = []
        for i in ordre:
            codes += 1
            code = f"X{codes:03d}"
            cle[code] = {"blocage": b, "ID": i, "bras": bras[i]}
            o = par_id[i]
            lignes.append(f"### {code}\n" + "\n".join(f"- {c} : {o.get(c, '')}" for c in CHAMPS_JUGE))
        m = manques[b]
        texte = (CONSIGNE_JUGE + f"\n## Blocage : {b}\n\n**Manque.** {m['manque']}\n\n**Test de reconnaissance.** "
                 f"{m['test']}\n\n## Outils ({len(lignes)})\n\n" + "\n\n".join(lignes) + "\n")
        (dossier / "paquet-juge" / f"{b.split('-')[0]}.md").write_text(texte, encoding="utf-8")
    (dossier / "cle.json").write_text(json.dumps(cle, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(cle)} paires dans {len(cands)} paquets")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["indexer"]:
        indexer()
    elif a[:1] == ["chercher"]:
        chercher(a[1], a[2], int(a[a.index("--k") + 1]) if "--k" in a else 80)
    elif a[:1] == ["paquets"]:
        paquets(a[1], a[2], a[3])
    else:
        print(__doc__)
