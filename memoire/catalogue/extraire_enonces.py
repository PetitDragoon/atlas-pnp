"""Extraire le texte page par page d'un PDF et repérer ses énoncés numérotés.

Usage : python3 -I memoire/catalogue/extraire_enonces.py PDF DOSSIER_DE_SORTIE [--decalage N]

Le texte vient de Ghostscript (txtwrite) : il abîme les formules, il sert seulement à repérer
les énoncés et à donner à l'agent le texte d'appui. La sortie contient pages/p0001.txt…
et enonces.json (type, numéro, page PDF, page imprimée si --decalage, premières lignes).
Lecture seule sur le PDF ; n'écrit que dans le dossier de sortie.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

TYPES = {
    "theorem": "théorème", "lemma": "lemme", "proposition": "proposition", "corollary": "corollaire",
    "definition": "définition", "fact": "fait", "claim": "affirmation", "conjecture": "conjecture",
    "remark": "remarque", "example": "exemple", "notation": "notation", "exercise": "exercice",
    "théorème": "théorème", "lemme": "lemme", "corollaire": "corollaire", "définition": "définition",
    "remarque": "remarque", "exemple": "exemple", "propriété": "proposition", "conjecture": "conjecture",
    # allemand et russe (extension du 3 décembre 2026 à toute la bibliothèque)
    "satz": "théorème", "hilfssatz": "lemme", "folgerung": "corollaire", "korollar": "corollaire",
    "bemerkung": "remarque", "beispiel": "exemple", "definition": "définition",
    "теорема": "théorème", "лемма": "lemme", "следствие": "corollaire", "определение": "définition",
    "предложение": "proposition", "замечание": "remarque",
}
MOTIF = re.compile(r"(?:^|(?<=[\s.]))(" + "|".join(TYPES) + r")\s*(\d+(?:\.\d+)+|\d+)\s*(?:\(([^)]{1,80})\))?\s*[.:]",
                   re.I | re.M)
LIGATURES = str.maketrans({"ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl"})


def extraire(pdf, sortie):
    pages = sortie / "pages"
    pages.mkdir(parents=True, exist_ok=True)
    subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=txtwrite",
                    f"-sOutputFile={pages}/p%04d.txt", str(pdf)], check=True)
    return sorted(pages.glob("p*.txt"))


def reperer(fichiers, decalage):
    enonces, vus = [], set()
    for fichier in fichiers:
        page = int(fichier.stem[1:])
        texte = fichier.read_text(encoding="utf-8", errors="replace").translate(LIGATURES)
        lignes = [" ".join(l.split()) for l in texte.splitlines()]
        for m in MOTIF.finditer("\n".join(lignes)):
            genre, numero, nom = TYPES[m.group(1).lower()], m.group(2), m.group(3)
            cle = (genre, numero)
            if cle in vus:  # un renvoi « Theorem 9.28. » répété dans le texte n'est pas un nouvel énoncé
                continue
            vus.add(cle)
            extrait = " ".join(lignes)[" ".join(lignes).find(m.group(0).strip()[:20]):][:300]
            enonces.append({"type": genre, "numero": numero, "nom": nom, "page_pdf": page,
                            "page_imprimee": page - decalage if decalage is not None else None,
                            "debut": extrait})
    return enonces


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    pdf, sortie = Path(sys.argv[1]), Path(sys.argv[2])
    decalage = int(sys.argv[sys.argv.index("--decalage") + 1]) if "--decalage" in sys.argv else None
    fichiers = extraire(pdf, sortie)
    enonces = reperer(fichiers, decalage)
    (sortie / "enonces.json").write_text(json.dumps(enonces, ensure_ascii=False, indent=1), encoding="utf-8")
    compte = {}
    for e in enonces:
        compte[e["type"]] = compte.get(e["type"], 0) + 1
    print(f"{len(fichiers)} pages ; {len(enonces)} énoncés numérotés : "
          + ", ".join(f"{n} {t}" for t, n in sorted(compte.items(), key=lambda x: -x[1])))


if __name__ == "__main__":
    main()
