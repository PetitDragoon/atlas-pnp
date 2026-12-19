"""Réglages de l'atelier : tout ce qui est propre à un coffre est lu dans atelier.json (à la racine de l'atelier).
Les valeurs absentes prennent les valeurs par défaut ci-dessous, pensées pour un coffre créé avec le kit de la skill
second-cerveau-ia (piliers « N - Thème », fiches dans « Sources/ », notes de concepts dans « Concepts/ »)."""
import json, os

ATELIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAUTS = {
    "coffre": "../Second cerveau",              # chemin du coffre, absolu ou relatif au dossier de l'atelier
    "nom_obsidian": None,                       # nom du coffre dans Obsidian (bouton « Ouvrir ») ; défaut : nom du dossier
    "titre": "Atelier du second cerveau",
    "surtitre": "",                             # petite ligne au-dessus du titre (nom du projet)
    "dossiers_ouvrages": [],                    # dossiers de 1er niveau dont chaque sous-dossier est un ouvrage (= « source »)
    "dossiers_meme_origine": [],                # autres dossiers dont chaque sous-dossier forme une même origine (une vidéo…)
    "familles_a_auteur": [],                    # familles dont les noms de notes commencent par un auteur
    "dossier_concepts": "Concepts",             # notes de concepts : jamais traitées comme hubs
    "pilier": r"^\d+ - ",                       # dossiers de 1er niveau qui sont des piliers ou des thèmes
    "struct": r"(^|/)(00 - |Index|Carte des|Journal des|Registre|Inventaire|Mode d'emploi|Plan des|Consolidation)",
    "meta": r"^(Audits[^/]*/|[^/]+$)|/Lisez-moi\.md$|/_[^/]+/",
    "modele": "bge-m3",
    "hote": "http://127.0.0.1:11434",
    "port": 8770,
}

def lire():
    f = os.path.join(ATELIER, "atelier.json")
    r = dict(DEFAUTS)
    if os.path.exists(f):
        r.update({k: v for k, v in json.load(open(f, encoding="utf-8")).items() if not k.startswith("_")})
    c = os.path.expanduser(r["coffre"])
    r["coffre"] = os.path.normpath(c if os.path.isabs(c) else os.path.join(ATELIER, c))
    r["nom_obsidian"] = r["nom_obsidian"] or os.path.basename(r["coffre"])
    return r
