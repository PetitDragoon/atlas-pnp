"""Construit les données de GitHub Pages depuis les vues publiques hors ligne."""
import json
import re
import unicodedata
from pathlib import Path
from urllib.parse import unquote, quote

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
SOURCE = ROOT / "acces-rapide" / "donnees"
GRAPH = ROOT / "second_cerveau_obsidian/atelier_3d/app"
GITHUB = "https://github.com/PetitDragoon/atlas-pnp/blob/main/"


def read(path):
    raw = path.read_text(encoding="utf-8").split(" = ", 1)[1]
    return json.loads(raw.rstrip("\n; "))


def write(name, data, prefix=""):
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    path.write_text(prefix + raw + (";\n" if prefix else "\n"), encoding="utf-8")


def keywords(text):
    text = unicodedata.normalize("NFD", text.casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return " ".join(dict.fromkeys(re.findall(r"[\w'-]+", text)))


def build():
    notes = read(SOURCE / "fiches.js")
    relations = read(SOURCE / "liens.js")
    cycles = read(ROOT / "laboratoire/carte/donnees.js")
    sources = read(SOURCE / "references.js")
    deposits = read(SOURCE / "cycles.js")
    graph = read(GRAPH / "data.js")
    ids = {n[0] for n in notes}
    paths = {i.split("/")[0]: i for i in ids}
    assert len(notes) == len(ids) == len(paths)
    assert all(a in ids and b in ids for a, _, b in relations)
    assert {str(c["id"]) for c in cycles["cycles"]} == set(deposits)
    assert all((ROOT / c["source"]).is_file() for c in cycles["cycles"])
    links, summaries, words = set(), [], []
    for pos, entry in enumerate(notes):
        key, *_, body = entry
        refs = sorted(set(re.findall(r"CYC-\d{4}", body)))
        summaries.append([*entry[:6], pos, refs])
        words.append(keywords(body))
        write(f"data/notes/{pos}.json", body)
        origin = ROOT / "fiches" / (key + ".md")
        for link in re.findall(r"\]\(<?([^\s)>]+)", body):
            if ":" in link or link.startswith(("/", "#")):
                continue
            path = (origin.parent / unquote(link.partition("#")[0])).resolve()
            if path.is_relative_to(ROOT) and path.suffix in (".md",".lean",".py",".txt",".csv",".json") and path.is_file():
                links.add(path.relative_to(ROOT).as_posix())
    for i, docs in deposits.items():
        assert i.isdigit()
        write(f"data/cycles/{i}.json", docs)
    for n in graph["notes"]:
        name = Path(n["r"]).stem
        if name in paths and not n["r"].startswith("Concepts/"):
            n["lire"] = "../#fiches/" + quote(paths[name], safe="")
        else:
            assert (GRAPH.parents[1] / "Second cerveau PNP" / n["r"]).is_file()
            n["lire"] = GITHUB + "second_cerveau_obsidian/Second%20cerveau%20PNP/" + quote(n["r"])
    assert sum(n["lire"].startswith("../") for n in graph["notes"]) == len(notes)
    write("3d/data.js", graph, "window.ATELIER = ")
    write("carte/donnees.js", cycles, "window.CARTE = ")
    write("data/index.js", {"notes": summaries, "liens": relations,
                           "concepts": read(SOURCE / "concepts.js"),
                           "references": len(sources)}, "window.ATLAS = ")
    write("data/mots.json", words)
    write("data/chemins.json", sorted(links))
    write("data/references.json", sources)
    print(f"{len(notes)} fiches, {len(deposits)} cycles, {len(sources)} références.")


if __name__ == "__main__":
    build()
