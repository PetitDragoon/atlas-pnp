"""Préparer les PDF publics de la révision du catalogue et leur texte paginé."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote


DOSSIER = Path(__file__).resolve().parent
CATALOGUE = json.loads((DOSSIER / "catalogue.json").read_text())


def revision_de(famille):
    """Révision du dépôt public où se trouvent les PDF d'une famille (globale par défaut)."""
    return famille.get("revision", CATALOGUE["revision"])


def verifier_pdf(pdf, article):
    if not pdf.is_file() or pdf.stat().st_size != article["octets"]:
        return False
    contenu = pdf.read_bytes()
    entete = f"blob {len(contenu)}\0".encode()
    return hashlib.sha1(entete + contenu).hexdigest() == article["git_blob"]


def preparer_article(cache, famille, numero, article, extracteur, revision=None):
    cible = cache / famille
    cible.mkdir(exist_ok=True, parents=True)
    pdf = cible / f"M{numero}.pdf"
    if not verifier_pdf(pdf, article):
        url = ("https://raw.githubusercontent.com/openai/math/" + (revision or CATALOGUE["revision"])
               + "/" + quote(article["pdf"]))
        with tempfile.NamedTemporaryFile(dir=cible, delete=False) as fichier:
            temporaire = Path(fichier.name)
        try:
            subprocess.run(["curl", "-fsSL", "--retry", "3", "--max-time", "120",
                            "-o", str(temporaire), url], check=True)
            if not verifier_pdf(temporaire, article):
                raise ValueError(f"Empreinte différente pour {article['pdf']}")
            os.replace(temporaire, pdf)
        finally:
            temporaire.unlink(missing_ok=True)
    texte = pdf.with_suffix(".txt")
    if texte.is_file() and texte.stat().st_size:
        return
    sortie = subprocess.run([extracteur, "-layout", str(pdf), "-"], check=True, capture_output=True)
    pages = sortie.stdout.decode("utf-8").split("\f")
    if not pages[-1].strip():
        pages.pop()
    contenu = "".join(f"\n=== M{numero} · PAGE PDF {i} ===\n{page}\n" for i, page in enumerate(pages, 1))
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=cible, delete=False) as f:
        f.write(contenu)
    os.replace(f.name, texte)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--pdftotext", default=shutil.which("pdftotext"))
    parser.add_argument("--familles", nargs="+")
    args = parser.parse_args()
    if not args.pdftotext:
        parser.error("indiquer le binaire Poppler avec --pdftotext")
    familles = [f for f in CATALOGUE["familles"] if not args.familles or f["id"] in args.familles]
    travaux = [(f["id"], i, m, revision_de(f)) for f in familles for i, m in enumerate(f["manuscrits"], 1)]
    with ThreadPoolExecutor(max_workers=5) as pool:
        futures = [pool.submit(preparer_article, args.cache, f, i, m, args.pdftotext, r) for f, i, m, r in travaux]
        for i, futur in enumerate(futures, 1):
            futur.result()
            if i % 50 == 0 or i == len(futures):
                print(f"{i}/{len(futures)} PDF identifiés et extraits", flush=True)


if __name__ == "__main__":
    main()
