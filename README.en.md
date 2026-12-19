# Atlas P contre NP · P vs NP Atlas

[Français](README.md) · **English**

**Browse online without downloading the repository**

[Open the notebook](https://petitdragoon.github.io/atlas-pnp/en/) · [Cycle map](https://petitdragoon.github.io/atlas-pnp/en/carte/) · [3D network](https://petitdragoon.github.io/atlas-pnp/en/3d/) · [Bibliography](https://petitdragoon.github.io/atlas-pnp/en/#sources)

Use **FR / EN** to switch languages while keeping the selected note, cycle, document or 3D node. The [French edition](https://petitdragoon.github.io/atlas-pnp/) is the reference. Research texts were machine-translated locally with Bergamot and partially edited. Some technical passages remain in French. Check notation and claims against the original before citing them. Lean files, bibliographic titles and links to the repository retain their source language.

An open research notebook for tracing an idea from the original question through the tests and objections it faced, and seeing what remains to be proved.

**Start here** · [Quick start](acces-rapide/README.en.md) · [First note](fiches/01-probleme.md) · [First cycle](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0001.md) · [Find the books and papers](acces-rapide/ouvrages.md) · [Licenses](LICENSE)

The Atlas documents a collaborative, AI-assisted research process. It contains hypotheses, objections, computations and proofs of limited scope. **This edition makes no claim to have resolved P vs NP.** The validation levels record the laboratory’s own assessments. Independent review by the wider community is a separate step.

The offline reader and the original archive are in French. The instructions below explain their French labels in English.

## Open the notebook offline

1. On GitHub, select **Code → Download ZIP** and extract the entire archive. On Windows, use a short path such as `C:\Atlas`.
2. From the extracted [acces-rapide](acces-rapide/) folder, open **[index.html](acces-rapide/index.html)** in a recent browser. GitHub displays the HTML source when you follow the link on the site. Open the local copy to use the interface.
3. Choose **Second cerveau** (research notes), **Cycles** (research cycles) or **Bibliographie** (references). Press `/` to focus the search box.

The reader runs offline with JavaScript enabled. It requires no account, API key, Python installation, Obsidian or local model. Keep the directory structure intact. You need an internet connection to visit external sources.

On GitHub you can also browse the [Markdown notes](fiches/), the [claim ledger](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) and the [record of unsuccessful approaches](laboratoire/04_HYPOTHESES/MEMOIRE_NEGATIVE.md).

## Three ways to explore the archive

**How do I follow a claim from beginning to end?** Open *Cycles*, search for `CYC-0001` and compare the question with the result. Under *Pièces du cycle*, read the statement (*Énoncé*), the critique (*Critique*) and the audit (*Audit*). The level 4 rating here applies to a counting identity on a finite list. The [cycle report](laboratoire/08_DECISIONS/SESSION_REPORTS/CYC-0001.md) describes the scope of the check.

**How can I see what has already been tried?** In *Second cerveau*, search for `relativisation`. Read the introductory note and explore its links. A comparison and a refutation carry different meanings. The [cycle map](laboratoire/carte/index.html) shows how the investigations relate to each other. The [offline 3D view](second_cerveau_obsidian/atelier_3d/app/hors-ligne.html) also displays computed similarities. Similar notes can be worth reading together even when neither establishes anything about the other.

**Where can I find a paper?** In *Bibliographie*, search for `Cook`, a title, a DOI or a `BIB-` identifier. Select *Avec un lien* to see entries with a URL. Access information reflects the records at the time of collection. Links may have changed and different versions may exist.

## Contents of the December 19, 2026 edition

| Collection | Contents | Explore |
|---|---|---|
| Research notebook | 641 notes, 24 concepts, 736 typed relations | [Keywords](memoire/par-mots.md) · [Questions and links](memoire/par-sens.md) |
| Laboratory | 100 cycles, 99 closed, 1,284 submissions and 3,252 events | [Historical dashboard](laboratoire/README.md) · [Reports](laboratoire/08_DECISIONS/SESSION_REPORTS/) |
| Assessment | 521 claims, 555 assessment records and 468 archived supporting documents | [Ledger](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md) · [Criteria](laboratoire/00_GOVERNANCE/QUALITY_GATES.md) |
| Bibliography | 8,961 entries, including 7,245 with a URL | [Full bibliography](memoire/bibliographie.csv) · [Cited links](memoire/sources.csv) |
| Catalog | 27,914 entries describing tools and their sources | [Overview](memoire/catalogue-outils.md) · [CSV](memoire/catalogue-outils.csv) |
| Network | 667 notes, including 24 concepts and 2 navigation pages, with 200 suggested connections | [Obsidian vault](second_cerveau_obsidian/Second%20cerveau%20PNP/) · [3D view](second_cerveau_obsidian/atelier_3d/app/hors-ligne.html) |
| Technical archives | Experiments, results, formalizations and checks | [Experiments](laboratoire/07_EXPERIMENTS/) · [Lean](laboratoire/06_LEAN/) · [Early work](experiences/) |

Historical documents such as the [original notebook](CARNET.md) reflect the dates and conventions of their authors. For the status of all 100 cycles in this edition, use the reader and cycle map generated from the ledger. Cycle 81 remains open at the literature review stage.

## Interpreting the evidence

The [protocol](laboratoire/00_GOVERNANCE/RESEARCH_PROTOCOL.md) separates the statement, literature review, decomposition, independent explorations, comparison, computation, critique and audit. The [role descriptions](laboratoire/00_GOVERNANCE/AGENT_ROLES.md) explain the division of responsibilities. The archive includes ideas that were later abandoned or contradicted. Consult the cycle report and the specific claim revision for the decision.

| Level | Meaning within the laboratory |
|---|---|
| 0 | Recorded intuition |
| 1 | Reasoned proposal |
| 2 | Partial proof with outstanding obligations identified |
| 3 | Complete mathematical proof of the local statement, reviewed internally |
| 4 | Checked formalization with an audit of its correspondence to the statement |

One dependency needs a fresh review. [C-502](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-502) cites revision 1 of [C-501](laboratoire/04_HYPOTHESES/CLAIM_LEDGER.md#c-501), which has since reached revision 2. That change alone does not refute C-502.

## Windows, macOS and Linux

| Feature | Requirements |
|---|---|
| Search, notes, cycles and bibliography | A recent browser and the fully extracted archive |
| Precomputed 3D view | A browser with WebGL and working graphics acceleration |
| Obsidian | Open `second_cerveau_obsidian/Second cerveau PNP` as a vault. Reading the notes requires no additional plugins |
| Ledger verification and index rebuilds | Python 3.11 or later with SQLite FTS5 and UTF-8. See the [commands](acces-rapide/README.en.md) |
| Historical automation and experiments | Some scripts assume Unix, zsh, specialist software, a compiler or a specific local environment. The historical orchestrator `conduire.py` imports `fcntl`. Windows users can consider WSL for Unix tools. macOS-specific commands such as `open` still need adapting |
| Lean | The historical checks use an approved compiler version and binary hash. The reference macOS ARM executable is excluded. A launcher or Windows binary may have a different hash |

**Windows adjustments.** Start by extracting to a short path. In PowerShell, run `py -3 -X utf8 -B acces-rapide/verifier.py` from the directory containing this README. If the Python launcher is unavailable, use `python` after checking its version. Close any application holding a database or CSV file open before rebuilding. See [Windows troubleshooting](acces-rapide/README.en.md#windows-troubleshooting) for details.

The offline pages were tested in Chrome on macOS, including a 390-pixel viewport. The path checks cover reserved Windows names and case collisions. Native Windows and Linux testing remains outstanding. All 76 notebook and laboratory tests passed on macOS using the reference Lean executable. Those tests check the tooling and do not replay every scientific experiment.

## Provenance and limitations

- [labo.sqlite3](laboratoire/08_DECISIONS/labo.sqlite3) is a reconstructed distribution copy. Known personal identifiers and sensitive local traces were filtered. Affected hashes and references were recalculated. The checks establish internal consistency within this edition. The private source archive has different bytes.
- [mots.sqlite3](memoire/mots.sqlite3) provides full-text search. [sens.json](memoire/sens.json) contains the questions, concepts and relations. The 3D distances come from a snapshot filtered for this release. Raw embeddings, model files and local caches are excluded.
- Books, downloaded PDFs, raw copies of third-party papers, material reserved for separate publication, private history, backups, compiled executables and personal settings are excluded. Some historical links refer to unavailable files. Archived experiments can contain redacted paths, environment-specific dependencies or errors from the original work.
- Files named `PUBLICABLE.md` are editorial versions of existing notes. They are counted only once. Excerpts and quotations remain subject to the rights of their respective sources.

## Reuse and contributions

Original text and data are available under [CC0 1.0](LICENSES/CC0-1.0.txt), and original code under [0BSD](LICENSES/0BSD.txt). Both allow modification, redistribution and commercial use without requiring attribution to this project. Third-party terms still apply, including the [MIT license for Three.js](second_cerveau_obsidian/atelier_3d/app/vendor/LICENSE-three.txt). See [LICENSE](LICENSE).

When reporting a problem, include the note or cycle identifier, claim revision, relevant line and a checkable example. When adding a reference, include the author, title, version and a legitimate access link. Retain source credits and avoid including personal information or copies of books.

To cite the collection, use *Atlas P contre NP, community edition, December 19, 2026*, followed by the cycle number or note path and the repository revision you consulted.
