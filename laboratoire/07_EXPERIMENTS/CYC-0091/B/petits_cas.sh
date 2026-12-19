#!/bin/sh
# CYC-0091, explorateur B : tableau des petits cas (question 4). Plafond par cas : $1 secondes (défaut 60).
# Chaque ligne : k r p puis le verdict final du solveur.
PL=${1:-60}
for p in 3 5 7 1000003; do
 for kr in "1 1" "2 1" "3 1" "4 1" "5 1" "1 2" "2 2" "3 2" "4 2" "1 3" "2 3" "3 3" "1 4" "2 4"; do
  set -- $kr
  out=$(timeout $((PL+30)) ./ns_orbites $1 $2 $p 6 premier $PL 2>&1)
  ver=$(echo "$out" | grep -E "RÉSULTAT|PLAFOND" | tr '\n' ' ')
  last=$(echo "$out" | grep "^d=" | tail -1 | sed 's/.*\[\(.*\)\]/\1/')
  echo "G_{$1,$2} p=$p : $ver [$last]"
 done
done
