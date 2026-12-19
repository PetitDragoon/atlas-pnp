#!/bin/sh
# CYC-0087, explorateur B : relance des calculs rapides (quelques minutes) ; sorties dans sorties/.
cd "$(dirname "$0")"
python3 -B o1_preuve.py > sorties/o1_preuve.txt
python3 -B transfert.py 4 > sorties/transfert.txt
python3 -B controles.py 1000003 7 > sorties/controles.txt
python3 -B etats.py > sorties/etats.txt
python3 -B degre_Phi.py 5 > sorties/degre_Phi.txt
python3 -B dcol.py 5 9 > sorties/dcol.txt
python3 -B cycle_enroulement.py 9 6 > sorties/cycle_enroulement.txt
python3 -B pc_controle.py > sorties/pc_controle.txt
for a in "1 1" "2 1" "1 2" "1 3" "2 2" "3 1" "4 1" "2 3" "3 2"; do
  set -- $a
  python3 -B ns_orbites.py $1 $2 1000003 6 >> sorties/ns_grand_premier.txt
  python3 -B pc_degre.py $1 $2 1000003 3 | tail -1 >> sorties/pc_degre3.txt
done
python3 -B pc_degre.py 3 3 1000003 3 | tail -1 >> sorties/pc_degre3.txt
python3 -B pc_degre.py 4 3 1000003 3 | tail -1 >> sorties/pc_degre3.txt
for a in "1 1" "2 1"; do set -- $a; python3 -B ns_orbites.py $1 $2 0 6 >> sorties/ns_rationnels.txt; done
