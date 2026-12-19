#!/bin/sh
# CYC-0096 · expérience : rejeu complet.
# Depuis laboratoire/07_EXPERIMENTS/CYC-0096/experience/ :  sh rejouer.sh  [--long]
#   --long ajoute le lemme de contraction au format 2^4 sur F5 (≈ 2 min, ≈ 1 Go de mémoire).
# Non inclus : le certificat de degré 10 de I5 à quatre termes sur F5 et F7 (système de 871 610 colonnes),
#   arrêté sans résultat après 39 et 35 min ; commande : python3 -B temoins.py I5 5 4 4.
set -e
cd "$(dirname "$0")"
mkdir -p bin journaux sorties/aleatoire
cc -O2 -o bin/verif_dual verif_dual.c
cc -O2 -o bin/contraction contraction.c
rm -f journaux/temoins.jsonl

echo "== volet 1 : témoins"
for n in I3 W Wc S U3 W4 W5; do
  for c in Q 2 3 5 7 1000003; do
    python3 -B temoins.py $n $c | tail -1 | cut -c1-160
  done
done

echo "== volet 1 bis : contrôles des vérificateurs et témoin moitié-moitié"
python3 -B controles.py | tee journaux/controles.txt

echo "== volet 2 : tenseurs aléatoires (graines 20261211 et 7)"
python3 -B controle_rang.py | tee journaux/controle_rang.txt
python3 -B aleatoire.py 20261211 5 2 | tail -1
python3 -B aleatoire.py 7 25 10 | tail -1

echo "== volet 3 : lemme de contraction"
./bin/contraction 2 4 | tee journaux/contraction_2_4.txt
./bin/contraction 3 4 | tee journaux/contraction_3_4.txt
./bin/contraction 2 5 | tee journaux/contraction_2_5.txt

echo "== volet 4 : r termes"
for c in Q 2 3 5 7 1000003; do python3 -B temoins.py I4 $c 3 3 | tail -1 | cut -c1-160; done
for c in 2 3; do python3 -B temoins.py I5 $c 4 4 | tail -1 | cut -c1-160; done
rm -f journaux/minorants.jsonl
for c in 5 7; do python3 -B minorant.py I5 $c 4 3 | cut -c1-200; done

if [ "$1" = "--long" ]; then
  ./bin/contraction 5 4 | tee journaux/contraction_5_4.txt
fi
