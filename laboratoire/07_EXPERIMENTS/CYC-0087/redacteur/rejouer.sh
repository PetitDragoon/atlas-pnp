#!/bin/sh
# CYC-0087, rédacteur : rejeu des programmes des explorateurs, sans les modifier.
# Chaque programme est lancé depuis son propre dossier (imports locaux), sorties dans redacteur/sorties/.
R="$(cd "$(dirname "$0")" && pwd)"; S="$R/sorties"; B0="$R/.."
t() { nom=$1; shift; d0=$(date +%s); ( "$@" ) > "$S/$nom.txt" 2>&1; c=$?; echo "$nom : $(( $(date +%s) - d0 )) s, code $c" >> "$S/durees.txt"; }
: > "$S/durees.txt"
cd "$B0/C" && t C_certificat_cocycle_12_12 python3 -B certificat_cocycle.py 12 12
cd "$B0/A" && t A_local_cert python3 -B local_cert.py
cd "$B0/B" && t B_dcol_2_6 python3 -B dcol.py 2 6
cd "$B0/C" && t C_ns_degre_2_1_F2 python3 -B ns_degre.py 2 1 2 3
cd "$B0/C" && t C_ns_degre_3_2_F2 python3 -B ns_degre.py 3 2 2 3
cd "$B0/C" && t C_ns_degre_2_1_F3 python3 -B ns_degre.py 2 1 3 5
cd "$B0/C" && t C_ns_degre_2_1_Q python3 -B ns_degre.py 2 1 0 5
cd "$B0/C" && t C_ns_degre_1_1_Q python3 -B ns_degre.py 1 1 0 4
cd "$B0/B" && t B_ns_orbites_2_1_p python3 -B ns_orbites.py 2 1 1000003 5
cd "$B0/B" && t B_ns_orbites_2_1_Q python3 -B ns_orbites.py 2 1 0 5
cd "$B0/B" && t B_ns_orbites_3_2_p python3 -B ns_orbites.py 3 2 1000003 5
