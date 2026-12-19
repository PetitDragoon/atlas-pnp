"""Serveur local de l'atelier : sert la page (app/) et répond à la recherche par le sens.
GET /api/sens?q=… -> les notes les plus proches de la question, par plongement bge-m3 (Ollama local).
N'écoute que sur 127.0.0.1 ; ne lit que donnees/ et app/ ; n'écrit rien.

.venv/bin/python -I pipeline/serveur.py [port]
"""
import http.server, json, os, sys, urllib.parse, urllib.request
from pathlib import Path
from threading import Lock
import numpy as np

ICI = os.path.dirname(os.path.abspath(__file__)); ATELIER = os.path.dirname(ICI); D = os.path.join(ATELIER, "donnees")
sys.path.insert(0, ICI); import reglages  # module voisin (python -I n'ajoute pas le dossier du script)
R = reglages.lire()
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else R["port"]
assert urllib.parse.urlparse(R["hote"]).hostname in ("127.0.0.1", "localhost"), "Ollama doit être local"
CARTE = Path(ATELIER, "app", "data.js")
VECTEURS = Path(D, "vecteurs.npy")
MANIFESTE = Path(D, "vecteurs_notes.json")
_verrou = Lock()
_cache = None


class CarteIndisponible(Exception):
    pass


def signature(chemin):
    stat = chemin.stat()
    return stat.st_ino, stat.st_size, stat.st_mtime_ns


def vecteurs_publies():
    global _cache
    with _verrou:
        try:
            carte = signature(CARTE)
            if _cache is not None and _cache[0] == carte:
                return _cache[1]

            # plonger écrit la matrice puis son manifeste ; assembler publie la carte en dernier.
            matrice, manifeste = signature(VECTEURS), signature(MANIFESTE)
            if matrice[2] > manifeste[2]:
                raise CarteIndisponible
            texte = CARTE.read_text(encoding="utf-8").strip()
            ordre_carte = [note["r"] for note in json.loads(
                texte.removeprefix("window.ATELIER = ").removesuffix(";")
            )["notes"]]
            with MANIFESTE.open(encoding="utf-8") as fichier:
                index = json.load(fichier)
            if index["notes"] != ordre_carte or index["modele"] != R["modele"]:
                raise CarteIndisponible
            vecteurs = np.load(VECTEURS, allow_pickle=False).astype(np.float32, copy=False)
            if vecteurs.ndim != 2 or len(vecteurs) != len(ordre_carte):
                raise CarteIndisponible
            if (matrice, manifeste, carte) != tuple(signature(p) for p in (VECTEURS, MANIFESTE, CARTE)):
                raise CarteIndisponible
        except (OSError, ValueError, KeyError, TypeError, EOFError) as erreur:
            raise CarteIndisponible from erreur
        _cache = (carte, vecteurs)
        return vecteurs


def plonger(texte):
    req = urllib.request.Request(R["hote"] + "/api/embed", data=json.dumps({"model": R["modele"], "input": [texte]}).encode(),
                                 headers={"Content-Type": "application/json"})
    v = np.asarray(json.load(urllib.request.urlopen(req, timeout=60))["embeddings"][0], np.float32)
    return v / np.linalg.norm(v)


class Gestion(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=os.path.join(ATELIER, "app"), **k)

    def log_message(self, *a):  # silencieux, sauf erreurs
        pass

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path != "/api/sens":
            return super().do_GET()
        q = urllib.parse.parse_qs(u.query).get("q", [""])[0].strip()[:500]
        try:
            vecteurs = vecteurs_publies()
            s = vecteurs @ plonger(q) if q else np.zeros(len(vecteurs))
            idx = np.argsort(-s)[:12]
            if vecteurs is not vecteurs_publies():
                raise CarteIndisponible
            corps, code = {"q": q, "resultats": [[int(i), round(float(s[i]), 3)] for i in idx]}, 200
        except CarteIndisponible:
            corps, code = {"erreur": "La carte et son index sont en cours de synchronisation. Recharge la page puis réessaie."}, 503
        except Exception as e:  # Ollama arrêté, modèle absent…
            corps, code = {"erreur": f"Ollama ne répond pas ({e.__class__.__name__}). Lance Ollama puis réessaie."}, 503
        b = json.dumps(corps, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)


if __name__ == "__main__":
    print(f"Atelier : http://127.0.0.1:{PORT}/  (Ctrl-C pour arrêter)", flush=True)
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Gestion).serve_forever()
