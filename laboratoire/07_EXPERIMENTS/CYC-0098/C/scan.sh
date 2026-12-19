#!/bin/sh
# scan.sh n m p emax : plus petit e avec Z11^e dans J
n=$1; m=$2; p=$3; emax=$4
e=1
while [ $e -le $emax ]; do
  out=$(./nsdeg $n $m $p $e 2>/dev/null)
  case "$out" in *OUI*) echo "n=$n m=$m p=$p e=$e"; exit 0;; esac
  e=$((e+1))
done
echo "n=$n m=$m p=$p e>$emax"
