#!/usr/bin/env python3
"""Métriques du pilote : rappel au rang 5 et 10, rang réciproque moyen, par moteur et par jeu,
et comparaison de deux bras (cibles gagnées et perdues au rang 10).

Usage : python3 -I metriques.py RES_A.jsonl [RES_B.jsonl] [--spheres fiches-pilote.tsv] [--jeu T]
"""
import argparse
import collections
import json

MOTEURS = ("mots", "sens", "fusion")


def lire(p, jeu=None):
    rs = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
    return [r for r in rs if jeu is None or r["jeu"] == jeu]


def stats(rs, m):
    n = len(rs)
    if not n:
        return {"n": 0}
    rk = [r[f"rang_{m}"] for r in rs]
    return {"n": n,
            "R@5": sum(1 for x in rk if x and x <= 5) / n,
            "R@10": sum(1 for x in rk if x and x <= 10) / n,
            "MRR": sum(1 / x for x in rk if x) / n}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("a")
    ap.add_argument("b", nargs="?")
    ap.add_argument("--jeu")
    ap.add_argument("--spheres")
    a = ap.parse_args()
    A = lire(a.a, a.jeu)
    print(f"# {a.a} ({a.jeu or 'tous'}), {len(A)} questions")
    for m in MOTEURS:
        s = stats(A, m)
        print(f"  {m:6s} R@5={s['R@5']:.3f} R@10={s['R@10']:.3f} MRR={s['MRR']:.3f}")
    if a.b:
        B = {r["id"]: r for r in lire(a.b, a.jeu)}
        print(f"# {a.b}")
        Bl = [B[r["id"]] for r in A if r["id"] in B]
        for m in MOTEURS:
            s = stats(Bl, m)
            sa = stats([r for r in A if r["id"] in B], m)
            print(f"  {m:6s} R@5={s['R@5']:.3f} ({s['R@5']-sa['R@5']:+.3f}) R@10={s['R@10']:.3f} "
                  f"({s['R@10']-sa['R@10']:+.3f}) MRR={s['MRR']:.3f} ({s['MRR']-sa['MRR']:+.3f})")
        for m in MOTEURS:
            gain = [r["id"] for r in A if r["id"] in B and not (r[f"rang_{m}"] and r[f"rang_{m}"] <= 10)
                    and B[r["id"]][f"rang_{m}"] and B[r["id"]][f"rang_{m}"] <= 10]
            perte = [r["id"] for r in A if r["id"] in B and r[f"rang_{m}"] and r[f"rang_{m}"] <= 10
                     and not (B[r["id"]][f"rang_{m}"] and B[r["id"]][f"rang_{m}"] <= 10)]
            print(f"  {m:6s} cibles gagnées au rang 10 : {len(gain)} ; perdues : {len(perte)}")
        if a.spheres:
            sph = dict(l.rstrip("\n").split("\t") for l in open(a.spheres, encoding="utf-8") if l.strip())
            par = collections.defaultdict(lambda: [0, 0, 0])
            for r in A:
                if r["id"] not in B:
                    continue
                s = sph.get(r["cible"], "?")
                ok_a = bool(r["rang_fusion"] and r["rang_fusion"] <= 10)
                ok_b = bool(B[r["id"]]["rang_fusion"] and B[r["id"]]["rang_fusion"] <= 10)
                par[s][0] += 1
                par[s][1] += ok_a
                par[s][2] += ok_b
            print("  par sphère (fusion, R@10 A -> B) :")
            pos = 0
            for s, (n, x, y) in sorted(par.items()):
                pos += y > x
                print(f"    {s:28s} n={n:3d} {x/n:.2f} -> {y/n:.2f}")
            print(f"  sphères à gain positif : {pos}/{len(par)}")


if __name__ == "__main__":
    main()
