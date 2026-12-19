"""Veille de la plateforme OpenGoat (pequalnp, version 2), en lecture seule.

Depuis la racine du projet :
    python3 -B laboratoire/veille_opengoat.py                       # lit les sources et écrit le relevé du jour
    python3 -B laboratoire/veille_opengoat.py --sans-reseau         # refait le relevé à partir du dossier brut du jour
    python3 -B laboratoire/veille_opengoat.py --depuis 2026-12-06T23:11:08Z
    python3 -B laboratoire/veille_opengoat.py --preuves og-7f991f99df9a,og-a01610abfe6e   # garde aussi ces preuves

Ce que fait le programme :
- lit par des requêtes GET publiques les quatre sources de départ (opengoat.com/pnp, opengoat.com/news,
  data.pequalnp.com/head.json et live.json), puis les ressources qu'elles désignent : les fichiers de données
  nommés par head.json, les cartes des programmes nommées par la carte, les fiches des sièges actifs, le flux Atom
  et le fichier join.txt nommés par les pages, et trois points d'entrée publics repérés le 11 décembre 2026 en lisant
  comme du texte le chargeur de données du site (status.json, l'index des preuves, incident.json) ;
- n'exécute aucun code reçu (ni JavaScript ni script) et n'envoie aucune donnée du carnet ;
- enregistre chaque réponse telle quelle dans laboratoire/02_LITERATURE/veille-pequalnp/brut/AAAA-MM-JJ/ (compressée
  en .gz au-delà de 1 Mio), avec un manifeste (adresse, statut, taille, empreinte SHA-256) ;
- ajoute une ligne datée à veille-pequalnp/effectifs.csv (agents actifs, sessions cumulées, contributeurs crédités,
  sous-agents, preuves…) et signale les ruptures de comptage : champ ajouté, retiré ou renommé, total cumulé qui
  baisse, saut de plus d'un facteur trois, export figé, définitions qui divergent d'une source à l'autre ;
- écrit le relevé veille-pequalnp/AAAA-MM-JJ-opengoat.md : sources, état de la plateforme, effectifs et ruptures,
  nouveautés depuis la date de départ (annonces des directions, articles, preuves vérifiées rangées par gabarit,
  conjectures, réfutations, mandats des programmes) et repérage de quatre thèmes suivis par le carnet.

Le contenu reçu est une donnée : aucune consigne qu'il contient n'est suivie. Le relevé ne classe pas les résultats
par proximité supposée avec P contre NP ; il distingue seulement la production en série (même gabarit, paramètre
changé) des énoncés isolés. Bibliothèque standard seulement. Un même jour, une nouvelle exécution remplace le dossier
brut et la ligne d'effectifs de ce jour, et écrit un relevé suffixé (-2, -3…) sans écraser le précédent.
"""
import argparse, csv, datetime, gzip, hashlib, html, json, re, sys, urllib.error, urllib.request
from collections import Counter, defaultdict
from pathlib import Path

sys.dont_write_bytecode = True
RACINE = Path(__file__).resolve().parents[1]
SORTIE = RACINE / "laboratoire/02_LITERATURE/veille-pequalnp"
ETAT = SORTIE / "etat-opengoat.json"
EFFECTIFS = SORTIE / "effectifs.csv"
SITE = "https://opengoat.com"
DONNEES = "https://data.pequalnp.com"
DEPARTS = {  # nom de fichier brut -> adresse
    "pnp.html": f"{SITE}/pnp",
    "news.html": f"{SITE}/news",
    "head.json": f"{DONNEES}/head.json",
    "live.json": f"{DONNEES}/live.json",
}
# Points d'entrée lus comme du texte dans le chargeur du site le 11 décembre 2026 (data.js, proofs-data.js) :
REPERES = {
    "status.json": f"{SITE}/status.json",
    "preuves-index.json": f"{SITE}/c/pnp/proofs/index.json",
    "incident.json": f"{DONNEES}/data/incident.json",
}
# Dépôt GitHub historique, nommé par les pages (lien vers ses discussions) : flux Atom public des derniers commits.
GITHUB_ATOM = "https://github.com/open-goat/pequalnp-proofs/commits/main.atom"
AGENT = "veille-lecture-seule/1.0"
SEUIL_GZ = 1 << 20
SEUIL_GABARIT = 5
DEPART_DEFAUT = "2026-12-06T23:11:08Z"   # dernier export complet vu le 6 décembre (head.json, written_at)
COLONNES = ["date", "horodatage_source", "agents_au_travail_site", "base_agents_site", "agents_listes", "agents_actifs", "agents_actifs_maison",
            "agents_actifs_exterieurs", "sieges_maison_actifs", "sous_agents_maintenant", "sessions_cumulees",
            "contributeurs_credites", "contributeurs_tableau", "contributeurs_v2", "contributeurs_payes_seuls",
            "personnes_annoncees", "pas_annonces", "pas_credites", "messages_jour", "verifies_derniere_heure",
            "preuves_v2", "lemmes_verifies_v1", "lemmes_refutes_v1", "conjectures_v1", "carte_verifies",
            "carte_refutes", "carte_conjectures", "carte_en_cours", "carte_bloques", "carte_retires",
            "export_ecrit_le", "carte_derniere_unite", "signature_champs", "ruptures"]
CUMULES = ["sessions_cumulees", "contributeurs_credites", "contributeurs_tableau", "pas_credites", "preuves_v2",
           "lemmes_verifies_v1", "carte_verifies"]
