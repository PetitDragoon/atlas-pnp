"""Importer les registres d'attente dans memoire/bibliographie.csv, sans doublon.

Usage : python3 -I memoire/importer_bibliographie.py [--essai]

Lit tous les CSV de memoire/bibliographie-a-integrer/ (sauf *.brut.csv) ; bibliographie.csv ne sert
qu'à garder les identifiants BIB-… déjà attribués. Regroupe les lignes d'un même travail :
  1. par identifiant (DOI, arXiv sans version, ISBN), seulement si les titres sont compatibles ;
  2. par clé « Nom année » et titre voisin.
Deux lignes au même identifiant mais aux titres incompatibles ne sont pas fusionnées : elles sont
listées comme conflits dans le rapport (un DOI peut désigner un corrigendum ou un autre article).
Pour chaque travail : la notice la plus complète champ par champ, les identifiants réunis, le
meilleur statut de lecture, et dans « Remarques » les sources qui le citent. Les registres
d'attente ne sont ni modifiés ni supprimés. Avec --essai, rien n'est écrit sauf le rapport.
"""
import csv
import difflib
import glob
import re
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
MAITRE = RACINE / "memoire" / "bibliographie.csv"
ATTENTE = RACINE / "memoire" / "bibliographie-a-integrer"
RAPPORT = ATTENTE / "IMPORT-2026-12-03.md"
RANG_LECTURE = ["lu", "lu (passage", "lu (résumé", "lu en partie", "notice", "cité"]


