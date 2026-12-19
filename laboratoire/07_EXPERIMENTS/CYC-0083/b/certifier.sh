#!/bin/zsh
# Usage : zsh certifier.sh n   (dans le dossier b/ de 07_EXPERIMENTS/CYC-0083, après construire.sh)
set -e
n=$1
d=cert/n$n; mkdir -p $d
t0=$(date +%s)
./plages $n 5 $d/famille.cnf $d/famille.mat
cadical -q --lrat --no-binary $d/famille.cnf $d/famille.lrat > $d/cadical_famille.out || true
head -1 $d/cadical_famille.out
python3 -B noyau.py $d/famille.cnf $d/famille.lrat $d/famille.mat $d/noyau
cp $d/famille.cnf.var $d/noyau.var
cadical -q --lrat --no-binary $d/noyau.cnf $d/noyau.lrat > $d/cadical_noyau.out || true
head -1 $d/cadical_noyau.out
./verif_y $d/noyau.cnf $d/noyau.lrat
./verif_x $d/noyau.cnf $d/noyau.lrat
python3 -B lrat_c71.py $d/noyau.cnf $d/noyau.lrat
kissat -q $d/noyau.cnf | head -1 || true
python3 -B verifier_provenance.py $n $d/noyau.cnf $d/noyau.mat $d/noyau.var
t1=$(date +%s)
echo "temps total : $((t1-t0)) s"
shasum -a 256 $d/noyau.cnf $d/noyau.mat $d/noyau.var $d/noyau.lrat $d/famille.cnf
rm -f $d/famille.lrat $d/famille.mat $d/famille.cnf $d/famille.cnf.var
