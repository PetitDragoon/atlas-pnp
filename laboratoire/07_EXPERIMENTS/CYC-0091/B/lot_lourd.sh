#!/bin/sh
# CYC-0091, explorateur B : calculs lourds, plafond 900 s chacun, garde mémoire ~10 Go.
cd "$(dirname "$0")"
/usr/bin/time -p ./ns_orbites 4 3 3 6 sommets 900 > sorties/G43_d6_p3_sommets.txt 2>&1
echo "G_{4,3} F_3 d6 (sommets) :" $(grep -E "RÉSULTAT|PLAFOND|GARDE|^real" sorties/G43_d6_p3_sommets.txt | tr '\n' ' ')
/usr/bin/time -p ./ns_orbites 4 4 1000003 6 premier 900 > sorties/G44_d6_p1000003.txt 2>&1
echo "G_{4,4} F_1000003 d6 :" $(grep -E "RÉSULTAT|PLAFOND|GARDE|^real" sorties/G44_d6_p1000003.txt | tr '\n' ' ')
/usr/bin/time -p ./ns_orbites 4 3 1000003 7 premier 900 > sorties/G43_d7_p1000003.txt 2>&1
echo "G_{4,3} F_1000003 d7 :" $(grep -E "RÉSULTAT|PLAFOND|GARDE|^real" sorties/G43_d7_p1000003.txt | tr '\n' ' ')
