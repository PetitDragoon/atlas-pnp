#!/bin/zsh
# Crée l'environnement Python de l'atelier (.venv) et y installe les bibliothèques de requirements.txt.
# À lancer une fois, avec l'accord de l'utilisateur : environ 300 Mo téléchargés depuis PyPI.
set -e
cd "${0:A:h}"
PY=${PYTHON:-python3.11}
command -v $PY >/dev/null || { echo "Python 3.11 introuvable. Installe-le (par exemple : brew install python@3.11) ou donne-le avec PYTHON=…"; exit 1; }
[[ -d .venv ]] && { echo ".venv existe déjà : rien à faire."; exit 0; }
$PY -m venv .venv
.venv/bin/python -m pip install --quiet --upgrade pip
.venv/bin/python -m pip install --quiet -r requirements.txt
echo "Environnement prêt. Lance ensuite : ./lancer.sh --recalculer"
