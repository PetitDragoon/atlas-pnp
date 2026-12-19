#!/bin/sh
# scanphp.sh n p emax : plus petit e avec r_1^e dans l'ideal (systeme des pigeons)
n=$1; p=$2; emax=$3; m=$((n+1)); e=1
while [ $e -le $emax ]; do
  out=$(./php $n $m $p $e 2>/dev/null)
  case "$out" in *OUI*) echo "PHP n=$n p=$p e_PHP=$e"; exit 0;; esac
  e=$((e+1))
done
echo "PHP n=$n p=$p e_PHP>$emax"
