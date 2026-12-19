# Relance : python3 -I -B e2_synthese.py > sortie_e2.txt   (après sh e2_lancer.sh)
# Agrège les journaux du programme C e2_pzm (tranches) : histogramme total et maximum par (m, n, mode).
import os, re, glob
ici = os.path.dirname(os.path.abspath(__file__))
tot = {}
for f in sorted(glob.glob(os.path.join(ici, "journaux", "e2_*.txt"))):
    for l in open(f, encoding="utf-8"):
        mo = re.match(r"m=(\d) n=(\d) mode=(\w+) tranche=\S+ max\|D\|=(\d+) histo:(.*?) ; point max :(.*)", l)
        if not mo:
            continue
        cle = (int(mo[1]), int(mo[2]), mo[3])
        h = tot.setdefault(cle, [{}, 0, None])
        for x in mo[5].split():
            a, b = x.split(":")
            h[0][int(a)] = h[0].get(int(a), 0) + int(b)
        if int(mo[4]) > h[1]:
            h[1] = int(mo[4]); h[2] = mo[6].strip()
for (m, n, mode), (h, mx, pt) in sorted(tot.items()):
    print("P(Z%d) n=%d %-4s : points ou représentants = %d ; max |D| = %d ; histogramme %s ; point réalisant le max : %s"
          % (m, n, "exh." if mode == "full" else "réd.", sum(h.values()), mx, dict(sorted(h.items())), pt))
