#!/bin/sh
# CYC-0098 · expérimentateur · rejeu des contrôles.
# Depuis la racine du projet : sh laboratoire/07_EXPERIMENTS/CYC-0098/experience/rejouer.sh [--long]
#   sans option : table n <= 6 (toutes les pièces des trois explorateurs), certificats H de B,
#                 certificats de Lucas régénérés, lemme 2, Jordan, loi F, F_4 / F_9, C3 (≈ 10 min) ;
#   --long      : ajoute les certificats Q de C traduits (n = 6, p = 5 : ≈ 4 min), le contrôle brut
#                 des témoins de D_5(5) (≈ 5 min chacun) et la recherche D_2(7) <= 10 (voir le rapport).
set -e
cd "$(dirname "$0")"
PY="python3 -I"
mkdir -p pieces journaux d27

echo "== compilation"
cc -O2 -o vcert vcert.c
cc -O2 -o brut brut.c
cc -O2 -o jordan jordan.c
cc -O2 -o orbites2 orbites2.c

echo "== 1. table n <= 6 : conversion et contrôle de chaque pièce (journaux/table.jsonl)"
rm -f journaux/table.jsonl
$PY table.py

echo "== 1. certificats H-équivariants de B (5 millions de termes), contrôlés sans le groupe"
for f in H_I7_F3_D10 H_I7_F5_D10 H_I6_F5_D10; do
  gzip -dc ../B/sorties/$f.cert.txt.gz > pieces/B_$f.txt
  ./vcert pieces/B_$f.txt 2
done
echo "   contrôles négatifs (doivent être REJETÉS)"
awk 'NR==1000{$3=($3+1)} {print}' pieces/B_H_I7_F3_D10.txt > pieces/neg_coef.txt; ./vcert pieces/neg_coef.txt 2 || true
awk 'NR==1{$4=8} {print}' pieces/B_H_I7_F3_D10.txt > pieces/neg_deg.txt; ./vcert pieces/neg_deg.txt 2 || true
rm -f pieces/neg_coef.txt pieces/neg_deg.txt
$PY temoin.py pieces/A_p3_n6_D10_temoin.txt --decale 2 || true
$PY conv.py cert-B ../B/sorties/I7_det_D14.cert.json.gz pieces/B_p0_n6_D14_certificat.txt
./vcert pieces/B_p0_n6_D14_certificat.txt 2

echo "== 1. certificats de C dans l'anneau Q, traduits en certificats ordinaires"
for a in "n4_p3_e3 4 3 3" "n5_p2_e4 5 2 4" "n6_p2_e4 6 2 4" "n5_p5_e5 5 5 5"; do
  set -- $a
  $PY qconv.py ../C/certificats/qcert_$1.txt $2 $3 $4 pieces/C_qcert_$1.txt
  ./vcert pieces/C_qcert_$1.txt 2
done

echo "== 2. théorème B (retenue de Lucas) : certificats régénérés par la formule, puis vérifiés"
for pn in "3 3" "3 4" "2 4" "5 5" "3 6" "2 5" "2 6" "5 6" "5 7"; do
  set -- $pn
  $PY lucas.py $1 $2 pieces/lucas_p$1_n$2.txt
  ./vcert pieces/lucas_p$1_n$2.txt 2
done
$PY lemme2.py 3
$PY ../A/kunisky.py 0 6 6 12 --sortie pieces/A_K_p0_q6_n6_D12.json
$PY conv.py tem-A pieces/A_K_p0_q6_n6_D12.json pieces/A_p0_n6_D14_temoin.txt
$PY temoin.py pieces/A_p0_n6_D14_temoin.txt
for f in Q4_p2_n4_N8_temoin6 Q4_p3_n5_N10_temoin6; do
  $PY conv.py tem-A ../A/sorties/$f.json pieces/A_$f.txt; $PY temoin.py pieces/A_$f.txt
done
for f in Q4_p2_n4_N8_cert8 Q4_p3_n5_N10_cert8; do
  $PY conv.py cert-A ../A/sorties/$f.json pieces/A_$f.txt; ./vcert pieces/A_$f.txt
done

echo "== 3. borne par blocs contre la plus grande part de Jordan ; loi F contre les bornes"
./jordan 20
$PY loiF.py 100 > journaux/loiF_100.json

