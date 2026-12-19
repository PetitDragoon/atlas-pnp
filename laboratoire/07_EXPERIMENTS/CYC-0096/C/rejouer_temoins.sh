#!/bin/sh
# Rejoue tous les petits cas : certificats au niveau K=2 (D=3d) et témoins duaux
# au niveau K=1 (réfutent D<=3d-1), sur Q, F_3, F_5, F_7, F_1000003 ; et F_2.
cd "$(dirname "$0")"
for t in I3 W Wc S U3 W4; do
  for p in 0 3 5 7 1000003; do
    python3 -B ns.py $t 2 $p primal --dump certificats/${t}_p${p}_K2.json
    python3 -B ns.py $t 1 $p dual   --dump temoins/${t}_p${p}_K1.json
  done
  python3 -B ns.py $t 1 2 primal --dump certificats/${t}_p2_K1.json
done
