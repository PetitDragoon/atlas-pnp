#!/usr/bin/env python3
"""Harnais de mesure du pilote de transfert (direction, 11 décembre 2026).

Lit un index construit par index_vectoriel.py, classe les notes par les mots (BM25), par le sens
(plongements, cosinus avec numpy) et par leur fusion (mêmes règles que mots_sens.py), et rend pour
chaque question le rang de la note cible dans les trois classements.

Usage :
  python -I harnais.py --index DOSSIER --questions FICHIER.jsonl --sortie RESULTATS.jsonl
         [--sans-concepts] [--sans-sections] [--profondeur 100]
Chaque ligne de questions : {"id", "jeu", "cible", "question"}. La cible est le nom de fiche
(nom de fichier sans .md, ou openai-math-NNN) ; la note du coffre correspondante est retrouvée par
son nom de fichier.
"""
import argparse
import json
import os
import re
import sys

sys.dont_write_bytecode = True
SCRIPTS = os.path.expanduser("~/.claude/skills/second-cerveau-ia/scripts")
sys.path.insert(0, SCRIPTS)
import numpy as np  # noqa: E402
import eval_rag as ER  # noqa: E402
import index_vectoriel as IV  # noqa: E402
import mots_sens as MS  # noqa: E402

SECTIONS_ANNEXES = re.compile(r"(Sources|Pièces|Relations|Liens|Travaux antérieurs|Bibliographie|Provenance)", re.I)


def nom_fiche(note):
    base = os.path.basename(note)
    return base[:-3] if base.endswith(".md") else base


def charger(index, sans_concepts, sans_sections):
    man, frags, vecs = IV.lire_index(index)
    exclure = re.compile(MS.EXCLURE_DEFAUT)
    garde = []
    for i, f in enumerate(frags):
        if exclure.search(f["note"]):
            continue
        if sans_concepts and f["note"].startswith("Concepts/"):
            continue
        if sans_sections and SECTIONS_ANNEXES.search(f.get("section") or ""):
            continue
        garde.append(i)
    frags = [frags[i] for i in garde]
    V = np.asarray([vecs[i] for i in garde], dtype=np.float32)
    V /= np.linalg.norm(V, axis=1, keepdims=True) + 1e-12
    return man, frags, V


def classer_sens(V, frags, q, profondeur):
    s = V @ q
    ordre = np.argsort(-s)
    res, vues = [], set()
    for i in ordre:
        n = frags[i]["note"]
        if n in vues:
            continue
        vues.add(n)
        res.append((n, frags[i]))
        if len(res) >= profondeur:
            break
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", required=True)
    ap.add_argument("--questions", required=True)
    ap.add_argument("--sortie", required=True)
    ap.add_argument("--sans-concepts", action="store_true")
    ap.add_argument("--sans-sections", action="store_true")
    ap.add_argument("--profondeur", type=int, default=100)
    ap.add_argument("--lot", type=int, default=32)
    a = ap.parse_args()

    man, frags, V = charger(a.index, a.sans_concepts, a.sans_sections)
    bm25 = ER.BM25(frags)
    qs = [json.loads(l) for l in open(a.questions, encoding="utf-8") if l.strip()]
    hote = man.get("hote", IV.HOTE_DEFAUT)
    textes = [q["question"] for q in qs]
    Q = []
    for i in range(0, len(textes), a.lot):
        Q += IV.plonger_ollama(textes[i:i + a.lot], hote, man["modele"])
    Q = np.asarray(Q, dtype=np.float32)
    Q /= np.linalg.norm(Q, axis=1, keepdims=True) + 1e-12

    with open(a.sortie, "w", encoding="utf-8") as out:
        for q, qv in zip(qs, Q):
            mots = [f["note"] for _, f in bm25.chercher(q["question"], a.profondeur)]
            sens_res = classer_sens(V, frags, qv, a.profondeur)
            sens = [n for n, _ in sens_res]
            passage = {n: f for n, f in sens_res}
            fus = [n for n, _ in MS.fusionner([mots, sens], a.profondeur)]

            def rang(cl):
                for r, n in enumerate(cl, 1):
                    if nom_fiche(n) == q["cible"]:
                        return r
                return None

            top5 = fus[:5]
            out.write(json.dumps({
                "id": q["id"], "jeu": q["jeu"], "cible": q["cible"],
                "rang_mots": rang(mots), "rang_sens": rang(sens), "rang_fusion": rang(fus),
                "top5_fusion": [nom_fiche(n) for n in top5],
                "passages_top5": [{"note": nom_fiche(n), "section": (passage.get(n) or {}).get("section"),
                                    "ligne": (passage.get(n) or {}).get("ligne")} for n in top5],
            }, ensure_ascii=False) + "\n")
    print(f"{len(qs)} questions ; {len(frags)} fragments ; écrit {a.sortie}", file=sys.stderr)


if __name__ == "__main__":
    main()
