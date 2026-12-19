#!/bin/bash
for n in $(seq $1 2 $2); do echo "== n=$n"; ./run_n.sh $n 2>&1 | grep -E "OK|ERREUR|SATIS|Error|Traceback|labo"; done
