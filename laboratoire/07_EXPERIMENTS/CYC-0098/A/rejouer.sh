#!/bin/sh
# CYC-0098 · explorateur A : rejeu des pièces de la table (hors calculs longs).
# Depuis n'importe où : sh laboratoire/07_EXPERIMENTS/CYC-0098/A/rejouer.sh [--long]
set -e
cd "$(dirname "$0")"
mkdir -p sorties journaux
cc -O2 -o brute brute.c

echo "== 1. Seuils du d-calcul (théorème B : seuil = tête de N en base p)"
for p in 2 3 5 7; do for n in 1 2 3 4 5 6 7 8 9; do python3 -I dcalc.py $p $n; done; done

echo "== 2. Calculs symétriques plus fins (compatibles quand p | N)"
for a in "2 3" "3 5"; do set -- $a; python3 -I qcalc.py $1 $2; python3 -I wcalc.py $1 $2 | tail -1; done

echo "== 3. Certificats explicites (théorème B sur F_p ; déterminant sur Z)"
for a in "2 2" "2 4" "2 5" "2 6" "3 3" "3 4" "5 5" "5 6"; do
  set -- $a
  python3 -I cert_B.py $1 $2 --sortie sorties/B_p$1_n$2.json > /dev/null
  python3 -I verif_cert.py sorties/B_p$1_n$2.json
done
for n in 1 2 3 4 5; do
  python3 -I cert_B.py 0 $n --determinant --sortie sorties/DET_n$n.json > /dev/null
  python3 -I verif_cert.py sorties/DET_n$n.json
done

echo "== 4. Recherche directe (graduation double) : D_2(3) et D_3(5)"
python3 -I ns_xy.py 2 3 4 6 --sortie sorties/D2_n3_cert6.json
python3 -I verif_cert.py sorties/D2_n3_cert6.json
python3 -I ns_xy.py 2 3 4 4 --dual --sortie sorties/D2_n3_temoin4.json
python3 -I ns_xy.py 2 4 5 6 --dual --sortie sorties/D2_n4_temoin6.json
python3 -I ns_xy.py 3 5 6 6 --dual --sortie sorties/D3_n5_temoin6.json
if [ "$1" = "--long" ]; then
  python3 -I ns_xy.py 3 5 6 8 --sortie sorties/D3_n5_cert8.json   # environ 160 s
  python3 -I verif_cert.py sorties/D3_n5_cert8.json
  python3 -I ns_xy.py 3 6 7 8 --dual --sortie sorties/D3_n6_temoin8.json   # environ 12 min, 1 Go
  python3 -I verif_dual.py sorties/D3_n6_temoin8.json
fi

echo "== 5. Témoins de Kunisky-Yu (forme L_q entière), relevés par la substitution de monotonicité"
for a in "0 1 1 2" "0 2 2 4" "0 3 3 6" "0 4 4 8" \
         "2 1 1 2" "2 1 2 2" \
         "3 2 2 4" "3 2 3 4" "3 2 4 4" \
         "5 2 2 4" "5 3 3 6" "5 4 4 8" "5 4 5 8" "5 4 6 8" \
         "7 2 2 4" "7 3 3 6" "7 4 4 8" "7 5 5 10" "7 6 6 12"; do
  set -- $a
  python3 -I kunisky.py $1 $2 $3 $4 --sortie sorties/K_p$1_q$2_n$3_D$4.json > /dev/null
  python3 -I verif_dual.py sorties/K_p$1_q$2_n$3_D$4.json
done

echo "== 6. Témoins calculés, relevés, et contrôle brut sur tous les monômes"
python3 -I relever.py sorties/D2_n4_temoin6.json 1 sorties/D2_n5_temoin6.json
python3 -I relever.py sorties/D2_n4_temoin6.json 2 sorties/D2_n6_temoin6.json
python3 -I relever.py sorties/D3_n5_temoin6.json 1 sorties/D3_n6_temoin6.json
for f in D2_n3_temoin4 D2_n4_temoin6 D2_n5_temoin6 D2_n6_temoin6 D3_n5_temoin6 D3_n6_temoin6; do
  python3 -I verif_dual.py sorties/$f.json
done
for f in D2_n3_temoin4 D2_n4_temoin6 D3_n5_temoin6; do
  python3 -I brute_entree.py sorties/$f.json | ./brute
done
echo "   contrôle négatif (une valeur faussée) : doit échouer"
python3 -I brute_entree.py sorties/D3_n5_temoin6.json --fausser | ./brute || true

echo "== 7. Question 4 : XY = I_{2n}"
python3 -I ns_xy.py 2 4 8 6 --dual --sortie sorties/Q4_p2_n4_N8_temoin6.json
python3 -I verif_dual.py sorties/Q4_p2_n4_N8_temoin6.json
python3 -I transporter.py sorties/B_p2_n4.json 8 sorties/Q4_p2_n4_N8_cert8.json
python3 -I verif_cert.py sorties/Q4_p2_n4_N8_cert8.json
if [ "$1" = "--long" ]; then
  python3 -I ns_xy.py 3 5 10 6 --dual --sortie sorties/Q4_p3_n5_N10_temoin6.json
  python3 -I verif_dual.py sorties/Q4_p3_n5_N10_temoin6.json
  python3 -I transporter.py sorties/D3_n5_cert8.json 10 sorties/Q4_p3_n5_N10_cert8.json
  python3 -I verif_cert.py sorties/Q4_p3_n5_N10_cert8.json
fi
if [ "$1" = "--long" ]; then
  echo "== 8. Pièces volumineuses, régénérées et non conservées (100 à 130 Mo, 24 Mo)"
  python3 -I cert_B.py 3 6 --sortie sorties/B_p3_n6.json > /dev/null   # environ 100 s : D_3(6) <= 12
  python3 -I verif_cert.py sorties/B_p3_n6.json
  python3 -I cert_B.py 5 7 --sortie sorties/B_p5_n7.json > /dev/null   # environ 160 s : D_5(7) <= 10
  python3 -I verif_cert.py sorties/B_p5_n7.json
  python3 -I kunisky.py 0 6 6 12 --sortie sorties/K_p0_q6_n6_D12.json > /dev/null
  python3 -I verif_dual.py sorties/K_p0_q6_n6_D12.json                  # environ 50 s
  for a in "5 4 7 8" "5 4 8 8" "0 5 5 10"; do
    set -- $a
    python3 -I kunisky.py $1 $2 $3 $4 --sortie sorties/K_p$1_q$2_n$3_D$4.json > /dev/null
    python3 -I verif_dual.py sorties/K_p$1_q$2_n$3_D$4.json
  done
fi
echo "== fin"
