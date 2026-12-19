#!/bin/sh
# CYC-0096, explorateur B : rejouer tous les calculs (Python 3 standard et cc, aucun paquet).
# Usage : sh rejouer.sh [--long]     (--long ajoute le préfiltre et le classement sur F_4, ~10 min)
set -e
cd "$(dirname "$0")"
mkdir -p bin sorties journaux
# 1. degré exact, certificat et témoin dual, pour chaque témoin et chaque corps
for T in I3 W Wc S U3 W4; do
  for K in 2 3 5 7 1000003 Q; do
    python3 -B run.py $T $K > journaux/${T}_${K}.txt
  done
done
# 2. témoin dual universel T/2 (car != 2) et critère linéaire du degré 2d
: > journaux/dual_universel.txt
for T in I3 W Wc S U3 W4; do
  for K in Q 3 5 7 1000003 2; do
    python3 -B dual_universel.py $T $K >> journaux/dual_universel.txt
  done
done
for K in 2 3; do for dims in 3x3 2x2x2 2x2x3 2x3x3; do
  python3 -B dual_universel.py --aleatoire $K $dims 150 7
done; done > journaux/critere_aleatoire.txt
# 3. certificats transportés par regroupement (S et U3 depuis I3, W4 et Wc depuis W)
for c in S_depuis_I3 U3_depuis_I3 W4_depuis_W Wc_depuis_W; do
  for K in Q 2 3 1000003; do python3 -B restriction.py $c $K; done
done > journaux/restriction.txt
# 4. contrôle : graduation par blocs seule
for T in W S U3 W4; do for K in 2 3; do
  python3 -B run.py $T $K 4 --blocs | grep -E "P_|RESULTAT" | sed "s/^/[blocs $T $K] /"
done; done > journaux/controle_blocs.txt
# 5. L3 : énumération exhaustive au format 2x2x2x2 sur F_2 et F_3
cc -O2 -o bin/aplat2 aplat2.c
./bin/aplat2 2 > sorties/aplat2_q2.txt 2> journaux/aplat2_q2.txt
./bin/aplat2 3 > sorties/aplat2_q3.txt 2> journaux/aplat2_q3.txt
python3 -B l3_classe.py 2 sorties/aplat2_q2.txt --tous > journaux/l3_q2.txt
python3 -B l3_classe.py 3 sorties/aplat2_q3.txt > journaux/l3_q3.txt
# 6. question 4 (facultative) : I4, trois termes
for K in 2 3 5 7 1000003 Q; do python3 -B run.py I4 $K 5 --r=3 > journaux/I4_${K}_r3.txt; done
for K in 5 7 Q; do python3 -B dual_universel.py I4 $K --r=3; done > journaux/dual_universel_r3.txt
if [ "$1" = "--long" ]; then
  cc -O2 -o bin/aplat2_f4 aplat2_f4.c
  ./bin/aplat2_f4 > sorties/aplat2_q4.txt 2> journaux/aplat2_q4.txt
  python3 -B l3_classe.py 4 sorties/aplat2_q4.txt > journaux/l3_q4.txt
fi
grep -h RESULTAT journaux/*.txt
