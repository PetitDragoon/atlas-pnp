#!/bin/sh
# CYC-0086, test H, expérimentateur 1 — rejouer toute l'expérience.
# Usage : sh lancer.sh [dossier_brut]
#   dossier_brut : où écrire les gros fichiers binaires (tables exactes par
#   niveau, enregistrements par tirage). Par défaut : ./brut (non versionné).
set -e
ICI=$(cd "$(dirname "$0")" && pwd)
BRUT=${1:-$ICI/brut}
mkdir -p "$ICI/bin" "$ICI/sorties" "$BRUT"
cd "$ICI"
cc -O3 -march=native -o bin/exact exact.c -lpthread -lm
cc -O3 -march=native -o bin/proxy proxy.c -lpthread -lm
GRAINE=20261206

# 1. Loi exacte (contrôle n = 4 et 5 ; n = 6 jusqu'à k = 6 ; n = 5, k = 7)
./bin/exact 4 7 16 sorties              > sorties/exact_n4.txt
./bin/exact 5 6 23 "$BRUT"              > sorties/exact_n5.txt
./bin/exact 6 5 24 "$BRUT"              > sorties/exact_n6_k5.txt
./bin/exact 6 6 23 "$BRUT" 16 23        > sorties/exact_n6_k6.txt 2> sorties/exact_n6_k6.err
./bin/exact 5 7 23 "$BRUT" 2 25         > sorties/exact_n5_k7.txt 2> sorties/exact_n5_k7.err

# 2. Proxys P0, P1, P2 : k de 2 à ⌈6·2ⁿ/n⌉, 20 000 tirages par k
for n in 5 6; do
  K=$(python3 -c "import math;print(math.ceil(6*2**$n/$n))")
  ./bin/proxy $n 2 $K 1 20000 $GRAINE sorties/cellules_n$n.txt "$BRUT/echantillons_n$n.bin"
done
for n in 7 8 9 10; do
  K=$(python3 -c "import math;print(math.ceil(6*2**$n/$n))")
  ./bin/proxy $n 2 $K 1 20000 $GRAINE sorties/cellules_n$n.txt
done

gzip -9f sorties/cellules_n*.txt

# 3. Diagnostics de P1 et P2 contre la loi exacte (n = 5 et 6)
python3 -B diagnostic_r.py 5 "$BRUT" "$BRUT/echantillons_n5.bin" 6 > sorties/diagnostic_r_n5.txt
python3 -B diagnostic_r.py 6 "$BRUT" "$BRUT/echantillons_n6.bin" 5 > sorties/diagnostic_r_n6.txt

# 4. Tables, calibration, k*, κ et verdict
python3 -B analyse.py > sorties/tables.md
