"""Pilote de la version 2 des lignes « Fournit » et « Manque » (protocole gelé du 3 décembre 2026).

Le rédacteur est GPT (gpt-6.2-astra, effort très élevé), lancé par codex sans outils ni accès au disque :
il reçoit le texte des fiches dans sa consigne, jamais les lignes de la version 1 ni les résultats.
Les lignes produites restent hors des fiches (memoire/evaluation/2026-12-03-fm-v2/).

Depuis la racine du projet :
    python3 -B memoire/reecrire_lignes_v2.py lancer [--paralleles 4] [--taille 15]
    python3 -B memoire/reecrire_lignes_v2.py controler        # forme : format, ancrage, MSC, noms propres
    python3 -B memoire/reecrire_lignes_v2.py assembler DOSSIER  # copie des fiches avec les seules lignes v2
"""
import json
import re
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
DOSSIER = RACINE / "memoire/evaluation/2026-12-03-fm-v2"
sys.path.insert(0, str(RACINE / "memoire"))
from verifier_repasse import noms_propres  # noqa: E402

LIGNE = re.compile(r"^- \*\*(Fournit|Manque)\*\* — objet : (.+?) ; propriété : (.+?) ; cadre : (.+?) ; "
                   r"MSC : (\S+) — (ancrage : « (.+) »|\[Inférence\])$")

CONSIGNE = """Tu annotes des fiches d'un carnet de recherche mathématique, en français. Pour chaque fiche ci-dessous, \
écris la ou les lignes demandées (« Fournit », « Manque », ou les deux), une par ligne, au format EXACT :

- **Fournit** — objet : <objet mathématique nommé> ; propriété : <ce que la fiche garantit sur cet objet> ; cadre : <hypothèses et cadre> ; MSC : <code MSC 2020 à deux niveaux, par exemple 05C ou 68Q> — ancrage : « <phrase copiée mot pour mot dans la fiche> »
- **Manque** — objet : <objet mathématique nommé> ; propriété : <ce qu'il faudrait obtenir sur cet objet pour avancer> ; cadre : <hypothèses et cadre> ; MSC : <code à deux niveaux> — ancrage : « <phrase copiée mot pour mot dans la fiche> »

Règles :
1. « Fournit » : ce que la fiche établit ou fabrique. « Manque » : ce qui manque pour que le problème de la fiche avance (sa limite, son obstacle, sa question ouverte).
2. Nomme l'objet et la propriété avec leurs mots mathématiques précis (par exemple « projection existentielle d'un bloc sur ses ports », « revêtement fini », « polynôme multilinéaire sur le cube », « influence totale sous une loi produit »). Pas de formule vague du type « une borne sur un coût sous une hypothèse ».
3. Interdits : les noms propres (auteurs, lieux), les théorèmes et méthodes éponymes, les sigles de méthodes ou de classes, les numéros de cycle, de fiche ou d'affirmation. Décris la chose, pas le nom de qui l'a trouvée.
4. L'ancrage est une phrase (ou un morceau de phrase d'au moins huit mots) copiée exactement dans la fiche, caractère pour caractère, qui contient le fait décrit. Si le manque n'est écrit nulle part dans la fiche, remplace « ancrage : « … » » par [Inférence], pour « Manque » seulement.
5. Une seule ligne par champ demandé et par fiche ; tout tient sur une ligne ; n'utilise pas le caractère « ; » ailleurs que comme séparateur des cases.

Réponds uniquement par des blocs de la forme :
=== <identifiant de la fiche>
<ligne(s)>

"""


def echantillon():
    return json.loads((DOSSIER / "echantillon.json").read_text(encoding="utf-8"))


def demandes():
    e = echantillon()
    fiches = sorted(set(e["fournit"]) | set(e["manque"]))
    return [(f, [c for c, liste in (("Fournit", e["fournit"]), ("Manque", e["manque"])) if f in liste]) for f in fiches]