def plat(texte):
    texte = unicodedata.normalize("NFKD", texte or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", texte).strip()


def identifiants(ligne):
    texte = " ".join([ligne.get("Identifiants", ""), ligne.get("URL légale", "")])
    ids = set()
    for m in re.finditer(r"10\.\d{4,9}/[^\s;,<>\"]+", texte):
        doi = m.group(0).rstrip(".)]").lower()
        if not doi.startswith("10.5555/"):  # numéro interne de l'ACM, pas un DOI
            ids.add("doi:" + doi)
    for m in re.finditer(r"(?:arxiv[:/ ]*|abs/|pdf/)(\d{4}\.\d{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/\d{7})", texte, re.I):
        ids.add("arxiv:" + m.group(1).lower())
    # Casse ignorée : « isbn:978… » est la forme écrite par les registres (correctif du 4 décembre 2026).
    for m in re.finditer(r"ISBN[:\s]*([0-9Xx][0-9Xx\- ]{8,16}[0-9Xx])", texte, re.I):
        chiffres = re.sub(r"[^0-9Xx]", "", m.group(1)).upper()
        if len(chiffres) in (10, 13):
            ids.add("isbn:" + chiffres)
    return ids


ROMAINS = {"i", "ii", "iii", "iv", "v", "vi", "vii", "viii", "ix", "x", "xi", "xii"}


def numeros(titre):
    """Numéros de partie, de tome ou chiffres du titre : « Part I » et « Part II » ne sont pas le même travail."""
    return {m for m in titre.split() if m in ROMAINS} | set(re.findall(r"\d+", titre))


def titres_compatibles(a, b):
    ta, tb = plat(a.get("Titre")), plat(b.get("Titre"))
    if not ta or not tb:
        return True
    if numeros(ta) != numeros(tb):
        return False
    correctif = re.compile(r"^(errat|corrigend|correction|berichtigung|addend|rectificatif)")
    if bool(correctif.match(ta)) != bool(correctif.match(tb)):
        return False  # un erratum n'est pas l'article qu'il corrige
    if ta == tb:
        return True
    court, long_ = sorted((ta, tb), key=len)
    if court in long_ and len(court) >= 0.85 * len(long_):
        return True
    return difflib.SequenceMatcher(None, ta, tb).ratio() >= 0.92


def identifiants_disjoints(a, b):
    """Deux lignes qui portent chacune un DOI (ou un arXiv), sans DOI commun, sont deux travaux."""
    ia, ib = identifiants(a), identifiants(b)
    for genre in ("doi:", "arxiv:"):
        da, db = {i for i in ia if i.startswith(genre)}, {i for i in ib if i.startswith(genre)}
        if da and db and not da & db:
            return True
    return False


def cle(ligne):
    k = plat((ligne.get("Clés") or "").split(",")[0])
    return k or plat(f"{(ligne.get('Auteurs') or '').split(',')[0].split()[-1:]} {ligne.get('Année')}")


def rang(statut):
    s = (statut or "").lower()
    return next((i for i, p in enumerate(RANG_LECTURE) if s.startswith(p)), len(RANG_LECTURE))


class Union:
    def __init__(self, n):
        self.p = list(range(n))

    def trouver(self, i):
        while self.p[i] != i:
            self.p[i] = self.p[self.p[i]]
            i = self.p[i]
        return i

    def unir(self, i, j):
        self.p[self.trouver(i)] = self.trouver(j)


def fusion(groupe, entete):
    sortie = {}
    for champ in entete:
        valeurs = [g[champ].strip() for g in groupe if g.get(champ, "").strip()]
        sortie[champ] = max(valeurs, key=len) if valeurs else ""
    # Clés réunies (la notice la plus longue d'abord) : une ligne de complément ajoute une forme de
    # citation sans retirer celles qui existaient (correctif du 4 décembre 2026).
    cles = []
    for g in sorted(groupe, key=lambda g: -len(g.get("Clés") or "")):
        for c in (g.get("Clés") or "").split(","):
            if c.strip() and c.strip().lower() not in {x.lower() for x in cles}:
                cles.append(c.strip())
    sortie["Clés"] = ", ".join(cles)
    sortie["Identifiants"] = " ; ".join(sorted({i for g in groupe for i in identifiants(g)})) or sortie["Identifiants"]
    sortie["Statut de lecture"] = min((g.get("Statut de lecture", "") for g in groupe), key=rang)
    gratuits = [g for g in groupe if "gratuit" in (g.get("Accès") or "").lower()]
    if gratuits:
        sortie["Accès"] = max((g["Accès"] for g in gratuits), key=len)
        sortie["URL légale"] = max((g.get("URL légale", "") for g in gratuits), key=len) or sortie["URL légale"]
    for champ in ("Fiche dédiée", "Blocages servis"):
        sortie[champ] = " | ".join(sorted({v.strip() for g in groupe for v in (g.get(champ) or "").split("|") if v.strip()}))
    sources = sorted({g["_fichier"] for g in groupe})
    verifs = sorted({g.get("Vérification", "").strip() for g in groupe if g.get("Vérification", "").strip()})
    sortie["Vérification"] = " | ".join(verifs)[:1500]
    remarques = sorted({g.get("Remarques", "").strip() for g in groupe if g.get("Remarques", "").strip()})
    sortie["Remarques"] = " | ".join(remarques + [f"cité dans {len(groupe)} ligne(s) d'attente ({', '.join(sources)})"])[:1500]
    return sortie


def main():
    essai = "--essai" in sys.argv
    entete = open(MAITRE, encoding="utf-8").readline().strip().split(";")
    # Le registre maître est reconstruit à partir des seuls registres d'attente ; ses lignes ne
    # servent qu'à conserver les identifiants BIB-… déjà attribués.
    with open(MAITRE, encoding="utf-8") as f:
        maitre = list(csv.DictReader(f, delimiter=";"))
    lignes = []
    for chemin in sorted(glob.glob(str(ATTENTE / "*.csv"))):
        if chemin.endswith(".brut.csv"):
            continue
        with open(chemin, encoding="utf-8") as f:
            for l in csv.DictReader(f, delimiter=";"):
                l["_fichier"] = Path(chemin).stem.replace("2026-12-0", "").replace("repasse-complete-", "")
                lignes.append(l)
    n = len(lignes)
    u = Union(n)
    conflits = []
    par_id = defaultdict(list)
    for i, l in enumerate(lignes):
        for ident in identifiants(l):
            par_id[ident].append(i)
    for ident, membres in par_id.items():
        tete = membres[0]
        for j in membres[1:]:
            if titres_compatibles(lignes[tete], lignes[j]):
                u.unir(tete, j)
            else:
                conflits.append((ident, lignes[tete].get("Titre", ""), lignes[j].get("Titre", ""), lignes[j]["_fichier"]))
    par_cle = defaultdict(list)
    for i, l in enumerate(lignes):
        par_cle[cle(l)].append(i)
    for membres in par_cle.values():
        for a in range(len(membres)):
            for b in range(a + 1, len(membres)):
                la, lb = lignes[membres[a]], lignes[membres[b]]
                if cle(la).startswith("openai") and plat(la.get("Titre")) != plat(lb.get("Titre")):
                    continue  # les manuscrits d'OpenAI partagent tous la clé « OpenAI 2026 »
                if (plat(la.get("Titre")) and plat(lb.get("Titre")) and titres_compatibles(la, lb)
                        and not identifiants_disjoints(la, lb)):
                    u.unir(membres[a], membres[b])
    groupes = defaultdict(list)
    for i in range(n):
        groupes[u.trouver(i)].append(lignes[i])
    travaux = [fusion(g, entete) for g in groupes.values()]
    travaux.sort(key=lambda t: (plat(t["Clés"]), plat(t["Titre"])))
    # Identifiants déjà attribués, par (clés, titre) puis, en repli, par (première clé, titre) :
    # le repli garde son numéro à un travail auquel on ajoute une clé (« Mulmuley 1987 » devenu
    # « Mulmuley 1987, Vazirani 1987 »). Les listes gardent tous les numéros quand deux notices
    # partagent clés et titre. Sans cela, l'import du 3 décembre 2026 au soir avait renuméroté
    # trois travaux.
    premiere = lambda c: plat((c or "").split(",")[0])
    anciens, par_titre = defaultdict(list), defaultdict(list)
    for l in maitre:
        if l.get("ID"):
            anciens[(plat(l["Clés"]), plat(l["Titre"]))].append(l["ID"])
            par_titre[(premiere(l["Clés"]), plat(l["Titre"]))].append(l["ID"])
    suivant = max([int(l["ID"][4:]) for l in maitre if l.get("ID")] or [0]) + 1
    pris = set()
    for t in travaux:
        libres = [i for i in anciens.get((plat(t["Clés"]), plat(t["Titre"])), []) if i not in pris] \
            or [i for i in par_titre.get((premiere(t["Clés"]), plat(t["Titre"])), []) if i not in pris]
        ident = min(libres) if libres else None
        if not ident:
            ident, suivant = f"BIB-{suivant:05d}", suivant + 1
        t["ID"] = ident
        pris.add(ident)
    cites = sorted(((len(g), fusion(g, entete)) for g in groupes.values()), key=lambda x: -x[0])
    sans_id = sum(1 for t in travaux if not identifiants(t))
    with open(RAPPORT, "w", encoding="utf-8") as f:
        f.write("# Import de la bibliographie (3 décembre 2026)\n\n")
        f.write(f"- Lignes lues : {n} ({len(set(l['_fichier'] for l in lignes))} registres d'attente).\n")
        f.write(f"- Travaux distincts après regroupement : {len(travaux)}.\n")
        f.write(f"- Travaux sans identifiant (DOI, arXiv ou ISBN) : {sans_id}.\n")
        f.write(f"- Conflits d'identifiant (même identifiant, titres incompatibles, non fusionnés) : {len(conflits)}.\n\n")
        f.write("## Travaux les plus cités par les lignes d'attente\n\n| Lignes | Clé | Titre |\n|---:|---|---|\n")
        for k, t in cites[:40]:
            f.write(f"| {k} | {t['Clés']} | {t['Titre'][:90]} |\n")
        f.write("\n## Conflits d'identifiant à trancher\n\n| Identifiant | Titre retenu | Titre en conflit | Registre |\n|---|---|---|---|\n")
        for ident, a, b, fic in conflits:
            f.write(f"| {ident} | {a[:70]} | {b[:70]} | {fic} |\n")
    if not essai:
        with open(MAITRE, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=entete, delimiter=";", extrasaction="ignore")
            w.writeheader()
            w.writerows(sorted(travaux, key=lambda t: t["ID"]))
    print(f"{n} lignes ; {len(travaux)} travaux ; {sans_id} sans identifiant ; {len(conflits)} conflits"
          + (" (essai, rien écrit)" if essai else f" ; écrit : {MAITRE}"))


if __name__ == "__main__":
    main()