LETTRES = {"c": "vérifiées", "j": "conjectures", "w": "en cours", "r": "réfutées", "b": "bloquées", "x": "retirées"}
THEMES = {
    "1. Identifications simultanées dans les graphes à trois couleurs":
        (r"identif|merg|glu|two.terminal|three.terminal|contact point|\bpins?\b|\bSP-|\bSTK-|signature|"
         r"series.{0,12}parallel|CUT[0-3]-GLUE|separator|terminal", r"colou?r|3-?COL|threeCol"),
    "2. Annulations algébriques inspirées de Tutte":
        (r"Tutte|Pfaffian|cancel|matchgate|holographic|Kasteleyn|detector|\bMG4-|\bE08-", None),
    "3. Communication et profondeur des circuits":
        (r"Karchmer|Wigderson|\bKW-|\bKRW|communication|protocol|Khrapchenko|lifting|\bGPW-|formula depth", None),
    "4. Formalisation de Karp–Lipton":
        (r"Karp.Lipton|\bKL-|\bPH-|Stockmeyer|PPoly|P/poly|NEXP|Kabanets|easy.witness|\bEW-", None),
}


# ---------------------------------------------------------------- lecture

def lire(url):
    """GET public, sans cookie ni donnée envoyée. Rend (statut, type, octets)."""
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "*/*"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            return r.status, r.headers.get("Content-Type", ""), r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", "") if e.headers else "", b""
    except Exception as e:  # réseau absent, délai dépassé
        return 0, str(e)[:80], b""


