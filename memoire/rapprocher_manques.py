"""Rapprocher les lignes « Manque » des lignes « Fournit » des fiches (protocole du 2 décembre 2026).

Chaque « Manque » sert de requête ; les candidats sont les « Fournit » des autres fiches. Le
classement fusionne, par les rangs, une recherche par les mots (BM25) et une recherche par le sens
(plongements bge-m3 d'Ollama, local), comme mots_sens.py. Seule la fonction décrite compte :
l'ancrage (« — ancrage : « … » ») et la marque [Inférence] sont retirés avant la comparaison,
car l'ancrage recopie la fiche et ramènerait les noms de méthodes.

Usage :
  python3 -B memoire/rapprocher_manques.py lignes                    # inventaire des lignes
  python3 -B memoire/rapprocher_manques.py manques -k 10 --json SORTIE
  python3 -B memoire/rapprocher_manques.py propositions -n 30 --par-manque 3 --json SORTIE
  python3 -B memoire/rapprocher_manques.py rappel PAIRES.json --index-temoin DOSSIER -k 10 --json SORTIE

Lecture seule sur les fiches. Les sorties JSON doivent aller hors de fiches/. Sans Ollama, le
programme s'arrête : une recherche par les mots seuls ne mesurerait pas la même chose.
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
SKILL = Path.home() / ".claude/skills/second-cerveau-ia/scripts"
sys.path.insert(0, str(SKILL))
import eval_rag as ER  # noqa: E402
import index_vectoriel as IV  # noqa: E402
import mots_sens as MS  # noqa: E402

LIGNE = re.compile(r"^\s*-\s*\*\*(Fournit|Manque)\*\*\s*[—:-]\s*(.+?)\s*$")
ANCRAGE = re.compile(r"\s+—\s+ancrage\s*:\s*«.*$")
GRAINE = 20261202


def identifiant(chemin: Path, dossier: Path) -> str:
    rel = chemin.relative_to(dossier).as_posix()
    return rel[:-3] if rel.endswith(".md") else rel


def fiche_de_note(note: str) -> str:
    base = Path(note).name.removesuffix(".md")
    return f"{base}/README" if (RACINE / "fiches" / base / "README.md").exists() else base


def fonction(texte: str) -> str:
    return " ".join(ANCRAGE.sub("", texte).replace("[Inférence]", "").split())


def lire_lignes(dossier: Path = RACINE / "fiches") -> list[dict]:
    lignes = []
    for chemin in sorted([*dossier.glob("*.md"), *dossier.glob("*/README.md")]):
        for numero, brut in enumerate(chemin.read_text(encoding="utf-8").splitlines(), 1):
            m = LIGNE.match(brut)
            if m:
                lignes.append({"fiche": identifiant(chemin, dossier), "ligne": numero, "champ": m[1],
                               "texte": fonction(m[2]), "inference": "[Inférence]" in m[2]})
    return lignes


def verifier_ollama() -> None:
    ok, message = IV.etat_ollama(IV.HOTE_DEFAUT, IV.MODELE_DEFAUT)
    if not ok:
        sys.exit(message)


def classer(lignes: list[dict], profondeur: int = MS.PROFONDEUR) -> dict[int, list[tuple[int, float]]]:
    """Pour chaque « Manque » (indice dans lignes), les « Fournit » d'autres fiches, fusionnés."""
    verifier_ollama()
    manques = [i for i, l in enumerate(lignes) if l["champ"] == "Manque"]
    fournit = [i for i, l in enumerate(lignes) if l["champ"] == "Fournit"]
    if not manques or not fournit:
        sys.exit(f"Lignes trouvées : {len(manques)} « Manque », {len(fournit)} « Fournit ». Rien à rapprocher.")
    # BM25 de la skill : un fragment par ligne ; la clé « note » porte l'indice de la ligne.
    frags = [{"note": str(i), "texte": lignes[i]["texte"]} for i in fournit]
    bm25 = ER.BM25(frags)
    textes = [lignes[i]["texte"] for i in manques + fournit]
    vecteurs = IV.plonger_ollama(textes, IV.HOTE_DEFAUT, IV.MODELE_DEFAUT)
    v_manque = dict(zip(manques, vecteurs[:len(manques)]))
    v_fournit = dict(zip(fournit, vecteurs[len(manques):]))
    sortie = {}
    for m in manques:
        autres = {i for i in fournit if lignes[i]["fiche"] != lignes[m]["fiche"]}
        mots = [int(f["note"]) for _, f in bm25.chercher(lignes[m]["texte"], len(fournit))]
        mots = [i for i in mots if i in autres][:profondeur]
        sens = sorted(autres, key=lambda i: -sum(a * b for a, b in zip(v_manque[m], v_fournit[i])))[:profondeur]
        fusion = MS.fusionner([[str(i) for i in mots], [str(i) for i in sens]], profondeur)
        sortie[m] = [(int(i), s) for i, s in fusion]
    return sortie


