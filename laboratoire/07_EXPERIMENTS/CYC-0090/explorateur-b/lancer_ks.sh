#!/bin/sh
# Rang <= 3 ? pour K (x) C_2, un representant par classe de Clifford des K
# (voir classes_k.out).  Chaque execution est bornee a 20 minutes.
cd "$(dirname "$0")"
for J in 4 6 20 21 22 26 33 35 36 40 42 52 56 57; do
  timeout 1200 python3 -B rang4.py ks:$J > rang4_ks$J.out 2>&1
done
