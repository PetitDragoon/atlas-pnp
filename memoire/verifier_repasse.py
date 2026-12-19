"""Contrôler les exigences vérifiables par machine de memoire/repasse-des-fiches.md.

Usage : python3 -B memoire/verifier_repasse.py [--format] FICHE [FICHE …]

Sans option, la fiche doit porter la ligne « Repasse — » (R1). Avec --format, seules les
exigences de forme sont contrôlées (R2, R3, R4, R7, R9 à R12), par exemple pour une fiche de résolution
ou de blocage écrite directement au format. Code de retour 1 si une fiche échoue ; les points
« à relire » (noms propres, sigles, vocabulaire du laboratoire) n’entraînent pas d’échec.
"""

import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE))
from memoire import extraire_questions  # noqa: E402

VOCABULAIRE = RACINE / "memoire" / "familles-methodes.md"
JARGON = ["lampe", "lampes", "cercle signé", "glace", "réglage", "réglages"]


def tableau(texte: str, titre: str) -> list[str]:
    """Première colonne du tableau qui suit le titre de section donné."""
    partie = texte.split(titre, 1)[1].split("\n## ", 1)[0]
    lignes = [l for l in partie.splitlines() if l.startswith("| ") and not l.startswith("| ---")]
    return [l.split("|")[1].strip() for l in lignes[1:]]


def vocabulaire() -> tuple[set[str], list[str]]:
    texte = VOCABULAIRE.read_text(encoding="utf-8")
    return set(tableau(texte, "## Familles de méthodes")), tableau(texte, "## Sphères mathématiques")


def sans_parentheses(texte: str) -> str:
    """Retire les précisions entre parenthèses, même imbriquées, comme « (espaces CAT(0)) »."""
    sortie, profondeur = [], 0
    for c in texte:
        if c == "(":
            profondeur += 1
        elif c == ")" and profondeur:
            profondeur -= 1
        elif not profondeur:
            sortie.append(c)
    return "".join(sortie)


def sphere_valide(valeur: str, spheres: list[str]) -> bool:
    morceaux = [m.strip() for m in re.split(r"\bou\b|,", sans_parentheses(valeur)) if m.strip()]
    return bool(morceaux) and all(any(m.startswith(s) for s in spheres) for m in morceaux)


def noms_propres(question: str) -> list[str]:
    """Mots à majuscule qui ne commencent pas une phrase."""
    mots = re.findall(r"(?:(?<=[\s(«])|^)([A-ZÀ-Ý][\w’'-]*)", question)
    debut = re.findall(r"(?:^|[.?!]\s+)\**([A-ZÀ-Ý][\w’'-]*)", question)
    return [m for m in mots if m not in debut and len(m) > 1]


