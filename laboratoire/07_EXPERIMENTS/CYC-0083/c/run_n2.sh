#!/bin/bash
# usage: run_n.sh n [filt]  -- produit et controle un certificat pour l'arite n
set -e
n=$1; f=${2:-2}; d=${RUNDIR:-runs}; mkdir -p $d
./gen4 $n $f $d/r$n.cnf $d/r$n.wit $d/r$n.var
cadical -q --lrat=true --binary=false $d/r$n.cnf $d/r$n.full.lrat | head -1
./lratcheck $d/r$n.cnf $d/r$n.full.lrat $d/r$n.core
python3 -B extract_core.py $d/r$n.cnf $d/r$n.wit $d/r$n.core $d/c$n.cnf $d/c$n.wit
cadical -q --lrat=true --binary=false $d/c$n.cnf $d/c$n.lrat | head -1
seq 1 $(head -1 $d/c$n.cnf | awk '{print $4}') > $d/c$n.all
./lratcheck $d/c$n.cnf $d/c$n.lrat $d/c$n.core2
python3 -B lab_lrat.py $d/c$n.cnf $d/c$n.lrat
python3 -B witcheck.py $n $d/c$n.cnf $d/c$n.wit $d/r$n.var $d/c$n.all
rm -f $d/r$n.full.lrat $d/r$n.cnf $d/r$n.wit
