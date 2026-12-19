"""Contrôle structurel des deux éditions GitHub Pages, sans accès réseau."""
import json
import re
from pathlib import Path

from generer_web import OUT, keywords, read

EN = OUT / "en"
# Les nombres, identifiants, liens et extraits de code doivent rester stables.
MARKERS = re.compile(
    r"(?m)^#{1,6} |CYC-\d{4}|\bC-\d{3}\b|\d+|\]\([^\n)]*\)|"
    r"`[^`\n]+`|\$[^$\n]+\$|[≠≤≥⊆⊂↔⇒∑∫∏√∃∀∧∨¬]"
)


def check(valid: bool, label: str) -> None:
    if not valid:
        raise ValueError(f"Écart entre FR et EN pour {label}")


def data(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def compare(fr: str, en: str, label: str) -> None:
    check(bool(fr.strip()) == bool(en.strip()), label)
    check(MARKERS.findall(fr) == MARKERS.findall(en), label)
    for fence in ("```", "~~~"):
        check(fr.split(fence)[1::2] == en.split(fence)[1::2], label)


def verify() -> None:
    for root, lang in ((OUT, "fr"), (EN, "en")):
        for folder in ("", "carte", "3d"):
            page = (root / folder / "index.html").read_text(encoding="utf-8")
            check(f'<html lang="{lang}">' in page and 'class="lang"' in page, folder)
            for url in re.findall(r'(?:src|href)="([^"]+)"', page):
                if url.startswith(("#", "https://")):
                    continue
                target = (root / folder / url).resolve()
                check(target.is_relative_to(OUT) and target.exists(), url)

    fr, en = (read(root / "data/index.js") for root in (OUT, EN))
    check(fr["concepts"].keys() == en["concepts"].keys(), "concepts")
    check([x[::2] for x in fr["liens"]] == [x[::2] for x in en["liens"]], "relations")
    words = data(EN / "data/mots.json")
    check(len(words) == len(en["notes"]), "taille de l’index")
    for a, b in zip(fr["notes"], en["notes"], strict=True):
        check(all(a[i] == b[i] for i in (0, 3, 4, 6, 7)), a[0])
        path = f"data/notes/{a[6]}.json"
        text = data(EN / path)
        compare(data(OUT / path), text, path)
        check(keywords(text) == words[a[6]], path)

    refs = [data(root / "data/references.json") for root in (OUT, EN)]
    check(fr["references"] == en["references"] == len(refs[0]), "bibliographie")
    for a, b in zip(*refs, strict=True):
        check(a[:3] == b[:3] and a[7:] == b[7:], a[0])

    maps = [read(root / "carte/donnees.js")["cycles"] for root in (OUT, EN)]
    count = 0
    for a, b in zip(*maps, strict=True):
        for key in ("id", "axe", "direction", "parents", "niveau", "phase",
                    "clos", "depots", "source"):
            check(a[key] == b[key], f"{a['id']} / {key}")
        path = f"data/cycles/{a['id']}.json"
        docs, translations = (data(root / path) for root in (OUT, EN))
        check(docs.keys() == translations.keys(), path)
        for key, text in docs.items():
            label = f"{path} / {key}"
            if "lean" in key:
                check(text == translations[key], label)
            else:
                compare(text, translations[key], label)
            count += 1

    graphs = [read(root / "3d/data.js") for root in (OUT, EN)]
    for key in ("explicites", "semantiques"):
        check(graphs[0][key] == graphs[1][key], key)
    for a, b in zip(*(g["notes"] for g in graphs), strict=True):
        check(all(a[k] == b[k] for k in ("r", "x", "v", "lire", "g")), a["r"])
    print(f"FR / EN · {len(words)} fiches, {len(maps[0])} cycles, {count} pièces, "
          f"{len(refs[0])} références, {len(graphs[0]['notes'])} nœuds 3D.")


if __name__ == "__main__":
    verify()