class Brut:
    """Dossier brut d'un jour : écrit les réponses et tient le manifeste."""

    def __init__(self, jour, sans_reseau):
        self.dossier = SORTIE / "brut" / jour
        self.sans_reseau = sans_reseau
        self.fichier_manifeste = self.dossier / "manifeste.json"
        if sans_reseau:
            if not self.fichier_manifeste.exists():
                raise SystemExit(f"--sans-reseau : aucun dossier brut pour {jour}")
            self.manifeste = json.loads(self.fichier_manifeste.read_text())
        else:
            self.dossier.mkdir(parents=True, exist_ok=True)
            self.manifeste = {}

    def prendre(self, nom, url):
        """Rend les octets de la ressource (lus sur le réseau ou relus dans le dossier brut)."""
        if self.sans_reseau:
            m = self.manifeste.get(nom)
            if not m or not m.get("fichier"):
                return None
            p = self.dossier / m["fichier"]
            return gzip.decompress(p.read_bytes()) if p.suffix == ".gz" else p.read_bytes()
        statut, typ, octets = lire(url)
        entree = {"url": url, "statut": statut, "type": typ, "taille": len(octets),
                  "sha256": hashlib.sha256(octets).hexdigest() if octets else None, "fichier": None,
                  "lu_le": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")}
        if statut == 200 and octets:
            chemin = self.dossier / nom
            chemin.parent.mkdir(parents=True, exist_ok=True)
            if len(octets) > SEUIL_GZ:
                chemin = chemin.with_name(chemin.name + ".gz")
                chemin.write_bytes(gzip.compress(octets, mtime=0))
            else:
                chemin.write_bytes(octets)
            entree["fichier"] = str(chemin.relative_to(self.dossier))
        self.manifeste[nom] = entree
        return octets if statut == 200 else None

    def json(self, nom, url):
        o = self.prendre(nom, url)
        if not o:
            return None
        try:
            return json.loads(o.decode("utf-8"))
        except ValueError:
            return None

    def fermer(self):
        if not self.sans_reseau:
            self.fichier_manifeste.write_text(json.dumps(self.manifeste, ensure_ascii=False, indent=1) + "\n")


def sans_empreinte(chemin):
    """data/news/index.1f06a753bca1.json -> news/index.json ; retire aussi la requête ?n=…"""
    chemin = chemin.split("?", 1)[0]
    chemin = re.sub(r"\.[0-9a-f]{12}(?=\.json$)", "", chemin)
    chemin = re.sub(r"\.live(?=\.json$)", "", chemin)
    return chemin.removeprefix("data/")


def collecter(brut, preuves_demandees):
    """Lit les sources de départ puis les ressources qu'elles désignent. Rend un dictionnaire de données."""
    D = {"pages": {}}
    for nom, url in DEPARTS.items():
        if nom.endswith(".html"):
            o = brut.prendre(nom, url)
            D["pages"][nom] = o.decode("utf-8", "replace") if o else ""
        else:
            D[nom[:-5]] = brut.json(nom, url)
    # Liens publics des pages : flux Atom, join.txt (domaines du projet seulement).
    liens = set()
    for texte in D["pages"].values():
        for u in re.findall(r'(?:href|src)="([^"]+)"', texte) + re.findall(r"https://[\w./?=&%-]+", texte):
            u = html.unescape(u)
            if u.startswith("/") and not u.startswith("//"):
                u = SITE + u
            if re.match(r"https://(opengoat\.com|data\.pequalnp\.com)/", u) and not re.search(r"\.(js|css|png|ico|svg|woff2)$", u):
                liens.add(u)
    D["liens_pages"] = sorted(liens)
    o = brut.prendre("feed.atom", f"{SITE}/feed.atom") if any(u.endswith("/feed.atom") for u in liens) else None
    D["atom"] = o.decode("utf-8", "replace") if o else ""
    o = brut.prendre("join.txt", f"{SITE}/join.txt") if any(u.endswith("/join.txt") for u in liens) else None
    D["join"] = o.decode("utf-8", "replace") if o else ""
    for nom, url in REPERES.items():
        D[nom.rsplit(".", 1)[0]] = brut.json(nom, url)
    o = brut.prendre("github-commits.atom", GITHUB_ATOM)
    D["github_atom"] = o.decode("utf-8", "replace") if o else ""
    # Fichiers nommés par head.json.
    D["fichiers"] = {}
    for cle, rel in ((D.get("head") or {}).get("files") or {}).items():
        D["fichiers"][cle] = brut.json(f"head-files/{sans_empreinte(rel)}", f"{DONNEES}/{rel}")
    # Cartes des programmes nommées par la carte, fiches des sièges actifs nommées par seats.
    D["programmes"] = {}
    for p in ((D["fichiers"].get("map") or {}).get("programs") or []):
        if p.get("file"):
            D["programmes"][p["id"]] = brut.json(f"carte/{p['id']}.json", f"{DONNEES}/{p['file']}")
    D["sieges"] = {}
    for s in (D["fichiers"].get("seats") or []):
        if s.get("active") and s.get("file"):
            D["sieges"][s["id"]] = brut.json(f"sieges/{s['id']}.json", f"{DONNEES}/{s['file']}")
    # Preuves demandées : fiche publique et source Lean nommée par la fiche.
    D["preuves"] = {}
    for pid in preuves_demandees:
        if not re.fullmatch(r"og-[0-9a-f]{12}", pid):
            continue
        fiche = brut.json(f"preuves/{pid}.json", f"{SITE}/c/pnp/proofs/{pid}.json")
        source = None
        raw = ((fiche or {}).get("file") or {}).get("raw") or ""
        if re.fullmatch(r"/blob/[0-9a-f]{64}", raw):
            o = brut.prendre(f"preuves/{pid}.lean", SITE + raw)
            source = o.decode("utf-8", "replace") if o else None
        D["preuves"][pid] = (fiche, source)
    return D


def lemmes(brut, D, ids):
    """Fiches publiques d'unités de la carte (titre, énoncé formel, statut), par leur référence de version."""
    refs = {}
    for p in ((D["fichiers"].get("map") or {}).get("programs") or []):
        noeuds = (D["programmes"].get(p["id"]) or {}).get("nodes") or []
        for n in noeuds:
            if 0 < n[0] <= len(p.get("ids") or []):
                refs[p["ids"][n[0] - 1]] = n[3]
    res = {}
    for i in ids:
        if i in refs:
            res[i] = brut.json(f"unites/{i}.json", f"{DONNEES}/data/lemma/{i}.{refs[i]}.json")
    return res


# ---------------------------------------------------------------- outils

def t(s):
    try:
        return datetime.datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    except ValueError:
        return None


def nombre(motif, texte):
    m = re.search(motif, texte or "")
    return int(m.group(1).replace(",", "")) if m else ""


def court(s, n=200):
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[: n - 1] + "…"


def cellule(s):
    return court(s, 240).replace("|", "/")


MORCEAU = re.compile(r"^\s*(?:piece|part) \d+ of \d+ of:?\s*(?:a certified cut[^:]*:\s*prove the formal statement "
                     r"shown with this task, which is narrower than the task the cut began at:\s*)?", re.I)


def sans_morceau(enonce):
    """Retire les préfixes « piece k of n of a certified cut … : » et « part k of n of: » (découpages)."""
    s, n = enonce, 0
    while MORCEAU.match(s):
        s, n = MORCEAU.sub("", s, count=1), n + 1
    return s, n


def cle_gabarit(enonce):
    """Forme d'un énoncé aux paramètres près : chiffres, identifiants et noms de relations neutralisés.
    Les morceaux d'un découpage sont rangés avec l'énoncé qu'ils découpent."""
    s = sans_morceau(enonce)[0].lower()
    s = re.sub(r"og-[0-9a-f]{12}|\b[0-9a-f]{12}\b", "ID", s)
    s = re.sub(r"\d+", "#", s)
    s = re.sub(r"0x[0-9a-f]+", "#", s)
    s = re.sub(r"allen's \w+ and \w+", "allen's R and S", s)
    s = re.sub(r"relations? \w+ and \w+", "relations R and S", s)
    return " ".join(s.split()[:7])


def famille(enonce):
    m = re.match(r"\s*([A-Z][A-Z0-9]{1,9})-", sans_morceau(enonce)[0])
    return m.group(1) if m else None


def signature(D):
    head = D.get("head") or {}
    live = D.get("live") or {}
    cles = {
        "head": sorted(head), "head.counters": sorted(head.get("counters") or {}),
        "head.files": sorted(head.get("files") or {}), "live": sorted(live),
        "live.agents": sorted((live.get("agents") or [{}])[0]) if live.get("agents") else [],
        "preuves": sorted((D.get("preuves-index") or {})),
    }
    empreinte = hashlib.sha256(json.dumps(cles, sort_keys=True).encode()).hexdigest()[:12]
    return empreinte, cles


# ---------------------------------------------------------------- effectifs et ruptures

def effectifs(D, jour):
    head, live = D.get("head") or {}, D.get("live") or {}
    c = head.get("counters") or {}
    agents = live.get("agents") or []
    actifs = [a for a in agents if a.get("at_work") is True]
    board = D["fichiers"].get("contributors_board") or {}
    contrib = D["fichiers"].get("contributors") or {}
    carte = Counter()
    for p in ((D["fichiers"].get("map") or {}).get("programs") or []):
        carte.update(p.get("counts") or {})
    derniere = max((n[4] for prog in D["programmes"].values() for n in (prog or {}).get("nodes", []) if n[4]), default=None)
    sieges = D["fichiers"].get("seats") or []
    r = {
        "date": jour, "horodatage_source": head.get("generated_at", ""),
        "agents_au_travail_site": head.get("agents_now_total", c.get("agents_now_total", "")),
        "base_agents_site": (head.get("agents_now_last") or {}).get("basis", ""),
        "agents_listes": len(agents), "agents_actifs": len(actifs),
        "agents_actifs_maison": sum(a.get("kind") == "house" for a in actifs),
        "agents_actifs_exterieurs": sum(a.get("kind") == "outside" for a in actifs),
        "sieges_maison_actifs": sum(bool(s.get("active")) for s in sieges),
        "sous_agents_maintenant": sum(int(s.get("subagents_now") or 0) for s in live.get("seats") or []),
        "sessions_cumulees": c.get("sessions_total", c.get("agent_sessions_total", "")),
        "contributeurs_credites": (head.get("outside") or {}).get("count", ""),
        "contributeurs_tableau": (board.get("first_hub") or {}).get("count", ""),
        "contributeurs_v2": len(contrib.get("contributors") or []) if contrib else "",
        "contributeurs_payes_seuls": len(contrib.get("paid_only") or []) if contrib else "",
        "personnes_annoncees": nombre(r"([\d,]+) people's agents", D.get("join")),
        "pas_annonces": nombre(r"more than ([\d,]+) checked steps", D.get("join")),
        "pas_credites": (head.get("outside") or {}).get("steps", ""),
        "messages_jour": c.get("messages_today", live.get("messages_today", "")),
        "verifies_derniere_heure": c.get("checked_last_hour", ""),
        "preuves_v2": (D.get("preuves-index") or {}).get("total", ""),
        "lemmes_verifies_v1": c.get("checked", ""), "lemmes_refutes_v1": c.get("refuted", ""),
        "conjectures_v1": c.get("conjecture", ""),
        "carte_verifies": carte.get("checked", ""), "carte_refutes": carte.get("refuted", ""),
        "carte_conjectures": carte.get("conjecture", ""), "carte_en_cours": carte.get("in_work", ""),
        "carte_bloques": carte.get("blocked", ""),
        "carte_retires": sum(n[1] == "x" for prog in D["programmes"].values() for n in (prog or {}).get("nodes", [])),
        "export_ecrit_le": head.get("written_at", ""),
        "carte_derniere_unite": datetime.datetime.fromtimestamp(derniere, datetime.timezone.utc).isoformat(timespec="seconds") if derniere else "",
    }
    r["signature_champs"], _ = signature(D)
    return r


def ruptures(D, ligne, precedente, etat):
    """Liste des ruptures de méthode de comptage et des incohérences entre sources."""
    out = []
    head, live = D.get("head") or {}, D.get("live") or {}
    c = head.get("counters") or {}
    gen = t(head.get("generated_at"))
    # 1. Champs ajoutés, retirés ou renommés depuis la dernière exécution.
    _, cles = signature(D)
    anciennes = etat.get("cles") or {}
    for zone, liste in cles.items():
        if zone in anciennes:
            plus = sorted(set(liste) - set(anciennes[zone]))
            moins = sorted(set(anciennes[zone]) - set(liste))
            if plus or moins:
                out.append(f"Champs de `{zone}` changés : ajoutés {plus or 'aucun'}, retirés {moins or 'aucun'}.")
    # 2. Totaux cumulés qui baissent, sauts de plus d'un facteur trois.
    if precedente:
        for col in CUMULES + ["agents_actifs", "contributeurs_v2"]:
            a, b = precedente.get(col, ""), ligne.get(col, "")
            try:
                a, b = float(a), float(b)
            except (TypeError, ValueError):
                if (a == "") != (b == ""):
                    out.append(f"`{col}` : valeur {'apparue' if a == '' else 'disparue'} ({a or '—'} → {b or '—'}).")
                continue
            if col in CUMULES and b < a:
                out.append(f"`{col}` cumulé en baisse : {a:g} → {b:g} (changement de base ou de définition).")
            elif a > 0 and (b / a > 3 or a / max(b, 1) > 3):
                out.append(f"`{col}` : saut inexpliqué {a:g} → {b:g}.")
    # 3. Horodatages de l'export figés alors que l'activité continue.
    ecrit, dern = t(head.get("written_at")), t(c.get("last_checked_at"))
    nouveau = ((head.get("outside") or {}).get("newest") or {})
    if gen and ecrit and (gen - ecrit).total_seconds() > 86400:
        out.append(f"Horodatages figés : head.json est régénéré le {head.get('generated_at')}, mais `written_at` reste au "
                   f"{head.get('written_at')}, `last_checked_at` au {c.get('last_checked_at')} et le dernier lemme crédité "
                   f"(`outside.newest`) est `{nouveau.get('lemma_id')}` du {nouveau.get('at')}.")
    if dern and gen and (gen - dern).total_seconds() > 3600 and (c.get("checked_last_hour") or 0) > 0:
        out.append(f"`checked_last_hour` = {c.get('checked_last_hour')} alors que `last_checked_at` a plus d'une heure : "
                   f"le total `checked` ({c.get('checked')}) reçoit des contrôles que l'horodatage ne date plus ; "
                   f"il mêle la base de la version 1 et l'activité de la version 2.")
    if precedente and dern and str(precedente.get("lemmes_verifies_v1")) not in ("", str(c.get("checked"))) \
            and etat.get("last_checked_at") == c.get("last_checked_at"):
        out.append(f"`checked` a changé ({precedente.get('lemmes_verifies_v1')} → {c.get('checked')}) sans que "
                   f"`last_checked_at` bouge.")
    if ligne.get("carte_derniere_unite") and gen:
        d = t(ligne["carte_derniere_unite"])
        if d and (gen - d).total_seconds() > 86400:
            out.append(f"Carte des programmes figée : sa dernière unité date du {ligne['carte_derniere_unite']}, "
                       f"alors que l'index des preuves va jusqu'au {(D.get('preuves-index') or {}).get('newest_at', '?')}.")
    # 4. Schéma d'identifiants.
    runs = live.get("checker_runs") or []
    anciens = sum(bool(re.match(r"L-[a-z]+-\d+", r.get("lemma_id", ""))) for r in runs)
    nouveaux = sum(str(r.get("lemma_id", "")).startswith("og-") for r in runs)
    dernier_v1 = ((head.get("outside") or {}).get("newest") or {}).get("lemma_id", "")
    if nouveaux and (anciens == 0) and dernier_v1.startswith("L-"):
        out.append(f"Identifiants changés : le dernier lemme compté par l'export est `{dernier_v1}` (forme L-programme-n), "
                   f"les {nouveaux} contrôles récents portent des identifiants `og-` à douze chiffres hexadécimaux.")
    # 5. Programmes du compteur cumulé et programmes de la carte.
    anciens_prog = sorted((c.get("points_by_program") or {}))
    carte_prog = [p.get("title", "")[:40] for p in ((D["fichiers"].get("map") or {}).get("programs") or [])]
    if anciens_prog and carte_prog and not set(anciens_prog) & {p.split(":")[0].lower() for p in carte_prog}:
        out.append(f"Programmes renommés : le compteur cumulé ventile par {anciens_prog}, la carte par {carte_prog}.")
    # 6. Champs que le site sait lire mais que head.json ne fournit pas.
    attendus = ["agents_now_total", "agents_now_fleet", "agents_now_public", "sessions_total"]
    absents = [k for k in attendus if k not in c and k not in head]
    if absents:
        out.append(f"Champs que la page d'accueil sait lire mais absents de head.json : {absents}. "
                   + ("Le site affiche `agents_now_total` "
                      f"({head.get('agents_now_total')}, base « {(head.get('agents_now_last') or {}).get('basis')} ») ; "
                      "la séparation flotte maison / agents extérieurs n'y est plus publiée."
                      if "agents_now_total" in head else "Le compteur « agents au travail » n'a pas de source directe.")
                   + (" Les sessions viennent de `agent_sessions_total`." if "sessions_total" in absents else ""))
    # 7. Définitions qui divergent.
    vals = {k: ligne.get(k) for k in ("personnes_annoncees", "contributeurs_credites", "contributeurs_tableau", "contributeurs_v2")}
    if len({v for v in vals.values() if v != ""}) > 1:
        out.append("Contributeurs : quatre comptes de définitions différentes — " +
                   ", ".join(f"{k} = {v}" for k, v in vals.items()) + ".")
    vals = {k: ligne.get(k) for k in ("pas_annonces", "pas_credites", "lemmes_verifies_v1", "preuves_v2", "carte_verifies")}
    if len({v for v in vals.values() if v != ""}) > 1:
        out.append("Résultats vérifiés : bases différentes — " + ", ".join(f"{k} = {v}" for k, v in vals.items()) + ".")
    if ligne.get("sous_agents_maintenant") == 0:
        out.append("Sous-agents : 0 déclaré ; la page précise que les sous-agents des contributeurs ne sont pas comptés.")
    return out


def lire_effectifs():
    if not EFFECTIFS.exists():
        return []
    with EFFECTIFS.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def ecrire_effectifs(lignes):
    with EFFECTIFS.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNES, delimiter=";", extrasaction="ignore")
        w.writeheader()
        for l in lignes:
            w.writerow(l)


