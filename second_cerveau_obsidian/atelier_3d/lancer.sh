#!/bin/zsh
# Atelier 3D du second cerveau — une seule commande : ./lancer.sh
#   ./lancer.sh               ouvre l'atelier (port réglé dans atelier.json, 8770 par défaut)
#   ./lancer.sh --recalculer  relit le coffre, recalcule ce qui a changé (cache), puis ouvre l'atelier
set -e
cd "${0:A:h}"
PY=.venv/bin/python
[[ -x $PY ]] || { echo "Environnement absent : lance d'abord ./installer.sh (une fois, avec ton accord)."; exit 1; }
if [[ "$1" == "--recalculer" || ! -f app/data.js ]]; then
  $PY -I pipeline/corpus.py
  $PY -I pipeline/plonger.py
  $PY -I pipeline/analyser.py
  $PY -I pipeline/assembler.py
  $PY -I pipeline/a_relire.py
fi
PORT=${PORT:-$($PY -I -c "import sys; sys.path.insert(0, 'pipeline'); import reglages; print(reglages.lire()['port'])")}
# déjà lancé (autre fenêtre) : on ouvre seulement la page
if lsof -nP -iTCP:$PORT -sTCP:LISTEN >/dev/null 2>&1; then open "http://127.0.0.1:$PORT/"; echo "L'atelier tourne déjà : page ouverte."; exit 0; fi
# la recherche par le sens a besoin d'Ollama : on le démarre s'il dort
if ! curl -s -m 2 http://127.0.0.1:11434/api/version >/dev/null; then
  if [[ -d /Applications/Ollama.app ]]; then open -g -a Ollama; else (ollama serve >/dev/null 2>&1 &); fi
  for i in {1..20}; do curl -s -m 1 http://127.0.0.1:11434/api/version >/dev/null && break; sleep 0.5; done
fi
( sleep 1; open "http://127.0.0.1:$PORT/" ) &
exec $PY -I pipeline/serveur.py "$PORT"
