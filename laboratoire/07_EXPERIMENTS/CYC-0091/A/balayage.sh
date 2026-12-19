#!/bin/bash
# Balayage des petits cas : degré exact (ou minorant) de d_NS^{F_p}(G_{k,r}).
# Usage : ./balayage.sh p dmax "k,r k,r ..."   (plafond 600 s par cas)
p=$1; dmax=$2; shift 2
for kr in $1; do
  k=${kr%,*}; r=${kr#*,}
  out=sorties/G${k}${r}_p${p}_d${dmax}.txt
  ( time timeout 600 ./ns_groupes $k $r $p $dmax ) > $out 2>&1
  echo "G_{$k,$r} p=$p : $(grep -E '^d=' $out | grep -E 'OUI|non' | tail -1)"
done
