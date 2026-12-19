#!/bin/bash
# usage: RUNDIR=dir batch2.sh n1 n2 ...  (liste explicite d'arites)
for n in "$@"; do echo "== n=$n"; ./run_n2.sh $n 2>&1 | grep -E "OK|ERREUR|SATIS|Error|Traceback|labo"; done
