#!/usr/bin/env python3
"""Mots qu'une question partage avec sa fiche cible, au sens du moteur lexical du carnet.

Usage : python3 -I recouvrement.py CHEMIN_FICHE "question"
Affiche les racines communes (6 lettres, sans accents, mots vides retirés) qui sont rares dans le
coffre, c'est-à-dire présentes dans moins de 15 % des notes. Ce sont elles qui désignent la fiche au
moteur lexical. Une question « difficile » n'en partage aucune (code de retour 0).
"""
import os
import sys
from collections import Counter

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.expanduser("~/.claude/skills/second-cerveau-ia/scripts"))
import commun as C  # noqa: E402

COFFRE = "/tmp/session"
df, n = Counter(), 0
for racine, _, fichiers in os.walk(COFFRE):
    for f in fichiers:
        if f.endswith(".md"):
            n += 1
            df.update(set(C.jetons(open(os.path.join(racine, f), encoding="utf-8").read())))

fiche, question = sys.argv[1], sys.argv[2]
mots_fiche = set(C.jetons(open(fiche, encoding="utf-8").read()))
communs = sorted({w for w in C.jetons(question) if w in mots_fiche and len(w) > 3 and df[w] / n < 0.15})
print("racines rares communes :", ", ".join(f"{w} ({df[w]} notes)" for w in communs) if communs else "aucune")
sys.exit(1 if communs else 0)