def lancer_lot(numero, lot):
    sortie_lot = DOSSIER / "lots" / f"lot-{numero:03d}.txt"
    if sortie_lot.exists():
        return numero, "déjà fait"
    corps = CONSIGNE
    for fiche, champs in lot:
        corps += f"\n=== {fiche}\nDemandé : {', '.join(champs)}\n--- début de la fiche ---\n"
        corps += (RACINE / fiche).read_text(encoding="utf-8") + "\n--- fin de la fiche ---\n"
    with tempfile.TemporaryDirectory(prefix="pnp-fmv2-") as tmp:
        sortie = Path(tmp) / "reponse.md"
        commande = ["codex", "-a", "never", "exec", "--ephemeral", "--skip-git-repo-check",
                    "--sandbox", "read-only", "--disable", "shell_tool", "--disable", "unified_exec",
                    "--disable", "apps", "--disable", "plugins", "--disable", "browser_use",
                    "-m", "gpt-6.2-astra", "-c", "model_reasoning_effort=xhigh",
                    "-C", tmp, "--json", "-o", str(sortie), "-"]
        proc = subprocess.run(commande, input=corps, capture_output=True, text=True)
        (DOSSIER / "journaux" / f"lot-{numero:03d}.jsonl").write_text(proc.stdout + proc.stderr, encoding="utf-8")
        if proc.returncode or not sortie.exists():
            return numero, f"échec (code {proc.returncode})"
        sortie_lot.write_text(sortie.read_text(encoding="utf-8"), encoding="utf-8")
    return numero, "fait"


def lancer(paralleles=4, taille=15):
    (DOSSIER / "lots").mkdir(parents=True, exist_ok=True)
    (DOSSIER / "journaux").mkdir(parents=True, exist_ok=True)
    d = demandes()
    lots = [d[i:i + taille] for i in range(0, len(d), taille)]
    (DOSSIER / "lots.json").write_text(json.dumps(lots, ensure_ascii=False, indent=1), encoding="utf-8")
    with ThreadPoolExecutor(paralleles) as ex:
        for numero, etat in ex.map(lambda x: lancer_lot(*x), enumerate(lots, 1)):
            print(f"lot {numero}/{len(lots)} : {etat}", flush=True)


