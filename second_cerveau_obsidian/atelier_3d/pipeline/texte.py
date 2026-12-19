"""Nettoyage du Markdown d'une note avant plongement ou extrait (partagé par plonger.py et assembler.py)."""
import os, re

AUTO = re.compile(r"\n## Liens Obsidian\s*\n.*?(?=\n## |\Z)", re.S)
def nettoyer(t):
    t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)  # PNP : propriétés Obsidian en tête de note, hors du texte comparé
    t = AUTO.sub("\n", t)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"```[^\n]*\n(.*?)```", lambda m: m[1][:500], t, flags=re.S)  # code : texte utile, court
    t = re.sub(r"!\[\[[^\]]*\]\]", " ", t)
    t = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", lambda m: os.path.basename(m[1].split("#")[0]) or m[1], t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"^\s*\|?[\s:\-|]+\|[\s:\-|]*$", "", t, flags=re.M)  # lignes de séparation des tableaux
    t = re.sub(r"^\s*\|(.*)\|\s*$", lambda m: " · ".join(c.strip() for c in m[1].split("|") if c.strip()), t, flags=re.M)
    t = re.sub(r"[*_`]{1,3}", "", t)
    return re.sub(r"\n{3,}", "\n\n", t).strip()
