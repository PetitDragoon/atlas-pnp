#!/bin/zsh
# Programme Y : chaîne complète du test cyclique du cas nº 16.
# Compile les programmes, décide n = 3 … 23, certifie les absences, vérifie
# les témoins, et dépose les petits fichiers dans certificats/ et temoins/.
# Usage : zsh executer.sh [dossier_de_travail]
set -e
Y=${0:A:h}
W=${1:-${TMPDIR:-/tmp}/c2y}
mkdir -p $W $Y/certificats $Y/temoins
B=$W/bin
mkdir -p $B
c++ -O2 -std=c++17 -o $B/gen_cnf $Y/gen_cnf.cpp
c++ -O2 -std=c++17 -o $B/gen_triangles $Y/gen_triangles.cpp
c++ -O2 -std=c++17 -o $B/verifier_lrat_y $Y/verifier_lrat_y.cpp
cd $W
J=$Y/journal.txt
: > $J
echo "cadical $(cadical --version) ; kissat $(kissat --version)" >> $J

mesure() { python3 -c "import time,subprocess,sys; t=time.time(); r=subprocess.run(sys.argv[1:]); print(f'{time.time()-t:.2f}', file=sys.stderr); sys.exit(r.returncode)" "$@"; }

# 1. formule complète (monolithique) pour n = 3 … 11
for n in 3 5 7 9 11; do
  echo "== n=$n formule complète" >> $J
  { mesure $B/gen_cnf $n full$n.cnf full$n.map ; } >> $J 2>&1
  set +e
  { mesure cadical -q --lrat --no-binary full$n.cnf full$n.lrat -w full$n.sol ; } >> $J 2>&1
  r=$?
  set -e
  if [[ $r == 10 ]]; then
    python3 -B $Y/decoder.py $n full$n.map full$n.sol $Y/temoins/temoin_n$n.txt
    python3 -B $Y/verifier_temoin.py $Y/temoins/temoin_n$n.txt >> $J
    python3 -B $Y/influences.py $Y/temoins/temoin_n$n.txt > $Y/temoins/influences_n$n.txt
    (cd $Y && python3 -B unicite.py $n) >> $J
  else
    $B/verifier_lrat_y full$n.cnf full$n.lrat >> $J
    python3 -B $Y/verifier_lrat_c71.py full$n.cnf full$n.lrat >> $J
    cp full$n.lrat $Y/certificats/complete_n$n.lrat
    # la CNF complète n'est déposée que si elle pèse moins de 50 Mo
    if [[ $(stat -f %z full$n.cnf) -lt 50000000 ]]; then cp full$n.cnf $Y/certificats/complete_n$n.cnf; fi
  fi
  shasum -a 256 full$n.cnf full$n.lrat >> $J
done

# 2. sous-famille des triangles pour n = 9 … 23, certificat réduit au noyau
for n in 9 11 13 15 17 19 21 23; do
  echo "== n=$n famille des triangles" >> $J
  { mesure $B/gen_triangles $n tr$n.cnf tr$n.mat ; } >> $J 2>&1
  set +e
  { mesure cadical -q --lrat --no-binary tr$n.cnf tr$n.lrat ; } >> $J 2>&1
  r=$?
  set -e
  echo "code cadical $r" >> $J
  shasum -a 256 tr$n.cnf tr$n.mat >> $J
  if [[ $r == 20 ]]; then
    python3 -B $Y/extraire_certificat.py tr$n.cnf tr$n.mat tr$n.lrat $Y/certificats/noyau_n$n.cnf $Y/certificats/noyau_n$n.mat >> $J
    cadical -q --lrat --no-binary $Y/certificats/noyau_n$n.cnf $Y/certificats/noyau_n$n.lrat >> $J || true
    $B/verifier_lrat_y $Y/certificats/noyau_n$n.cnf $Y/certificats/noyau_n$n.lrat >> $J
    python3 -B $Y/verifier_lrat_c71.py $Y/certificats/noyau_n$n.cnf $Y/certificats/noyau_n$n.lrat >> $J
    { mesure python3 -B $Y/verifier_clauses.py $n $Y/certificats/noyau_n$n.cnf $Y/certificats/noyau_n$n.mat ; } >> $J 2>&1
  fi
done
echo "fin" >> $J
