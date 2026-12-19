# Quick start

[Français](README.md) · **English** · [Project overview](../README.en.md)

**Browse online without downloading the repository**

[Open the notebook](https://petitdragoon.github.io/atlas-pnp/en/) · [Cycle map](https://petitdragoon.github.io/atlas-pnp/en/carte/) · [3D network](https://petitdragoon.github.io/atlas-pnp/en/3d/) · [Bibliography](https://petitdragoon.github.io/atlas-pnp/en/#sources)

Use **FR / EN** to switch languages while keeping the selected note, cycle, document or 3D node. The [French edition](https://petitdragoon.github.io/atlas-pnp/) is the reference. Research texts were machine-translated locally with Bergamot and partially edited. Some technical passages remain in French. Check notation and claims against the original before citing them. Lean files, bibliographic titles and links to the repository retain their source language.

For offline use, extract the complete ZIP and open **[index.html](index.html)** in your browser. Keep the folder structure intact. Reading and searching the archive works offline. External links require a connection.

| Goal | Where to go |
|---|---|
| Understand the starting point | [First note](../fiches/01-probleme.md) |
| Search by term or concept | [Second cerveau](index.html#fiches) or [keyword index](../memoire/par-mots.md) |
| Follow a cycle and read its documents | [Cycles](index.html#cycles) or [cycle map](../laboratoire/carte/index.html) |
| Check a claim | [Claim ledger](../laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) and [unsuccessful approaches](../laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md) |
| Locate a paper, book or edition | [Bibliography](index.html#sources) and [47 catalog entries](ouvrages.md) |
| Explore related notes | [Offline 3D view](../second_cerveau_obsidian/atelier_3d/app/hors-ligne.html) |
| Read in Obsidian | Open [Second cerveau PNP](../second_cerveau_obsidian/Second%20cerveau%20PNP/) as a vault |
| Understand levels 0 through 4 | [Validation criteria](../laboratoire/00_GOVERNANCE/QUALITY_GATES.md) |

## Using the French interface

Press `/` to search. **Effacer** clears the search and filter. Search combines the words you enter, ignores case and accents and gives priority to title matches. Try French terms such as `relativisation`. When sharing a reference, use a relative path or identifier. Local file URLs can expose a personal directory name.

In **Second cerveau**, expand a note’s relations to open another note. Select a cycle number to view its record. The HTML reader simplifies Markdown. Check the original file if a formula looks unclear. Some historical links refer to external or private archives excluded from the release.

In **Cycles**, choose *En cours* (open), *Clos* (closed) or a validation level. The menu *Pièces du cycle* gives access to the submitted documents. For open cycles the reader only displays the statement and literature review. This display rule does not protect confidential material added to the underlying database.

In **Bibliographie**, try an author, DOI or title. *Avec un lien* filters entries with an external URL. *Accès signalé gratuit* selects works recorded as freely accessible. Check the source for current access and reuse terms.

The offline 3D view uses precomputed similarities. Its local search finds titles. The standard reader works without WebGL.

## Check the archive

Run these optional commands from the repository root using Python 3.11 or later with SQLite FTS5. The first command checks the ledger, indexes, paths and reader data in read-only mode. The second reports dependencies needing review.

**Windows PowerShell**

```powershell
py -3 -X utf8 -B acces-rapide/verifier.py
py -3 -X utf8 -B laboratoire/affirmations.py fragiles
py -3 -X utf8 -B memoire.py mots "relativisation"
py -3 -X utf8 -B memoire.py sens "Comment compter les solutions ?"
```

**macOS or Linux**

```sh
python3 -X utf8 -B acces-rapide/verifier.py
python3 -X utf8 -B laboratoire/affirmations.py fragiles
python3 -X utf8 -B memoire.py mots "relativisation"
python3 -X utf8 -B memoire.py sens "Comment compter les solutions ?"
```

The `sens` command uses questions, concepts and relations. The additional embedding model, server and personal caches used in some research sessions are outside this release.

## Refresh after local edits

Keep an untouched copy. These commands replace derived indexes and views. The Obsidian generator manages files listed in its manifest. Keep personal annotations in separate notes. Close database readers and spreadsheets before rebuilding.

**Windows PowerShell**

```powershell
py -3 -X utf8 -B memoire.py indexer
py -3 -X utf8 -B second_cerveau_obsidian/generer_coffre.py
py -3 -X utf8 -B acces-rapide/actualiser.py
py -3 -X utf8 -B acces-rapide/verifier.py
```

**macOS or Linux**

```sh
python3 -X utf8 -B memoire.py indexer
python3 -X utf8 -B second_cerveau_obsidian/generer_coffre.py
python3 -X utf8 -B acces-rapide/actualiser.py
python3 -X utf8 -B acces-rapide/verifier.py
```

The steps update the indexes, vault, bibliography view, submissions and cycle map. The offline 3D map remains a snapshot of the release. The [historical 3D toolkit](../second_cerveau_obsidian/atelier_3d/README.md) has separate dependencies.

## Windows troubleshooting

- **Extraction fails** — choose a short folder such as `C:\Atlas`. The longest relative path measured in this edition has 177 characters. Avoid deeply nested synchronized folders.
- **Blank page** — check that `acces-rapide/donnees` is next to `index.html`. Use a recent browser that permits local scripts. The Markdown indexes remain available without JavaScript.
- **Missing Python launcher** — run `python --version`. If it reports Python 3.11 or newer, substitute `python` for `py -3` in the commands above.
- **Unix-only scripts** — the historical orchestrator uses `fcntl`. WSL may help with Unix dependencies. Commands specific to macOS, such as `open`, and machine-specific paths need separate adjustments. These scripts are optional for reading the archive.
- **Lean executable rejected** — validation checks the binary against the [approved manifest](../laboratoire/06_LEAN/noyaux.json). A version launcher or Windows build can have a different hash. Where the approved binary is available, set `PNP_LEAN` to its path for the tests. The distributed archive can be checked without Lean using the first command above.

Native Windows testing remains outstanding. When reporting a compatibility problem, include the OS and software versions, the command and a redacted error message.

## Refresh the online data

GitHub Pages publishes the `docs/` directory on `main`. After rebuilding and checking the local views, run `python3 -B acces-rapide/generer_web.py` or, on Windows, `py -3 -X utf8 -B acces-rapide/generer_web.py`. Review the generated files in `docs/` before publishing. The site needs no database server. The 3D graph retains this edition’s precomputed positions.

The generator refreshes the French data only. Update the translated snapshot in `docs/en/` separately, keeping identifiers, order and links aligned. Run `python3 -B acces-rapide/verifier_langues.py` (Windows: `py -3 -X utf8 -B acces-rapide/verifier_langues.py`) before publishing. This checks structural consistency. Review edits to the scientific text separately.
