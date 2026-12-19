"""CYC-0096 · expérience, volet 1 : degré exact des tenseurs témoins.

Usage : python3 -B temoins.py NOM CORPS [r]
  NOM   ∈ I3 W Wc S U3 W4 W5 I4 I5
  CORPS ∈ Q 2 3 5 7 1000003
Écrit sorties/NOM_CORPS[_rR].cert.json, .dual.json, .dual.txt et ajoute une ligne à journaux/temoins.jsonl.
"""

import json
import os
import sys
import time

import ns
import verif

ICI = os.path.dirname(os.path.abspath(__file__))


def nom_var(S, k):
    i, rem = divmod(k, S.n)
    t = 0
    while t + 1 < S.d and sum(S.fmt[:t + 1]) <= rem:
        t += 1
    return [t, rem - sum(S.fmt[:t]), i]


def mon_vars(S, e):
    out = []
    for k, x in enumerate(e):
        out.extend([nom_var(S, k)] * x)
    return out


def coef_str(v):
    return str(v)


def exporter_cert(S, cert):
    return {",".join(map(str, al)): [[coef_str(c), mon_vars(S, m)] for m, c in g.items()]
            for al, g in cert.items()}


def exporter_dual(S, L):
    return [[coef_str(v), mon_vars(S, e)] for e, v in L.items()]


def traiter(nom, corps, r=2, fmtT=None, etiquette=None, Kmax=4, verbeux=True):
    p = 0 if corps == "Q" else int(corps)
    F = ns.Corps(p)
    if fmtT is None:
        fmt, T = ns.tenseur(nom)
        cible = nom
    else:
        fmt, T = fmtT
        cible = (fmt, T)
    S = ns.Systeme(fmt, T, F, r)
    tag = etiquette or (f"{nom}_{corps}" + (f"_r{r}" if r != 2 else ""))
    t0 = time.time()
    D, cert, L, jr = ns.degre(S, Kmax=Kmax, verbeux=verbeux)
    t_sol = time.time() - t0
    res = {"cible": tag, "corps": corps, "r": r, "d": S.d, "D": D, "solveur_s": round(t_sol, 2),
           "journal": [[a, K, list(st), ok] for a, K, st, ok in jr], "graduation_dim": len(S.W)}
    if D is None:
        res["statut"] = f"aucun certificat jusqu'à K={Kmax}"
        return res
    os.makedirs(os.path.join(ICI, "sorties"), exist_ok=True)
    cj = exporter_cert(S, cert)
    with open(os.path.join(ICI, "sorties", tag + ".cert.json"), "w") as fh:
        json.dump({"D": D, "p": p, "r": r, "certificat": cj}, fh)
    t1 = time.time()
    ok_c, degmax, nterm = verif.verifier_certificat(cible, p, r, D, cj)
    res["cert_ok"] = ok_c
    res["cert_degre"] = degmax
    res["cert_termes"] = nterm
    if p == 0:
        den = 1
        for g in cert.values():
            for c in g.values():
                den = den * c.denominator // verif.gcd(den, c.denominator)
        res["cert_denominateur"] = den
    res["cert_verif_s"] = round(time.time() - t1, 2)
    if L is None:
        res["dual_ok"] = False
        res["statut"] = "pas de témoin dual (K minimal = 0 ?)"
        return res
    Lj = exporter_dual(S, L)
    with open(os.path.join(ICI, "sorties", tag + ".dual.json"), "w") as fh:
        json.dump({"D-1": D - 1, "p": p, "r": r, "temoin": Lj}, fh)
    if p == 0:
        den = 1
        for v in L.values():
            den = den * v.denominator // verif.gcd(den, v.denominator)
        res["dual_denominateur"] = den
    chemin = os.path.join(ICI, "sorties", tag + ".dual.txt")
    verif.ecrire_dual(cible, p, r, D - 1, Lj, chemin)
    t2 = time.time()
    ok_d, sortie = verif.lancer_dual(chemin)
    res["dual_ok"] = ok_d
    res["dual_sortie"] = sortie
    res["dual_support"] = len(L)
    res["dual_verif_s"] = round(time.time() - t2, 2)
    os.remove(chemin)  # fichier d'entrée reconstructible depuis .dual.json
    res["statut"] = "ok" if (ok_c and ok_d) else "ECHEC"
    return res


def main():
    nom, corps = sys.argv[1], sys.argv[2]
    r = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    Kmax = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    print(f"== {nom} sur {corps}, r = {r}", flush=True)
    res = traiter(nom, corps, r, Kmax=Kmax)
    os.makedirs(os.path.join(ICI, "journaux"), exist_ok=True)
    with open(os.path.join(ICI, "journaux", "temoins.jsonl"), "a") as fh:
        fh.write(json.dumps(res, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k != "journal"}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