def controler(chemin: Path, exiger_repasse: bool, familles: set[str], spheres: list[str]) -> list[str]:
    texte = chemin.read_text(encoding="utf-8")
    lignes = texte.splitlines()
    defauts, a_relire = [], []
    if exiger_repasse:
        concepts = next((i for i, l in enumerate(lignes) if l.startswith("Concepts — ")), None)
        if concepts is None or concepts + 1 >= len(lignes) or not lignes[concepts + 1].startswith("Repasse — "):
            defauts.append("R1 : ligne « Repasse — » absente juste après « Concepts »")
    questions = extraire_questions(texte)
    if not 2 <= len(questions) <= 3:
        defauts.append(f"R2 : {len(questions)} questions au lieu de deux ou trois")
    if questions:
        premiere = questions[0]["question"]
        if re.search(r"CYC-\d|\bC-\d", premiere):
            defauts.append("R3 : la question 1 cite un cycle ou une affirmation")
        # Heuristiques : un sigle comme NP peut être légitime, un lecteur tranche.
        propres = noms_propres(premiere)
        if propres:
            a_relire.append(f"R3 : noms propres ou sigles dans la question 1 : {', '.join(propres)}")
        jargon = [j for j in JARGON if re.search(rf"\b{j}\b", premiere, re.I)]
        if jargon:
            a_relire.append(f"R3 : vocabulaire du laboratoire possible dans la question 1 : {', '.join(jargon)}")
    if not re.search(r"^## En mots simples[ \t]*$", texte, re.M):
        defauts.append("R7 : section « En mots simples » absente")
    ligne = re.search(r"\*\*Familles\*\* — (.+)|^- Familles : ([^·\n]+)", texte, re.M)
    if not ligne:
        defauts.append("R4 : aucune ligne de familles")
    else:
        noms = [f.strip(" .") for f in (ligne.group(1) or ligne.group(2)).split(",") if f.strip(" .")]
        inconnues = [f for f in noms if f not in familles]
        if not 1 <= len(noms) <= 2:
            defauts.append(f"R4 : {len(noms)} familles au lieu d’une ou deux")
        if inconnues:
            defauts.append(f"R4 : familles absentes du vocabulaire : {', '.join(inconnues)}")
        champs = re.findall(r"\*\*Sphère d(?:e départ|’accueil)\*\* — (.+)", texte)
        champs += re.findall(r"sphère (?:de départ|visée) : ([^·\n]+)", texte)
        if not champs:
            defauts.append("R4 : aucune sphère de départ ni d’accueil")
        for valeur in champs:
            if not sphere_valide(valeur, spheres):
                defauts.append(f"R4 : sphère hors vocabulaire : {valeur.strip()}")
    defauts += controler_ancrages(texte)
    # R10, trous : un champ ancrable sans ancrage est signalé « à relire », sans échec (décision du 3 décembre 2026).
    for champ in CHAMPS_ANCRES[:3]:
        for ligne in re.findall(rf"^- \*\*{re.escape(champ)}\*\* — .*$", texte, re.M):
            COMPTES_R10["champs"] += 1
            if "ancrage : «" not in ligne:
                COMPTES_R10["sans_ancrage"] += 1
                a_relire.append(f"R10 : champ « {champ} » sans ancrage")
    manques_r12, relire_r12 = controler_fournit_manque(texte)
    defauts += manques_r12
    a_relire += relire_r12
    if "10.5555/" in texte:
        defauts.append("R11 : identifiant 10.5555 (numéro interne de l’ACM, pas un DOI)")
    barrieres = re.search(r"\*\*Rapport aux barrières\*\* — (.+)", texte)
    if barrieres:
        defauts += controler_barrieres(barrieres.group(1))
    return defauts, a_relire


R12_EXIGEE = False
CHAMPS_ANCRES = ("Outil", "Hypothèse qui rend l’outil applicable", "Forme d’obstacle levé", "Fournit", "Manque")


def controler_fournit_manque(texte: str) -> tuple[list[str], list[str]]:
    """R12 : « Fournit » dans « Ce qui a débloqué », « Manque » là où la fiche dit une limite ou un manque.

    Chaque ligne porte un ancrage (contrôlé par R10) ou la marque [Inférence] ; les noms propres,
    qui trahissent un nom de méthode au lieu d’une fonction, sont signalés « à relire ».
    """
    defauts, a_relire = [], []
    fournit = re.findall(r"^- \*\*Fournit\*\* — (.+)$", texte, re.M)
    manque = re.findall(r"^- \*\*Manque\*\* — (.+)$", texte, re.M)
    # R12 suspendue le 3 décembre 2026 : le test gelé a échoué sur T2 et les lignes ont été retirées
    # (memoire/evaluation/2026-12-03-fournit-manque-resultats.md). Leur absence n'est plus un défaut ;
    # si une ligne réapparaît (pilote d'une version 2), sa forme reste contrôlée ci-dessous.
    if R12_EXIGEE and re.search(r"^## Ce qui a débloqué[ \t]*$", texte, re.M) and not fournit:
        defauts.append("R12 : ligne « Fournit » absente de « Ce qui a débloqué »")
    if R12_EXIGEE and re.search(r"^- \*\*Ce que l’outil ne donne pas\*\*|^## Ce qui (?:manquait|débloquerait)[ \t]*$",
                                texte, re.M) and not manque:
        defauts.append("R12 : ligne « Manque » absente (limite ou manque décrit sans elle)")
    for nom, valeur in [("Fournit", v) for v in fournit] + [("Manque", v) for v in manque]:
        COMPTES_R12["lignes"] += 1
        if "ancrage : «" not in valeur and "[Inférence]" not in valeur:
            defauts.append(f"R12 : « {nom} » sans ancrage ni marque [Inférence]")
            COMPTES_R12["sans_source"] += 1
        elif nom == "Fournit" and "ancrage : «" not in valeur:
            # Une fourniture s'ancre toujours dans la fiche ; [Inférence] n'est prévu que pour « Manque ».
            a_relire.append("R12 : « Fournit » marqué [Inférence] au lieu d’un ancrage")
        corps = valeur.split(" — ancrage")[0].replace("[Inférence]", "")
        propres = noms_propres(corps)
        if propres:
            a_relire.append(f"R12 : noms propres ou sigles dans « {nom} » : {', '.join(propres)}")
            COMPTES_R12["noms_propres"] += 1
    return defauts, a_relire


