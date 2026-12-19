"""Rejoue les questions gelées de l'évaluation « méthodes » (29 novembre 2026) et enregistre les classements.

Depuis la racine du projet :
    python3 -B memoire/evaluation/2026-11-29-methodes-rejouer.py avant
    python3 -B memoire/evaluation/2026-11-29-methodes-rejouer.py apres

Écrit memoire/evaluation/2026-11-29-methodes-<moment>.json : les dix premières fiches de chaque méthode pour
chaque question, et, pour la série (a), le rappel à 5, la réussite à 5 et le rang de la première fiche attendue,
ventilés par type de question. La série (b) n'a pas de fiche attendue : ses classements sont jugés à l'aveugle
plus tard, avant et après ensemble (voir le protocole). N'écrit rien d'autre.
"""
import json, os, re, subprocess, sys, datetime, zoneinfo
from pathlib import Path

sys.dont_write_bytecode = True
ICI = Path(__file__).resolve().parent
RACINE = ICI.parents[1]
sys.path.insert(0, str(RACINE))
import memoire  # noqa: E402

INDEX = Path.home() / ".cache/second-cerveau/pnp"
MOTS_SENS = Path.home() / ".claude/skills/second-cerveau-ia/scripts/mots_sens.py"
COFFRE = RACINE / "second_cerveau_obsidian/Second cerveau PNP"


def identifiant(nom_note):
    """Nom de note du coffre → identifiant de fiche du carnet."""
    base = Path(nom_note).name.removesuffix(".md")
    return f"{base}/README" if (RACINE / "fiches" / base / "README.md").exists() else base


def p_mots(q):
    return [l.split(" · ")[0] for l in memoire.par_mots(q)]


def p_sens(q):
    return [l.split(" · ")[0] for l in memoire.par_sens(q) if not l.startswith("  ") and " · " in l]


def s_mots_sens(q):
    if not (INDEX / "manifeste.json").exists():
        return None
    r = subprocess.run([sys.executable, "-I", str(MOTS_SENS), "--index", str(INDEX), "-k", "20", q],
                       capture_output=True, text=True, cwd=COFFRE.parent)
    vus = []
    for ligne in r.stdout.splitlines():
        m = re.match(r"\s*[\d.]+\s+(.+?\.md)\s*:", ligne)
        if m:
            i = identifiant(m.group(1))
            if i not in vus:
                vus.append(i)
    return vus


METHODES = {"P-mots": p_mots, "P-sens": p_sens, "S-mots+sens": s_mots_sens}


def main(moment):
    sortie = {"moment": moment, "releve_paris": datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Paris")).isoformat(),
              "index_mots_sens": (INDEX / "manifeste.json").exists(), "series": {}}
    for serie in ("a", "b"):
        f = ICI / f"2026-11-29-methodes-questions-{serie}.json"
        if not f.exists():
            continue
        questions = json.loads(f.read_text(encoding="utf-8"))["questions"]
        res = []
        for q in questions:
            ligne = {"id": q["id"], "type": q["type"], "classements": {}}
            for nom, chercher in METHODES.items():
                c = chercher(q["question"])
                ligne["classements"][nom] = None if c is None else c[:10]
            res.append(ligne)
        bilan = {}
        if serie == "a":
            for nom in METHODES:
                par_type = {}
                for q, l in zip(questions, res):
                    c = l["classements"][nom]
                    if c is None:
                        continue
                    att = q["fiches_attendues"]
                    cinq = c[:5]
                    rangs = [c.index(x) + 1 for x in att if x in c]
                    d = par_type.setdefault(q["type"], {"n": 0, "rappel5": 0.0, "reussite5": 0, "mrr": 0.0})
                    d["n"] += 1
                    d["rappel5"] += sum(x in cinq for x in att) / len(att)
                    d["reussite5"] += any(x in cinq for x in att)
                    d["mrr"] += 1 / min(rangs) if rangs else 0
                for t, d in par_type.items():
                    for k in ("rappel5", "reussite5", "mrr"):
                        d[k] = round(d[k] / d["n"], 3)
                bilan[nom] = par_type
        sortie["series"][serie] = {"resultats": res, "bilan": bilan}
    chemin = ICI / f"2026-11-29-methodes-{moment}.json"
    chemin.write_text(json.dumps(sortie, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"Écrit : {chemin.relative_to(RACINE)} · index mots_sens : {'oui' if sortie['index_mots_sens'] else 'non'}")
    for nom, par_type in sortie["series"].get("a", {}).get("bilan", {}).items():
        print(f"  série a · {nom} : " + " ; ".join(f"{t} (n={d['n']}) rappel5 {d['rappel5']}, réussite5 {d['reussite5']}, MRR {d['mrr']}"
                                              for t, d in sorted(par_type.items())))


if __name__ == "__main__":
    main(sys.argv[1])
