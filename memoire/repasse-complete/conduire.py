"""Conduire un lot de la repasse complète des fiches par GPT (décision de l'auteur du carnet, 2 décembre 2026).

Depuis la racine du projet :
    python3 -B memoire/repasse-complete/conduire.py 7          # prépare, lance et contrôle le lot 7
    python3 -B memoire/repasse-complete/conduire.py 7 --controle-seul

Étapes : copie « avant » et empreintes dans memoire/evaluation/<date>-repasse-complete-lot-NN-avant/,
consigne remplie, Codex (gpt-6.2-astra, effort xhigh, entrée sur /dev/null), puis contrôle de non-perte (R8),
verifier_repasse.py, fichiers touchés hors du lot et tokens consommés. Le bilan s'ajoute à
memoire/repasse-complete/bilan.jsonl. Le journal complet de Codex va dans ~/.cache/pnp-repasse/.
Ne lance ni indexer ni mettre_a_jour.sh : la conduite le fait entre les lots.
"""
import datetime, hashlib, json, os, re, shutil, subprocess, sys, zoneinfo
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
ICI = Path(__file__).resolve().parent
JOURNAUX = Path.home() / ".cache/pnp-repasse"
SURVEILLES = ["fiches", "memoire", "laboratoire", ".claude", "AGENTS.md", "README.md"]
DERIVES = re.compile(r"^(memoire/(sens\.json|mots\.sqlite3.*|par-(mots|sens)\.md|sources\.csv|evaluation/.*|repasse-complete/.*)"
                     r"|laboratoire/carte/.*|second_cerveau_obsidian/.*)$")


def instantane():
    etat = {}
    for racine in SURVEILLES:
        chemin = RACINE / racine
        fichiers = [chemin] if chemin.is_file() else chemin.rglob("*")
        for f in fichiers:
            if f.is_file() and "__pycache__" not in f.parts:
                etat[str(f.relative_to(RACINE))] = f.stat().st_mtime_ns
    return etat


PROLONGEES = []


def non_perte(avant: Path, fiches: list[str], complement: bool) -> tuple[int, list[str]]:
    manques_total, details = 0, []
    for nom in fiches:
        copie = avant / nom.removeprefix("fiches/").replace("/", "__")
        lignes_avant = [l.rstrip() for l in copie.read_text(encoding="utf-8").splitlines() if l.strip()]
        lignes_apres = [l.rstrip() for l in (RACINE / nom).read_text(encoding="utf-8").splitlines()]
        ensemble = set(lignes_apres)
        manques = []
        for l in lignes_avant:
            if l in ensemble:
                continue
            # Lot complément : la ligne « Repasse — » existante est prolongée, pas retirée.
            if complement and l.startswith("Repasse — ") and any(a.startswith(l) for a in lignes_apres):
                continue
            # Champ déjà au format, prolongé à l'identique par l'ancrage R10 qu'exige la consigne.
            if any(a.startswith(l) and re.fullmatch(r" — ancrage : « .+ »", a[len(l):]) for a in lignes_apres):
                PROLONGEES.append(f"{nom} : {l[:80]}")
                continue
            manques.append(l)
        manques_total += len(manques)
        details += [f"{nom} : {l[:150]}" for l in manques[:4]]
    return manques_total, details