echo "== 5. contrôles hors générateur : F_4, F_9 avec A aléatoire ; C3 (N > n + 1)"
for a in "2 2 3 2" "2 2 3 4" "3 2 3 4" "3 2 3 6" "4 2 3 2" "4 2 3 4" "9 2 3 4" "9 2 3 6"; do
  $PY ns_q.py $a --A aleatoire 1
done
for a in "4 3 4 4" "4 3 4 6" "9 3 4 4" "9 3 4 6"; do $PY ns_q.py $a --A aleatoire 7; done
for a in "9 4 5 4" "9 4 5 6" "5 3 4 6" "5 3 4 8" "4 4 5 6"; do $PY ns_q.py $a --A aleatoire 11; done
for a in "3 3 5 4" "3 3 6 4" "3 3 5 6" "3 4 6 4"; do $PY ns_q.py $a; done
for N in 5 6 7 8; do ./orbites2 3 2 d27/q3_n3_N$N.txt N:$N E:0,2,3,1 I:1,2,0 || true; done
for N in 6 7 8; do ./orbites2 4 3 d27/q3_n4_N$N.txt N:$N E:0,2,3,1 I:1,2,0,3 || true; done
for N in 7 8; do ./orbites2 5 3 d27/q3_n5_N$N.txt N:$N E:0,2,3,4,5,1 I:1,2,3,4,0 || true; done

echo "== 4. taille de la formulation homogène pour n = 7 (e = 5)"
$PY compte.py 7 8 5
echo "== 4. validation du solveur réduit sur les valeurs connues de F_2"
./orbites2 3 3 d27/t_n3_e3.txt E:0,2,3,1 I:1,2,0
$PY conv.py cert-C d27/t_n3_e3.txt 3 2 3 d27/t_n3_e3.std; ./vcert d27/t_n3_e3.std
./orbites2 3 2 d27/t_n3_e2.txt E:0,2,3,1 I:1,2,0 || true
./orbites2 4 4 d27/t_n4_e4.txt E:0,2,3,1,4 I:1,2,0,3
$PY conv.py cert-C d27/t_n4_e4.txt 4 2 4 d27/t_n4_e4.std; ./vcert d27/t_n4_e4.std
./orbites2 4 3 d27/t_n4_e3.txt E:0,2,3,1,4 I:1,2,0,3 || true
./orbites2 5 4 d27/t_n5_e4.txt E:0,2,3,4,5,1 I:1,2,3,4,0
$PY conv.py cert-C d27/t_n5_e4.txt 5 2 4 d27/t_n5_e4.std; ./vcert d27/t_n5_e4.std
./orbites2 5 3 d27/t_n5_e3.txt E:0,2,3,4,5,1 I:1,2,3,4,0 || true
./orbites2 6 4 d27/t_n6_e4.txt E:0,2,3,4,5,1,6 I:1,2,3,4,0,5
$PY conv.py cert-C d27/t_n6_e4.txt 6 2 4 d27/t_n6_e4.std; ./vcert d27/t_n6_e4.std
./orbites2 6 3 d27/t_n6_e3.txt E:0,2,3,4,5,1,6 I:1,2,3,4,0,5 || true
./orbites2 7 4 d27/t_n7_e4.txt E:0,2,3,4,5,6,7,1 E:0,1,3,5,7,2,4,6 I:1,2,3,4,5,6,0 I:0,2,4,6,1,3,5 || true

if [ "$1" = "--long" ]; then
  echo "== long : certificat Q de C pour D_5(6)"
  $PY qconv.py ../C/certificats/qcert_n6_p5_e5.txt 6 5 5 pieces/C_qcert_n6_p5_e5.txt
  ./vcert pieces/C_qcert_n6_p5_e5.txt 4
  echo "== long : contrôle brut des témoins de D_5(5) au degré 8 (tous les monômes de degré <= 6)"
  for f in A_p5_n5_D10_temoin B_p5_n5_D10_temoin C_p5_n5_D10_temoin; do ./brut pieces/$f.txt; done
  echo "== long : D_2(7) <= 10 ? recherche réduite par F21 × F21 (ordre 441), puis vérification sans le groupe"
  ./orbites2 7 5 d27/cert_n7_e5_etendu.txt E:0,2,3,4,5,6,7,1 E:0,1,3,5,7,2,4,6 I:1,2,3,4,5,6,0 I:0,2,4,6,1,3,5 \
    && $PY conv.py cert-C d27/cert_n7_e5_etendu.txt 7 2 5 d27/cert_n7_e5.std \
    && ./vcert d27/cert_n7_e5.std 8
fi
echo "== fin"
