#!/bin/sh
# CYC-0091, explorateur B : lot de calculs au degré 6 (plafond 900 s chacun).
cd "$(dirname "$0")"
for a in "4 3 5" "4 3 7" "3 4 1000003" "2 5 1000003" "2 6 1000003"; do
  set -- $a
  /usr/bin/time -p ./ns_orbites $1 $2 $3 6 premier 900 > sorties/G$1$2_d6_p$3.txt 2>&1
  echo "G_{$1,$2} p=$3 :" $(grep -E "RÉSULTAT|PLAFOND|^real" sorties/G$1$2_d6_p$3.txt | tr '\n' ' ')
done