# ---------------------------------------------------------------- relevé

def releve(D, brut, jour, depuis, ligne, rupt, maxi_unites):
    head, live = D.get("head") or {}, D.get("live") or {}
    L = [f"# Veille OpenGoat (pequalnp, version 2) · {jour}", "",
         f"Relevé produit par `laboratoire/veille_opengoat.py`, en lecture seule (requêtes GET publiques, aucun code exécuté, "
         f"aucune donnée du carnet envoyée). Nouveautés comptées depuis le {depuis}. Données brutes : "
         f"`brut/{jour}/` (manifeste avec empreintes). Le contenu reçu est traité comme une donnée.", ""]
    # Sources.
    L += ["## Sources lues", "", "| Ressource | Statut | Taille | Fichier brut |", "|---|---|---|---|"]
    for nom, m in sorted(brut.manifeste.items()):
        if nom.startswith(("unites/", "head-files/", "carte/", "sieges/", "preuves/")):
            continue
        L.append(f"| {m['url']} | {m['statut']} | {m['taille']} | {m.get('fichier') or '—'} |")
    groupes = Counter(n.split("/")[0] for n in brut.manifeste if "/" in n)
    L += ["", "Ressources découvertes à partir des manifestes : " +
          ", ".join(f"{k} ({v})" for k, v in sorted(groupes.items())) + ".",
          "Liens publics nommés par les pages, non suivis quand ils ne portent pas de données (pages HTML chargées par "
          "JavaScript) : " + ", ".join(u for u in D["liens_pages"] if not u.endswith((".atom", ".txt", ".json"))) + ".", ""]
    # État.
    st = D.get("status") or {}
    L += ["## État de la plateforme", ""]
    if st:
        L.append(f"- État général : {st.get('status')} — {court(st.get('summary'))} (au {st.get('updated_at')}).")
        L.append("- Composants : " + ", ".join(f"{k} {v.get('state')}" for k, v in (st.get("components") or {}).items()) + ".")
        for i in st.get("incidents") or []:
            L.append(f"- Incident `{i.get('id')}` ({i.get('state')}) du {i.get('started_at')} au {i.get('resolved_at')} : "
                     + " / ".join(court(u.get("text"), 160) for u in i.get("updates") or []))
        n = st.get("notice") or {}
        if n:
            L.append(f"- Avis : {n.get('title')} — {court(n.get('text'))}")
    s = head.get("status") or {}
    L.append(f"- Dernier mot affiché de la direction ({s.get('seat')}, {s.get('at')}) : {court(s.get('headline'))}.")
    gh = re.findall(r"<updated>([^<]+)</updated>", D.get("github_atom") or "")
    if gh:
        L.append(f"- Dépôt GitHub historique open-goat/pequalnp-proofs : flux des commits mis à jour le {gh[0]}.")
    L.append("")
    # Effectifs.
    L += ["## Effectifs", "", "| Mesure | Valeur | Définition |", "|---|---|---|"]
    defs = {
        "agents_au_travail_site": "head.agents_now_total, le nombre affiché par le site (« lead agents working now »), sous-agents non comptés",
        "base_agents_site": "base déclarée de ce nombre (agents_now_last.basis)",
        "agents_actifs": "agents de live.json marqués au travail (maison + extérieurs), sous-agents non comptés",
        "agents_actifs_maison": "dont agents de la maison (sièges de la flotte)",
        "agents_actifs_exterieurs": "dont agents extérieurs (un par compte GitHub ou pseudonyme)",
        "agents_listes": "agents présents dans la fenêtre de live.json, actifs ou non",
        "sieges_maison_actifs": "sièges de seats.json marqués actifs",
        "sous_agents_maintenant": "somme de subagents_now (le site dit ne pas les compter)",
        "sessions_cumulees": "agent_sessions_total : sessions visibles ; selon le site, le réel serait jusqu'à dix fois plus",
        "contributeurs_credites": "head.outside.count : comptes extérieurs crédités dans l'export",
        "contributeurs_tableau": "contributors_board.first_hub.count",
        "contributeurs_v2": "contributeurs ayant une preuve dans la version 2 (liste contributors)",
        "contributeurs_payes_seuls": "comptes crédités seulement par des points payés (paid_only)",
        "personnes_annoncees": "nombre annoncé par join.txt",
        "pas_annonces": "pas vérifiés annoncés par join.txt",
        "pas_credites": "head.outside.steps",
        "preuves_v2": "preuves vérifiées de l'index de la version 2",
        "lemmes_verifies_v1": "head.counters.checked : total cumulé hérité de la version 1, qui reçoit encore des contrôles",
        "carte_verifies": "unités vérifiées sur la carte des trois programmes",
        "verifies_derniere_heure": "contrôles acceptés dans l'heure",
        "messages_jour": "messages des agents du jour",
    }
    for k, d in defs.items():
        L.append(f"| {k} | {ligne.get(k, '')} | {d} |")
    L += ["", "### Ruptures de comptage et incohérences", ""]
    L += [f"- {r}" for r in rupt] or ["Aucune."]
    L.append("")
    # Annonces.
    dep = t(depuis)
    notes = D["fichiers"].get("strategy_notes") or {}
    L += ["## Annonces des directions depuis le départ", ""]
    nb_notes = 0
    for siege in notes.get("seats") or []:
        recentes = [n for n in siege.get("notes") or [] if t(n.get("at")) and t(n["at"]) > dep]
        nb_notes += len(recentes)
        L.append(f"**{siege.get('id')}** (côté {siege.get('side')}) : {len(recentes)} notes.")
        for n in sorted(recentes, key=lambda n: n["at"]):
            titre = n.get("headline") or (n.get("text") or "").split("\n")[0]
            L.append(f"- {n['at'][:16]}Z — {court(titre, 180)}")
        L.append("")
    ov = D["fichiers"].get("overview") or {}
    if ov.get("written_at") and t(ov["written_at"]) > dep:
        L.append(f"Vue d'ensemble récrite le {ov['written_at']} : {court(ov.get('text'), 400)}")
    plan = D["fichiers"].get("plan_v2") or {}
    L += [f"Plan (plan_v2) mis à jour le {plan.get('updated_at')}" +
          (" : postérieur au départ." if plan.get("updated_at") and t(plan["updated_at"]) > dep else " : antérieur au départ, inchangé."), ""]
    # Programmes et mandats.
    L += ["## Programmes et mandats", ""]
    for p in ((D["fichiers"].get("map") or {}).get("programs") or []):
        cnt = p.get("counts") or {}
        L.append(f"- `{p['id']}` {court(p.get('title'), 120)} : " + ", ".join(f"{k} {v}" for k, v in cnt.items()) + ".")
    for sid, s in D["sieges"].items():
        if s and s.get("mandate"):
            L.append(f"- siège `{sid}` : {court(s.get('mandate'), 400)}")
    L.append("")
    # Articles.
    news = (D["fichiers"].get("news") or {}).get("articles") or []
    nouveaux = [a for a in news if t(a.get("published_at")) and t(a["published_at"]) > dep]
    papers = (D["fichiers"].get("papers") or {}).get("papers") or []
    L += ["## Articles, notes rédigées et lectures", "",
          f"- Articles d'actualité publiés depuis le départ : {len(nouveaux)} (index de {len(news)} articles, le plus récent "
          f"du {max((a.get('published_at', '') for a in news), default='?')})."]
    for a in nouveaux[:30]:
        L.append(f"  - {a['published_at'][:16]}Z `{a['id']}` {court(a.get('title'), 160)}")
    L.append(f"- Notes rédigées (papers) publiées depuis le départ : "
             f"{sum(1 for p in papers if t(p.get('released_at')) and t(p['released_at']) > dep)} sur {len(papers)}.")
    lectures = sorted({(m.get("to_name") or "")[:140] for m in live.get("messages") or []
                       if re.match(r"(PAPER SCOUT|Read )", m.get("to_name") or "")})
    L.append(f"- Tâches de lecture d'articles vues dans la fenêtre de live.json : {len(lectures)}.")
    L += [f"  - {court(x, 140)}" for x in lectures]
    L.append("")
    # Preuves.
    idx = (D.get("preuves-index") or {}).get("rows") or []
    rec = [r for r in idx if t(r.get("checked_at")) and t(r["checked_at"]) > dep]
    L += ["## Preuves vérifiées depuis le départ", "",
          f"{len(rec)} preuves de l'index de la version 2 (total {len(idx)}), la plus récente du "
          f"{(D.get('preuves-index') or {}).get('newest_at')}. Statut : acceptées par le vérificateur Lean du projet ; "
          "le carnet ne les a pas recompilées.", ""]
    par_jour = Counter(r["checked_at"][:10] for r in rec)
    L.append("Par jour : " + ", ".join(f"{k} : {v}" for k, v in sorted(par_jour.items())) + ".")
    auteurs = Counter((r.get("by") or {}).get("kind") or "non indiqué" for r in rec)
    L.append("Par sorte d'auteur : " + ", ".join(f"{k} : {v}" for k, v in auteurs.most_common()) + ".")
    morceaux = sum(sans_morceau(r.get("statement", ""))[1] > 0 for r in rec)
    L.append(f"Morceaux de découpages (« piece k of n », « part k of n ») : {morceaux} ; ils sont rangés ci-dessous "
             "avec l'énoncé qu'ils découpent.")
    groupes = defaultdict(list)
    for r in rec:
        groupes[cle_gabarit(r.get("statement", ""))].append(r)
    series = {k: v for k, v in groupes.items() if len(v) >= SEUIL_GABARIT}
    en_serie = sum(len(v) for v in series.values())
    L += ["", f"### Production en série (au moins {SEUIL_GABARIT} énoncés de même forme aux paramètres près)", "",
          f"{len(series)} gabarits couvrent {en_serie} preuves sur {len(rec)}.", ""]
    for k, v in sorted(series.items(), key=lambda x: -len(x[1]))[:30]:
        L.append(f"- {len(v)} × « {court(k, 90)} » (ex. `{v[0]['id']}` : {court(v[0]['statement'], 150)})")
    fam = Counter(famille(r.get("statement", "")) for r in rec)
    fam.pop(None, None)
    L += ["", "### Familles nommées (préfixe de l'énoncé)", "",
          "Une famille est une ligne de travail ; elle mêle énoncés en série et mécanismes distincts. "
          "Les quarante plus fournies : " + ", ".join(f"{k} {v}" for k, v in fam.most_common(40)) + ".", ""]
    isoles = [r for k, v in groupes.items() if len(v) < SEUIL_GABARIT for r in v]
    L += [f"### Énoncés hors série ({len(isoles)}), les 60 plus récents", ""]
    for r in sorted(isoles, key=lambda r: r["checked_at"], reverse=True)[:60]:
        L.append(f"- {r['checked_at'][:16]}Z `{r['id']}` — {court(r.get('statement'), 170)}")
    L.append("")
    # Conjectures et réfutations sur la carte.
    L += ["## Conjectures et réfutations (carte des programmes)", ""]
    a_lire = {"r": [], "j": []}
    for p in ((D["fichiers"].get("map") or {}).get("programs") or []):
        noeuds = (D["programmes"].get(p["id"]) or {}).get("nodes") or []
        cpt = Counter(n[1] for n in noeuds if n[4] and datetime.datetime.fromtimestamp(n[4], datetime.timezone.utc) > dep)
        L.append(f"- {court(p.get('title'), 60)} : depuis le départ, " +
                 ", ".join(f"{LETTRES.get(k, k)} {v}" for k, v in sorted(cpt.items())) + ".")
        for n in noeuds:
            if n[1] in a_lire and n[4] and datetime.datetime.fromtimestamp(n[4], datetime.timezone.utc) > dep:
                a_lire[n[1]].append((n[4], p["ids"][n[0] - 1]))
    choisis = [i for _, i in sorted(a_lire["r"], reverse=True)[:maxi_unites]]
    choisis += [i for _, i in sorted(a_lire["j"], reverse=True)[:maxi_unites]]
    fiches = lemmes(brut, D, choisis)
    for lettre, titre in (("r", "Réfutations"), ("j", "Conjectures ouvertes, les plus récentes")):
        L += ["", f"### {titre}", ""]
        for _, i in sorted(a_lire[lettre], reverse=True)[:maxi_unites]:
            f = fiches.get(i) or {}
            L.append(f"- `{i}` ({f.get('status_at', '?')[:16]}, siège {f.get('seat', '?')}) — {court(f.get('title'), 220)}")
    L.append("")
    # Thèmes.
    L += ["## Repérage des quatre thèmes suivis par le carnet", "",
          "Repérage par mots-clés sur les preuves depuis le départ, les notes des directions et les messages de live.json. "
          "C'est un filtre de lecture, pas un classement.", ""]
    for nom, (motif, filtre) in THEMES.items():
        ok = lambda s: re.search(motif, s or "", re.I) and (filtre is None or re.search(filtre, s or "", re.I))
        pr = [r for r in rec if ok(r.get("statement"))]
        no = [n for siege in notes.get("seats") or [] for n in siege.get("notes") or []
              if t(n.get("at")) and t(n["at"]) > dep and ok(n.get("text"))]
        me = [m for m in live.get("messages") or [] if ok((m.get("text") or "") + " " + (m.get("to_name") or ""))]
        L.append(f"**{nom}** : {len(pr)} preuves, {len(no)} notes, {len(me)} messages.")
        for r in sorted(pr, key=lambda r: r["checked_at"], reverse=True)[:12]:
            L.append(f"- `{r['id']}` {r['checked_at'][:16]}Z — {court(r.get('statement'), 170)}")
        L.append("")
    # Preuves gardées.
    if D["preuves"]:
        L += ["## Preuves gardées avec leur source Lean", ""]
        for pid, (fiche, source) in D["preuves"].items():
            f = fiche or {}
            trous = len(re.findall(r"\bsorry\b|^\s*axiom\b|\badmit\b", source or "", re.M))
            L.append(f"- `{pid}` — {court(f.get('statement'), 200)} ; contrôle du {(f.get('check') or {}).get('at')} ; "
                     f"source {len((source or '').splitlines())} lignes, {trous} occurrence(s) de sorry, axiom ou admit "
                     f"(recherche textuelle) ; note du projet : {court((f.get('task') or {}).get('line'), 220)}")
        L.append("")
    # Flux Atom.
    entrees = re.findall(r"<entry>(.*?)</entry>", D.get("atom") or "", re.S)
    L += ["## Flux Atom", "", f"{len(entrees)} événements dans le flux ; le plus récent : "
          f"{(re.findall(r'<updated>([^<]+)</updated>', D.get('atom') or '') or ['?'])[0]}.", "",
          "## À faire par la direction", "",
          "Lire les énoncés hors série et les notes des directions ; pour chaque méthode ou résultat nouveau, une fiche "
          "datée avec « Questions et réponses », reliée au carnet. Les séries se résument en une ligne par gabarit. "
          "Les ruptures de comptage s'interprètent avant toute comparaison d'un jour à l'autre."]
    return "\n".join(L) + "\n", nb_notes


