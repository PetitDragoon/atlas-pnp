#!/bin/sh
# Certificats explicites : théorème B (sur F_p) et déterminant (sur Z, donc sur tout corps).
cd "$(dirname "$0")"
for a in "2 2" "2 4" "2 5" "2 6" "3 3" "3 4" "3 6" "5 5" "5 6" "5 7" "5 8" "7 7" "7 8"; do
  set -- $a
  /usr/bin/time python3 -I cert_B.py $1 $2 --sortie sorties/B_p$1_n$2.json && python3 -I verif_cert.py sorties/B_p$1_n$2.json
done
for n in 1 2 3 4 5 6; do
  /usr/bin/time python3 -I cert_B.py 0 $n --determinant --sortie sorties/DET_n$n.json && python3 -I verif_cert.py sorties/DET_n$n.json
done