def main() -> int:
    numero = int(sys.argv[1])
    controle_seul = "--controle-seul" in sys.argv
    lots = json.loads((ICI / "lots.json").read_text(encoding="utf-8"))
    lot = next(l for l in lots if l["lot"] == numero)
    fiches, sorte = lot["fiches"], lot["sorte"]
    jour = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Paris")).date().isoformat()
    etiquette = f"lot-{numero:02d}"
    avants = sorted((RACINE / "memoire/evaluation").glob(f"*-repasse-complete-{etiquette}-avant"))
    avant = avants[-1] if avants else RACINE / f"memoire/evaluation/{jour}-repasse-complete-{etiquette}-avant"
    csv_lot = f"memoire/bibliographie-a-integrer/{jour}-repasse-complete-{etiquette}.csv"
    JOURNAUX.mkdir(parents=True, exist_ok=True)
    journal = JOURNAUX / f"{etiquette}.log"
    debut = datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Paris"))

    if not controle_seul:
        if avant.exists():
            print(f"Copie « avant » déjà présente : {avant}. Lot déjà lancé ? Utiliser --controle-seul.")
            return 2
        avant.mkdir(parents=True)
        empreintes = []
        for nom in fiches:
            source = RACINE / nom
            cible = avant / nom.removeprefix("fiches/").replace("/", "__")
            shutil.copy2(source, cible)
            empreintes.append(f"{hashlib.sha256(source.read_bytes()).hexdigest()}  {nom}")
        (avant / "EMPREINTES.txt").write_text("\n".join(empreintes) + "\n", encoding="utf-8")
        consigne = (ICI / "consigne.md").read_text(encoding="utf-8")
        consigne = (consigne.replace("{LOT}", str(numero)).replace("{SORTE}", sorte).replace("{DATE}", jour)
                    .replace("{CSV}", csv_lot).replace("{FICHES}", "\n".join(f"- {f}" for f in fiches)))
        (JOURNAUX / f"{etiquette}-consigne.md").write_text(consigne, encoding="utf-8")
        avant_etat = instantane()
        with open(journal, "w", encoding="utf-8") as sortie, open(os.devnull) as entree:
            code = subprocess.run(
                ["codex", "-a", "never", "exec", "--skip-git-repo-check", "-s", "workspace-write",
                 "-m", "gpt-6.2-astra", "-c", "model_reasoning_effort=xhigh",
                 "-c", "sandbox_workspace_write.network_access=true", "-C", str(RACINE), consigne],
                stdin=entree, stdout=sortie, stderr=subprocess.STDOUT).returncode
        apres_etat = instantane()
        touches = sorted(f for f in set(apres_etat) | set(avant_etat)
                         if apres_etat.get(f) != avant_etat.get(f))
    else:
        code, touches = None, []

    texte_journal = journal.read_text(encoding="utf-8", errors="replace") if journal.exists() else ""
    tokens = re.findall(r"tokens used[ \t]*\n[ \t]*([\d][\d,.\u00a0\u202f ]*)", texte_journal)
    tokens = int(re.sub(r"\D", "", tokens[-1])) if tokens else None
    # Messages d'erreur de Codex seulement : le mot « quota » figure dans des noms de fiches.
    limite = bool(re.search(r"usage limit|rate limit reached|quota exceeded|insufficient_quota|exceeded your"
                            r"|you'?ve hit your|out of credits", texte_journal[-4000:], re.I)) or (code not in (0, None))
    manques, details = non_perte(avant, fiches, sorte in ("complement", "mise_a_niveau"))
    # Fiches déjà au format : la rubrique « Questions et réponses » ne doit pas bouger (décision du 2 décembre 2026).
    sys.path.insert(0, str(RACINE))
    from memoire import extraire_questions
    questions_modifiees = []
    for nom in fiches:
        copie = avant / nom.removeprefix("fiches/").replace("/", "__")
        q_avant = [q["question"] for q in extraire_questions(copie.read_text(encoding="utf-8"))]
        q_apres = [q["question"] for q in extraire_questions((RACINE / nom).read_text(encoding="utf-8"))]
        if sorte in ("resolution", "complement", "mise_a_niveau") and q_avant and q_apres != q_avant:
            questions_modifiees.append(nom)
    verif = subprocess.run([sys.executable, "-B", "memoire/verifier_repasse.py", *fiches],
                           cwd=RACINE, capture_output=True, text=True)
    autres_lots = {f for l in lots if l["lot"] != numero for f in l["fiches"]}
    autorises = set(fiches) | {csv_lot}
    hors_lot = [f for f in touches if f not in autorises and not DERIVES.match(f)
                and not re.match(r"laboratoire/02_LITERATURE/[^/]+-travaux-anterieurs\.md$", f)]
    autres_csv = re.compile(r"memoire/bibliographie-a-integrer/[\d-]+-repasse-complete-lot-\d+\.csv$")
    hors = [f for f in hors_lot if f not in autres_lots and not autres_csv.match(f)]
    # Un fichier hors du lot n'est suspect que si le journal de GPT montre qu'il l'a écrit ;
    # les autres ont été modifiés pendant le lot par une autre session (protocole du laboratoire, etc.).
    ecrits = set(re.findall(r"^diff --git a/(\S+)", texte_journal, re.M))
    ecrits |= set(re.findall(r"^\*\*\* (?:Update|Add|Delete) File: (\S+)", texte_journal, re.M))
    ecrits = {e.removeprefix(str(RACINE) + "/") for e in ecrits}
    # Écriture par commande shell (sed -i, redirection, open(...).write…) : le chemin figure sur une ligne d'écriture.
    # Seules les commandes exécutées comptent (pas la consigne recopiée au journal), et le fichier doit y être une cible.
    commandes = [b.split("\n succeeded in", 1)[0].split("\n exited", 1)[0]
                 for b in re.split(r"\nexec\n", texte_journal)[1:]]
    def cible(f: str, c: str) -> bool:
        e = re.escape(f)
        return bool(re.search(rf"(>>?|\btee\b(\s+-a)?)\s*['\"]?(\S*/)?{e}"
                              rf"|sed\s+-i[^\n]*{e}|\b(mv|cp|rm|truncate)\b[^\n]*{e}"
                              rf"|{e}['\"]?\)?\.(write_text|write_bytes|unlink)"
                              rf"|open\(\s*['\"](\S*/)?{e}['\"]\s*,\s*['\"][wax]", c))
    ecrits |= {f for f in hors if any(cible(f, c) for c in commandes)}
    # Seules les zones qu'une autre session connue peut toucher passent en « autre session » ; le reste est suspect.
    zones_connues = re.compile(r"^(laboratoire/|\.claude/|fiches/|memoire/rapprocher_manques\.py$|memoire/bibliographie-a-integrer/A-TRANCHER\.md$|memoire/bibliographie-a-integrer/[\d-]+-catalogue-outils\.csv$|memoire/catalogue-outils\.(md|csv)$|memoire/catalogue/|memoire/msc2020\.tsv$|memoire/carte-transformations-msc\.tsv$|AGENTS\.md$|README\.md$)")
    suspects = [f for f in hors if f in ecrits or not zones_connues.match(f)]
    modifies_ailleurs = [f for f in hors if f not in suspects]
    bilan = {
        "lot": numero, "sorte": sorte, "fiches": len(fiches), "debut": debut.isoformat(timespec="seconds"),
        "fin": datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Paris")).isoformat(timespec="seconds"),
        "code_codex": code, "tokens": tokens, "limite_signalee": limite,
        "lignes_perdues": manques, "questions_modifiees": questions_modifiees, "lignes_prolongees_par_ancrage": len(PROLONGEES), "verificateur_echecs": verif.returncode != 0,
        "conformes": (re.findall(r"(\d+) fiche\(s\) conforme\(s\)", verif.stdout) or ["?"])[-1],
        "r12": dict(zip(("lignes", "noms_propres", "sans_source"), map(int, (re.findall(
            r"R12 · lignes Fournit et Manque : (\d+) ; avec nom propre ou sigle : (\d+).*?sans ancrage ni \[Inférence\] : (\d+)",
            verif.stdout) or [("0", "0", "0")])[-1]))),
        "fichiers_autres_lots": [f for f in hors_lot if f in autres_lots], "suspects": suspects, "modifies_par_une_autre_session": modifies_ailleurs,
        "copie_avant": str(avant.relative_to(RACINE)), "csv": csv_lot,
    }
    r12 = bilan["r12"]
    bilan["t4_au_dela_de_10_pour_cent"] = bool(r12["lignes"]) and (
        (r12["noms_propres"] + r12["sans_source"]) / r12["lignes"] > 0.10)
    with open(ICI / "bilan.jsonl", "a", encoding="utf-8") as f:
        f.write(json.dumps(bilan, ensure_ascii=False) + "\n")
    print(json.dumps(bilan, ensure_ascii=False, indent=1))
    for d in details:
        print("  ligne perdue :", d)
    print(verif.stdout[-3000:])
    return 0 if (manques == 0 and not questions_modifiees and verif.returncode == 0 and not suspects
                 and not limite) else 1


if __name__ == "__main__":
    sys.exit(main())
