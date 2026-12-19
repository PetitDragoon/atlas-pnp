#!/bin/sh
# CYC-0087, rédacteur : rejeux longs (G_{3,2} sur F_3 et sur Q), plafond d'une heure par cas (timeout 3600 s).
R="$(cd "$(dirname "$0")" && pwd)"; S="$R/sorties"; B0="$R/.."
t() { nom=$1; shift; d0=$(date +%s); ( "$@" ) > "$S/$nom.txt" 2>&1; c=$?; echo "$nom : $(( $(date +%s) - d0 )) s, code $c" >> "$S/durees_long.txt"; }
: > "$S/durees_long.txt"
( cd "$B0/C" && t C_ns_degre_3_2_F3 timeout 3600 python3 -B ns_degre.py 3 2 3 5 ) &
( cd "$B0/C" && t C_ns_degre_3_2_Q timeout 3600 python3 -B ns_degre.py 3 2 0 5 ) &
( cd "$B0/B" && t B_ns_orbites_3_2_Q timeout 3600 python3 -B ns_orbites.py 3 2 0 5 ) &
wait
