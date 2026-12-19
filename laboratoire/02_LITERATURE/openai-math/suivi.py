"""Produire un index des fiches avec les seules missions effectivement observées."""

import json
import re
import tempfile
from pathlib import Path
from urllib.parse import unquote

from preparer import CATALOGUE, DOSSIER


def enregistrer_trajectoires():
    racine = DOSSIER.parents[2]
    cycles = {}
    for chemin in (racine / "laboratoire/carte").glob("recits-*.json"):
        cycles.update({c["id"]: c for c in json.loads(chemin.read_text())})
    for chemin in (racine / "laboratoire/08_DECISIONS/SESSION_REPORTS").glob("CYC-????.md"):
        ident = int(chemin.stem[4:])
        if ident not in cycles:
            titre = chemin.read_text().splitlines()[0].lstrip("# ").removeprefix(chemin.stem).lstrip(" ·—-:")
            cycles[ident] = {"titre": titre or chemin.stem, "source": chemin.relative_to(racine).as_posix()}
    references = {i: [] for i in cycles}
    fiches = 0
    for recu in sorted((DOSSIER / "recus").glob("*.json")):
        etat = json.loads(recu.read_text())
        if etat["etat"] != "fiche déposée":
            continue
        ident = etat["famille"]
        fiche = racine / f"fiches/openai-math-{ident}/README.md"
        texte = fiche.read_text()
        fiches += 1
        chemins = re.findall(r"\]\(<?((?:\.\./)+[^)#>]+)", texte)
        chemins.extend(re.findall(r"^\[[^\]]+\]:\s*<?((?:\.\./)+[^\s#>]+)", texte, re.M))
        cibles = {(fiche.parent / unquote(c)).resolve() for c in chemins}
        cites = {int(n) for n in re.findall(r"\b(?:CYC-0*|cycle\s+0*)(\d+)\b", texte, re.I)}
        for i, cycle in cycles.items():
            if i in cites or racine / cycle["source"] in cibles:
                references[i].append(f"[{ident}](../../../fiches/openai-math-{ident}/README.md)")
    lignes = ["# Retrouver les lectures par cycle de recherche", "",
              f"{fiches} fiches déposées figurent dans ce relevé. Chaque lien indique une mention "
              "explicite du cycle par son numéro ou sa pièce locale. Le verdict et les hypothèses du "
              "rapprochement figurent dans la fiche de la famille.", "",
              "| Cycle et pièce du laboratoire | Familles qui le citent |",
              "|---|---|"]
    for i, cycle in sorted(cycles.items()):
        titre = cycle["titre"].replace("|", "\\|")
        liens = " · ".join(references[i]) or "—"
        lignes.append(f"| [{i:02d} · {titre}](../../../{cycle['source']}) | {liens} |")
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=DOSSIER, delete=False) as f:
        f.write("\n".join(lignes) + "\n")
    chemin = Path(f.name)
    chemin.chmod(0o644)
    chemin.replace(DOSSIER / "PAR-CYCLE.md")


def enregistrer_suivi():
    racine = DOSSIER.parents[2]
    lignes, compte = [], {}
    for famille in CATALOGUE["familles"]:
        ident = famille["id"]
        relatif = f"fiches/openai-math-{ident}/README.md"
        fiche = racine / relatif
        recu = DOSSIER / f"recus/{ident}.json"
        etat = json.loads(recu.read_text())["etat"] if recu.is_file() else "à lancer"
        if fiche.is_file() and etat == "fiche déposée":
            with fiche.open(encoding="utf-8") as fichier:
                en_tete = fichier.readline().removeprefix("# ").strip()
            titre_fiche = re.sub(r"^Famille\s+\d+\s*[·—:–-]\s*", "", en_tete)
            titre_fiche = titre_fiche.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")
            lien = f"[{titre_fiche}](../../../{relatif})"
        else:
            lien = "—"
        compte[etat] = compte.get(etat, 0) + 1
        titre = famille["titre"].replace("|", "\\|")
        lignes.append(f"| {ident} | {titre} | {len(famille['manuscrits'])} | {etat} | {lien} |")
    bilan = " · ".join(f"{etat} : {n}" for etat, n in sorted(compte.items()))
    contenu = ["# Lectures des familles d’openai/math", "", bilan, "",
               "Une ligne correspond à un numéro de famille du catalogue figé. Le statut « fiche déposée » "
               "désigne un rapport d’agent disponible à la lecture. La portée scientifique et les contrôles "
               "figurent dans chaque fiche.", "", "| Famille | Sujet du catalogue | Manuscrits | État | Fiche en français |",
               "|---|---|---:|---|---|", *lignes, ""]
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=DOSSIER, delete=False) as f:
        f.write("\n".join(contenu))
    p = Path(f.name)
    p.chmod(0o644)
    p.replace(DOSSIER / "SUIVI.md")
    return bilan


if __name__ == "__main__":
    print(enregistrer_suivi())
    enregistrer_trajectoires()
