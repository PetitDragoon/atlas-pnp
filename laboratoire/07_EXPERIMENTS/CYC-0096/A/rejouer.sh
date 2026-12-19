#!/bin/sh
# Rejoue tous les contrôles de l'explorateur A (CYC-0096). Python 3 standard et cc, aucun paquet.
# Usage : sh rejouer.sh [--long]   (--long ajoute le parcours exhaustif q=2, d=5, plusieurs minutes)
set -e
cd "$(dirname "$0")"
time python3 -B certificat_W9.py
time python3 -B temoin_L.py
python3 -B temoin_L.py --negatif I3 W
time python3 -B certificats_3d.py
time python3 -B car2.py
python3 -B affiche_car2.py
time python3 -B q4_degre_2d.py 2 3
cc -O2 -o lemme_cas_B lemme_cas_B.c
time ./lemme_cas_B 2 3
time ./lemme_cas_B 2 4
time ./lemme_cas_B 3 4
if [ "$1" = "--long" ]; then time ./lemme_cas_B 2 5; fi
