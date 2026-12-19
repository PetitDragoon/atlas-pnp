#!/bin/sh
# Pour chaque couple, plus petit seuil t (pair : le dual est 4-régulier, |E(S)| est pair) atteint ; d = 4 + W.
for kr in "$@"; do
  set -- $kr
  t=0
  while :; do
    out=$(./ts_audit $1 $2 $t)
    case "$out" in *"non atteint"*) t=$((t+2));; *atteint*) echo "$out" ; echo "  => W = $t, d_NS(Ts2(G*_{$1,$2})) = $((t+4))"; break;; *) echo "$out"; break;; esac
  done
done