# Totaux sur toutes les fiches contrôlées, pour le test T4 du protocole de l'évaluation (2 décembre 2026).
# Limite : seuls les mots à majuscule et les sigles sont repérés ; un nom de méthode en minuscules
# (« sparsification ») passe inaperçu et relève de la lecture.
COMPTES_R12 = {"lignes": 0, "noms_propres": 0, "sans_source": 0}
COMPTES_R10 = {"champs": 0, "sans_ancrage": 0}


def controler_ancrages(texte: str) -> list[str]:
    """R10 : une phrase « ancrage » doit se retrouver telle quelle ailleurs dans la fiche."""
    defauts = []
    for champ in CHAMPS_ANCRES:
        for ligne in re.findall(rf"^- \*\*{re.escape(champ)}\*\* — .*$", texte, re.M):
            for citation in re.findall(r"ancrage : « (.+?) »", ligne):
                reste = texte.replace(ligne, "")
                if citation.strip() not in reste:
                    defauts.append(f"R10 : ancrage introuvable ailleurs dans la fiche ({champ}) : « {citation[:50]} »")
    return defauts


BARRIERES = ("relativisation", "preuves naturelles", "algébrisation")
VALEURS = ("échappe", "soumis", "non analysé", "sans objet")


def controler_barrieres(ligne: str) -> list[str]:
    """Champ facultatif : trois barrières, une valeur permise chacune, une source pour échappe ou soumis."""
    defauts = []
    parties = {}
    for morceau in sans_parentheses_hors_source(ligne).split(";"):
        cle, _, valeur = morceau.partition(":")
        parties[cle.strip()] = valeur.strip()
    for barriere in BARRIERES:
        valeur = parties.get(barriere)
        if valeur is None:
            defauts.append(f"R9 : « Rapport aux barrières » sans la barrière « {barriere} »")
            continue
        permise = next((v for v in VALEURS if valeur.startswith(v)), None)
        if permise is None:
            defauts.append(f"R9 : valeur non permise pour {barriere} : {valeur[:40]}")
        elif permise in ("échappe", "soumis") and "(" not in valeur:
            defauts.append(f"R9 : « {permise} » sans source entre parenthèses pour {barriere}")
    return defauts


def sans_parentheses_hors_source(ligne: str) -> str:
    """Masque les « ; » et « : » à l’intérieur des parenthèses de source."""
    sortie, profondeur = [], 0
    for c in ligne:
        profondeur += c == "("
        sortie.append(c if not profondeur or c not in ";:" else " ")
        profondeur -= c == ")" and profondeur > 0
    return "".join(sortie)


def main() -> int:
    arguments = sys.argv[1:]
    exiger_repasse = "--format" not in arguments
    fiches = [Path(a) for a in arguments if a != "--format"]
    if not fiches:
        print(__doc__)
        return 2
    familles, spheres = vocabulaire()
    echecs = 0
    for chemin in fiches:
        defauts, a_relire = controler(chemin, exiger_repasse, familles, spheres)
        echecs += bool(defauts)
        etat = "ÉCHEC " if defauts else ("RELIRE" if a_relire else "OK    ")
        print(etat + " " + chemin.as_posix())
        for ligne in defauts + [l + " (à relire)" for l in a_relire]:
            print("       " + ligne)
    print(f"{len(fiches) - echecs} fiche(s) conforme(s) sur {len(fiches)}.")
    n = COMPTES_R12["lignes"]
    part = lambda k: f"{COMPTES_R12[k]} ({100 * COMPTES_R12[k] / n:.1f} %)" if n else "0"
    print(f"R10 · champs Outil, Hypothèse et Forme : {COMPTES_R10['champs']} ; sans ancrage : {COMPTES_R10['sans_ancrage']}.")
    print(f"R12 · lignes Fournit et Manque : {n} ; avec nom propre ou sigle : {part('noms_propres')} ; "
          f"sans ancrage ni [Inférence] : {part('sans_source')}.")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