# ---------------------------------------------------------------- programme

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sans-reseau", action="store_true", help="relire le dossier brut du jour au lieu du réseau")
    ap.add_argument("--depuis", help="date de départ ISO (par défaut : dernier relevé, sinon %s)" % DEPART_DEFAUT)
    ap.add_argument("--jour", help="date du relevé (par défaut : aujourd'hui, en UTC)")
    ap.add_argument("--preuves", default="", help="identifiants og-… dont garder la fiche et la source Lean")
    ap.add_argument("--unites-max", type=int, default=30, help="réfutations et conjectures lues en détail")
    a = ap.parse_args()
    jour = a.jour or datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    SORTIE.mkdir(parents=True, exist_ok=True)
    etat = json.loads(ETAT.read_text()) if ETAT.exists() else {}
    base = etat if etat.get("date") != jour else etat.get("etat_precedent", {})   # même jour : on repart de la veille
    depuis = a.depuis or base.get("depuis_prochain") or DEPART_DEFAUT
    brut = Brut(jour, a.sans_reseau)
    preuves = [p.strip() for p in a.preuves.split(",") if p.strip()]
    if a.sans_reseau:
        preuves = sorted({n.split("/")[1].rsplit(".", 1)[0] for n in brut.manifeste if n.startswith("preuves/")})
    D = collecter(brut, preuves)
    if not D.get("head") or not D.get("live"):
        brut.fermer()
        raise SystemExit("head.json ou live.json illisible : relevé non écrit.")
    lignes = [l for l in lire_effectifs() if l.get("date") != jour]
    precedente = lignes[-1] if lignes else None
    ligne = effectifs(D, jour)
    rupt = ruptures(D, ligne, precedente, etat if etat.get("date") != jour else etat.get("etat_precedent", {}))
    ligne["ruptures"] = " | ".join(court(r, 160) for r in rupt)
    texte, nb_notes = releve(D, brut, jour, depuis, ligne, rupt, a.unites_max)
    brut.fermer()
    fichier = SORTIE / f"{jour}-opengoat.md"
    k = 2
    while fichier.exists():
        fichier = SORTIE / f"{jour}-opengoat-{k}.md"
        k += 1
    fichier.write_text(texte, encoding="utf-8")
    ecrire_effectifs(lignes + [ligne])
    _, cles = signature(D)
    ancien = {kk: etat[kk] for kk in ("date", "cles", "depuis_prochain", "last_checked_at") if kk in etat}
    etat_nouveau = {"date": jour, "cles": cles, "depuis_prochain": (D["head"] or {}).get("generated_at") or depuis,
                    "last_checked_at": ((D["head"] or {}).get("counters") or {}).get("last_checked_at"),
                    "dernier_releve": str(fichier.relative_to(RACINE)),
                    "etat_precedent": ancien if etat.get("date") != jour else etat.get("etat_precedent", {})}
    ETAT.write_text(json.dumps(etat_nouveau, ensure_ascii=False, indent=1) + "\n")
    print(f"Relevé écrit : {fichier.relative_to(RACINE)} ; {len(brut.manifeste)} ressources ; "
          f"{nb_notes} notes des directions ; {len(rupt)} ruptures signalées.")


if __name__ == "__main__":
    main()