def codes_msc():
    codes = set()
    for l in (RACINE / "memoire/msc2020.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        c = l.split("\t")[0]
        codes.add(c[:3] if c[2:3].isalpha() else c[:2])
    return codes


def normaliser(t):
    return " ".join(t.replace("’", "'").split())


def controler():
    attendus = {(f, c) for f, champs in demandes() for c in champs}
    msc = codes_msc()
    lignes, defauts = [], []
    for lot in sorted((DOSSIER / "lots").glob("lot-*.txt")):
        fiche = None
        for brut in lot.read_text(encoding="utf-8").splitlines():
            if brut.startswith("=== "):
                fiche = brut[4:].strip()
                continue
            if not brut.startswith("- **"):
                continue
            m = LIGNE.match(brut.strip())
            ligne = {"fiche": fiche, "champ": None, "texte": brut.strip(), "defauts": []}
            if not m:
                ligne["defauts"].append("format")
            else:
                ligne["champ"] = m[1]
                code = m[5].rstrip(".,")
                if code[:3] not in msc and code[:2] not in msc:
                    ligne["defauts"].append(f"MSC inconnu : {code}")
                if m[7] is not None:
                    if fiche and normaliser(m[7]) not in normaliser((RACINE / fiche).read_text(encoding="utf-8")):
                        ligne["defauts"].append("ancrage introuvable")
                elif m[1] == "Fournit":
                    ligne["defauts"].append("[Inférence] interdite pour Fournit")
                sans_formules = re.sub(r"\\\(.*?\\\)|\$[^$]*\$", " ", " ".join(m.group(2, 3, 4)))
                sans_formules = " ".join(w for w in sans_formules.split() if not re.search(r"[\d_^]", w))
                propres = noms_propres(sans_formules)
                if propres:
                    ligne["defauts"].append("noms propres : " + ", ".join(propres))
            lignes.append(ligne)
    vus = {(l["fiche"], l["champ"]) for l in lignes}
    manquants = sorted(attendus - vus)
    bonnes = [l for l in lignes if not l["defauts"] and (l["fiche"], l["champ"]) in attendus]
    # une seule ligne par (fiche, champ) : la première bonne
    uniques, deja = [], set()
    for l in bonnes:
        if (l["fiche"], l["champ"]) not in deja:
            deja.add((l["fiche"], l["champ"]))
            uniques.append(l)
    (DOSSIER / "lignes.jsonl").write_text("".join(json.dumps({k: l[k] for k in ("fiche", "champ", "texte")},
                                                             ensure_ascii=False) + "\n" for l in uniques), encoding="utf-8")
    (DOSSIER / "defauts.json").write_text(json.dumps({"defectueuses": [l for l in lignes if l["defauts"]],
                                                      "manquantes": manquants}, ensure_ascii=False, indent=1),
                                          encoding="utf-8")
    print(f"Attendues : {len(attendus)} ; reçues : {len(lignes)} ; bonnes et uniques : {len(uniques)} ; "
          f"défectueuses : {sum(bool(l['defauts']) for l in lignes)} ; manquantes : {len(manquants)}")


def assembler(dossier):
    dossier = Path(dossier)
    par_fiche = {}
    for l in (DOSSIER / "lignes.jsonl").read_text(encoding="utf-8").splitlines():
        x = json.loads(l)
        par_fiche.setdefault(x["fiche"], []).append(x["texte"])
    for fiche, lignes in par_fiche.items():
        cible = dossier / Path(fiche).relative_to("fiches")
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text((RACINE / fiche).read_text(encoding="utf-8").rstrip("\n") + "\n\n## Lignes v2\n\n"
                         + "\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{len(par_fiche)} fiches copiées dans {dossier}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "lancer":
        lancer(int(a[a.index("--paralleles") + 1]) if "--paralleles" in a else 4,
               int(a[a.index("--taille") + 1]) if "--taille" in a else 15)
    elif a and a[0] == "controler":
        controler()
    elif len(a) == 2 and a[0] == "assembler":
        assembler(a[1])
    else:
        print(__doc__)


# --- Bras 2 du pilote (seconde précision du protocole) : fiches entières, sans ligne. ---
def section(texte, titre):
    m = re.search(r"^## " + re.escape(titre) + r"[ \t]*\n(.*?)(?=^## |\Z)", texte, re.M | re.S)
    return " ".join(m.group(1).split()) if m else None


def bras_fiches_entieres(sortie):
    mots_sens = Path.home() / ".claude/skills/second-cerveau-ia/scripts/mots_sens.py"
    index = Path.home() / ".cache/second-cerveau/pnp"
    e = echantillon()
    vivier = set(e["fournit"]) | set(e["manque"])
    rel = json.loads((DOSSIER / "relations-au-gel.json").read_text(encoding="utf-8"))
    ident = lambda f: f.removeprefix("fiches/").removesuffix(".md")
    liees = {(a, b) for a, _, b in rel} | {(b, a) for a, _, b in rel}
    def fiche_de_note(note):
        base = Path(note).name.removesuffix(".md")
        for c in (f"fiches/{base}/README.md", f"fiches/{base}.md"):
            if (RACINE / c).exists():
                return c
        return None
    paires = []
    for f in e["manque"]:
        texte = (RACINE / f).read_text(encoding="utf-8")
        requete = section(texte, "En mots simples") or section(texte, "Questions et réponses")
        r = subprocess.run([sys.executable, "-I", str(mots_sens), "--index", str(index), "-k", "20", requete[:2000]],
                           capture_output=True, text=True)
        gardes = []
        for l in r.stdout.splitlines():
            m = re.match(r"\s*([\d.]+)\s+(.+?\.md)\s*:", l)
            if not m:
                continue
            g = fiche_de_note(m.group(2))
            if not g or g == f or g not in vivier or (ident(f), ident(g)) in liees or g in [x[2] for x in gardes]:
                continue
            gardes.append((float(m.group(1)), f, g))
            if len(gardes) == 3:
                break
        paires += gardes
    paires.sort(key=lambda x: (-x[0], x[1], x[2]))
    Path(sortie).write_text(json.dumps([{"score": s, "fiche": f, "autre": g} for s, f, g in paires[:30]],
                                       ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(paires)} paires possibles ; 30 gardées dans {sortie}")


if __name__ == "__main__" and sys.argv[1:2] == ["bras2"]:
    bras_fiches_entieres(DOSSIER / "bras2-fiches-entieres.json")