def par_fiche(candidats: list[tuple[int, float]], lignes: list[dict]) -> list[tuple[str, int, float]]:
    """Une fiche ne compte qu'une fois : sa meilleure ligne « Fournit »."""
    vues, rendu = set(), []
    for i, s in candidats:
        if lignes[i]["fiche"] not in vues:
            vues.add(lignes[i]["fiche"])
            rendu.append((lignes[i]["fiche"], i, s))
    return rendu


GEL = RACINE / "memoire/evaluation/2026-12-02-relations-au-gel.json"


def relations_connues() -> set[tuple[str, str]]:
    """Registre des relations au gel du protocole (précision du 3 décembre 2026)."""
    brut = json.loads((GEL if GEL.exists() else RACINE / "memoire/relations.json").read_text(encoding="utf-8"))
    return {(a, b) for a, _, b in brut} | {(b, a) for a, _, b in brut}


def ecrire(chemin: str | None, donnees) -> None:
    texte = json.dumps(donnees, ensure_ascii=False, indent=1)
    if not chemin:
        print(texte)
        return
    cible = Path(chemin).resolve()
    if (RACINE / "fiches").resolve() in cible.parents:
        sys.exit("Refus : la sortie ne va pas dans fiches/.")
    cible.write_text(texte + "\n", encoding="utf-8")
    print(f"Écrit : {cible}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--fiches", default=str(RACINE / "fiches"), help="dossier des fiches (essais seulement)")
    sous = ap.add_subparsers(dest="action", required=True)
    sous.add_parser("lignes")
    a = sous.add_parser("manques")
    a.add_argument("-k", type=int, default=10)
    a.add_argument("--json")
    p = sous.add_parser("propositions")
    p.add_argument("-n", type=int, default=30)
    p.add_argument("--par-manque", type=int, default=3)
    p.add_argument("--leurres", type=int, default=15)
    p.add_argument("--json")
    r = sous.add_parser("rappel")
    r.add_argument("paires")
    r.add_argument("--index-temoin", required=True, help="index mots_sens construit sans les lignes Fournit et Manque")
    r.add_argument("-k", type=int, default=10)
    r.add_argument("--json")
    args = ap.parse_args()

    lignes = lire_lignes(Path(args.fiches).resolve())
    if args.action == "lignes":
        fiches = {l["fiche"] for l in lignes}
        for champ in ("Fournit", "Manque"):
            n = sum(l["champ"] == champ for l in lignes)
            print(f"{champ} : {n} lignes")
        print(f"Fiches qui portent au moins une ligne : {len(fiches)}")
        print(f"« Manque » marqués [Inférence] : {sum(l['inference'] for l in lignes if l['champ'] == 'Manque')}")
        return

    classement = classer(lignes)

    if args.action == "manques":
        ecrire(args.json, [{"manque": lignes[m], "candidats": [
            {"fiche": f, "ligne": lignes[i]["ligne"], "fournit": lignes[i]["texte"], "score": round(s, 5)}
            for f, i, s in par_fiche(c, lignes)[:args.k]]} for m, c in classement.items()])

    elif args.action == "propositions":
        connues = relations_connues()
        paires = []
        for m, c in classement.items():
            gardees = [(f, i, s) for f, i, s in par_fiche(c, lignes)
                       if (lignes[m]["fiche"], f) not in connues][:args.par_manque]
            paires += [(s, m, i) for _, i, s in gardees]
        paires.sort(key=lambda x: (-x[0], lignes[x[1]]["fiche"], lignes[x[2]]["fiche"]))
        choisies = paires[:args.n]
        hasard = random.Random(GRAINE)
        manques = [i for i, l in enumerate(lignes) if l["champ"] == "Manque"]
        fournit = [i for i, l in enumerate(lignes) if l["champ"] == "Fournit"]
        leurres, deja = [], {(m, i) for _, m, i in choisies}
        while len(leurres) < args.leurres:
            m, i = hasard.choice(manques), hasard.choice(fournit)
            if lignes[m]["fiche"] != lignes[i]["fiche"] and (m, i) not in deja:
                deja.add((m, i))
                leurres.append((None, m, i))
        lot = [("candidat", x) for x in choisies] + [("leurre", x) for x in leurres]
        hasard.shuffle(lot)
        ecrire(args.json, {"graine": GRAINE, "paires": [
            {"numero": n, "origine": o, "score": s and round(s, 5),
             "manque": {"fiche": lignes[m]["fiche"], "ligne": lignes[m]["ligne"], "texte": lignes[m]["texte"]},
             "fournit": {"fiche": lignes[i]["fiche"], "ligne": lignes[i]["ligne"], "texte": lignes[i]["texte"]}}
            for n, (o, (s, m, i)) in enumerate(lot, 1)]})

    else:  # rappel
        gel = json.loads(Path(args.paires).read_text(encoding="utf-8"))
        manque_de = {}
        for m in classement:
            manque_de.setdefault(lignes[m]["fiche"], []).append(m)
        fiches_fournit = {l["fiche"] for l in lignes if l["champ"] == "Fournit"}
        exclure = re.compile(MS.EXCLURE_DEFAUT, re.I)
        evaluees, detail = 0, []
        trouve = {"rapprochement": 0, "temoin": 0}
        for paire in gel["paires"]:
            a, b = paire["fournit"], paire["manque"]
            if b not in manque_de or a not in fiches_fournit:
                continue
            evaluees += 1
            rang_r = rang_t = None
            for m in manque_de[b]:
                rangs = [f for f, _, _ in par_fiche(classement[m], lignes)]
                if a in rangs and (rang_r is None or rangs.index(a) + 1 < rang_r):
                    rang_r = rangs.index(a) + 1
                res = MS.chercher(args.index_temoin, lignes[m]["texte"], args.k + 1, IV.HOTE_DEFAUT, exclure)
                # Le témoin rend des notes du coffre (« 2 - Constatations du laboratoire/x.md ») : ramener
                # chaque note à l'identifiant de fiche (« x » ou « x/README »). Correctif du 3 décembre 2026 :
                # sans lui, aucune note ne pouvait coïncider et le rappel du témoin valait 0 par construction.
                notes = [fiche_de_note(x["note"]) for x in res["resultats"]]
                notes = [n for n in notes if n != b][:args.k]
                if a in notes and (rang_t is None or notes.index(a) + 1 < rang_t):
                    rang_t = notes.index(a) + 1
            trouve["rapprochement"] += rang_r is not None and rang_r <= args.k
            trouve["temoin"] += rang_t is not None
            detail.append({"fournit": a, "manque": b, "rang_rapprochement": rang_r, "rang_temoin": rang_t})
        ecrire(args.json, {"k": args.k, "paires_gelees": len(gel["paires"]), "paires_evaluees": evaluees,
                           "rappel": {cle: (round(v / evaluees, 3) if evaluees else None) for cle, v in trouve.items()},
                           "indicatif_seulement": evaluees < 20, "detail": detail})


if __name__ == "__main__":
    main()
