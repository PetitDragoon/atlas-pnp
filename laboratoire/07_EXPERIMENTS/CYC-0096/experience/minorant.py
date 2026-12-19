"""CYC-0096 · expérience : minorant seul, D_F(T) > d(K+1), par un témoin dual à degré par terme <= K.

Usage : python3 -B minorant.py NOM CORPS r K
Calcule le témoin du système à multiplicateurs de degré par terme <= K (donc deg m <= dK), le
contrôle par verif_dual.c sur TOUS les monômes de degré <= d(K+2) - 1 - d, et conclut D >= d(K+2).
"""

import json
import os
import sys
import time

import ns
import temoins
import verif

ICI = os.path.dirname(os.path.abspath(__file__))


def main():
    nom, corps, r, K = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    p = 0 if corps == "Q" else int(corps)
    fmt, T = ns.tenseur(nom)
    S = ns.Systeme(fmt, T, ns.Corps(p), r)
    t0 = time.time()
    L, st = ns.dual(S, K)
    res = {"cible": f"{nom}_{corps}_r{r}", "K": K, "colonnes": st[0], "inconnues": st[1], "solveur_s": round(time.time() - t0, 2)}
    if L is None:
        res["statut"] = "pas de témoin : un certificat existe à ce cran"
    else:
        D = S.d * (K + 2)
        Lj = temoins.exporter_dual(S, L)
        tag = f"{nom}_{corps}_r{r}_minorant{D}"
        with open(os.path.join(ICI, "sorties", tag + ".dual.json"), "w") as fh:
            json.dump({"D-1": D - 1, "p": p, "r": r, "temoin": Lj}, fh)
        ch = os.path.join(ICI, "sorties", tag + ".dual.txt")
        verif.ecrire_dual(nom, p, r, D - 1, Lj, ch)
        ok, s = verif.lancer_dual(ch)
        os.remove(ch)
        res.update({"minorant": D, "dual_ok": ok, "dual_sortie": s, "support": len(L)})
    with open(os.path.join(ICI, "journaux", "minorants.jsonl"), "a") as fh:
        fh.write(json.dumps(res, ensure_ascii=False) + "\n")
    print(json.dumps(res, ensure_ascii=False))


if __name__ == "__main__":
    main()
