#!/bin/sh
# CYC-0098 · B · rejeu de la table. Depuis ce dossier : sh rejouer.sh [--long]
# Python standard (python3 -I), cc -O2 ; aucun paquet ; aucun accès réseau.
set -e
LONG="$1"   # mémorisé : les « set -- » plus bas écrasent $1
cd "$(dirname "$0")"
mkdir -p bin sorties temoins colonnes journaux
cc -O2 -o bin/dual dual.c
cc -O2 -o bin/elim elim.c
cc -O2 -o bin/temoin_H temoin_H.c
cc -O2 -o bin/certificat_H certificat_H.c
cc -O2 -o bin/verif_cert verif_cert.c

echo "== L1 : certificats déterminantiels entiers (degré 2(n+1)), n = 1..5"
for n in 1 2 3 4 5; do
  python3 -I certificats.py det $n
  python3 -I verifier.py sorties/I$((n+1))_det_D$((2*n+2)).cert.json | tail -1
done

echo "== L2 : témoin multilinéaire (p > n ou Q), contrôle exhaustif"
for a in "2 0" "2 3" "3 0" "3 5" "3 7" "4 0" "4 5" "4 7" "5 0" "5 7" "6 0" "6 7"; do
  set -- $a
  python3 -I temoin_multilineaire.py $1 $2 temoins/multi_n$1_p$2.txt > /dev/null
  ./bin/dual temoins/multi_n$1_p$2.txt support | head -1
done
for a in "2 0" "2 3" "3 0" "3 5" "3 7" "4 0" "4 5" "4 7"; do
  set -- $a; ./bin/dual temoins/multi_n$1_p$2.txt brut | head -1
done

echo "== L3 : certificats de Cayley-Hamilton (p | n, degré 2n)"
for a in "2 2" "3 3" "4 2" "5 5"; do
  set -- $a
  python3 -I certificats.py ch $1 $2
  python3 -I verifier.py sorties/I$(($1+1))_ch_F$2_D$((2*$1)).cert.json | tail -1
done
# (n = 5, p = 5 : 1,42 million de termes, 54 s + 20 s ; le dépôt garde la version .gz)

echo "== L4 : cases p <= n, certificat au degré D et témoin au degré D - 2"
# n p D
for a in "2 2 4" "3 2 6" "3 3 6" "4 2 8" "4 3 6" "5 2 8" "5 3 8"; do
  set -- $a
  python3 -I ns.py $1 $2 $3 | tail -1
  python3 -I verifier.py sorties/I$(($1+1))_F$2_D$3.cert.json | tail -1
  python3 -I ns.py $1 $2 $(($3-2)) | tail -1
  python3 -I vers_texte.py sorties/I$(($1+1))_F$2_D$(($3-2)).dual.json temoins/I$(($1+1))_F$2_D$(($3-2)).txt > /dev/null
  ./bin/dual temoins/I$(($1+1))_F$2_D$(($3-2)).txt brut | head -1
done
echo "-- n = 5 sur F5 : témoin au degré 8 (solveur C), certificat de Cayley-Hamilton au degré 10 (ci-dessus)"
python3 -I colonnes.py 5 5 8 colonnes/n5_D8_p5.txt
./bin/elim colonnes/n5_D8_p5.txt temoins/I6_F5_D8.txt
./bin/dual temoins/I6_F5_D8.txt support | head -1
echo "-- n = 6 : F2 certificat au degré 8 ; F3 et F5 témoins au degré 8"
python3 -I colonnes.py 6 2 8 colonnes/n6_D8_p2.txt
./bin/elim colonnes/n6_D8_p2.txt sorties/elim_I7_F2_D8.txt
python3 -I depuis_elim.py sorties/elim_I7_F2_D8.txt sorties/I7_F2_D8.cert.json
python3 -I verifier.py sorties/I7_F2_D8.cert.json | tail -1
python3 -I colonnes.py 6 2 6 colonnes/n6_D6.txt
./bin/elim colonnes/n6_D6.txt temoins/I7_F2_D6.txt
./bin/dual temoins/I7_F2_D6.txt support | head -1
for p in 3 5; do
  sed "1s/^\([0-9]*\) \([0-9]*\) [0-9]* /\1 \2 $p /" colonnes/n6_D8_p2.txt > colonnes/n6_D8_p$p.txt
  ./bin/elim colonnes/n6_D8_p$p.txt temoins/I7_F${p}_D8.txt
  ./bin/dual temoins/I7_F${p}_D8.txt support | head -1
done

echo "== L7 : XY = I_{2n} (n = 2, 3)"
for a in "2 2 4 4" "2 3 6 4" "2 5 6 4" "2 0 6 4" "3 2 6 6" "3 3 6 6" "3 5 8 6"; do
  set -- $a
  python3 -I ns.py $1 $2 $3 $4 | tail -1
  python3 -I ns.py $1 $2 $(($3-2)) $4 | tail -1
done

echo "== L0 : certificat H-équivariant explicite, contrôle de la chaîne (n = 4, F3, degré 6)"
./bin/certificat_H 4 3 6 sorties/H_n4_p3_D6.lam | tail -1
python3 -I etendre_H.py sorties/H_n4_p3_D6.lam sorties/H_I5_F3_D6.cert.txt texte
./bin/verif_cert sorties/H_I5_F3_D6.cert.txt | tail -1

if [ "$LONG" = "--long" ]; then
  echo "== long : n = 6, degré 10, témoins H-invariants (|H| = 112) sur F3 et F5"
  ./bin/temoin_H 6 3 10 temoins/H_n6_p3_D10.txt
  ./bin/temoin_H 6 5 10 temoins/H_n6_p5_D10.txt
  echo "== long : certificats explicites de degré 10 pour n = 6 (F3, F5) : moyenne sur H, puis vérification sans H"
  for p in 3 5; do
    ./bin/certificat_H 6 $p 10 sorties/H_n6_p${p}_D10.lam | tail -1
    python3 -I etendre_H.py sorties/H_n6_p${p}_D10.lam sorties/H_I7_F${p}_D10.cert.txt texte
    ./bin/verif_cert sorties/H_I7_F${p}_D10.cert.txt 6 | tail -1
  done
  echo "== long : certificat H-équivariant de n = 5 sur F5 au degré 10"
  ./bin/certificat_H 5 5 10 sorties/H_n5_p5_D10.lam | tail -1
  python3 -I etendre_H.py sorties/H_n5_p5_D10.lam sorties/H_I6_F5_D10.cert.txt texte
  ./bin/verif_cert sorties/H_I6_F5_D10.cert.txt 2 | tail -1
  echo "== long : témoin de n = 5 sur F5, contrôle brut (3,3 milliards de produits)"
  ./bin/dual temoins/I6_F5_D8.txt brut | head -1
  echo "== long : certificats déterminantiel n = 6 (4,2 millions de termes) et Cayley-Hamilton n = 6"
  python3 -I certificats.py det 6
  python3 -I verifier.py sorties/I7_det_D14.cert.json | tail -1
  # le dépôt garde la version compressée : python3 -I verifier.py sorties/I7_det_D14.cert.json.gz
fi
