#!/bin/sh
# Relance : sh e2_lancer.sh   (depuis ce dossier ; écrit journaux/e2_*.txt)
cc -O2 -o bin/e2_pzm e2_pzm.c || exit 1
( for m in 3 4 5 6 7; do bin/e2_pzm $m 2 full; done > journaux/e2_n2_full.txt ) &
( bin/e2_pzm 4 3 full; bin/e2_pzm 4 3 red; bin/e2_pzm 4 4 red; bin/e2_pzm 5 3 red; bin/e2_pzm 6 3 red ) > journaux/e2_red.txt 2>&1 &
( for t in 0 1 2 3; do bin/e2_pzm 5 3 full $t 4 & done; wait ) > journaux/e2_m5n3_full.txt &
( for t in 0 1 2 3 4 5 6 7; do bin/e2_pzm 6 3 full $t 8 & done; wait ) > journaux/e2_m6n3_full.txt &
( for t in 0 1 2 3; do bin/e2_pzm 7 3 red $t 4 & done; wait ) > journaux/e2_m7n3_red.txt 2>&1 &
( bin/e2_pzm 5 4 red ) > journaux/e2_m5n4_red.txt 2>&1 &
wait
