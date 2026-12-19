"""CYC-0096 · expérience, volet 2 : test adverse sur des tenseurs aléatoires.

Usage : python3 -B aleatoire.py [graine [par_case [cas_B_par_corps]]]   (défauts : 20261211, 5, 2)

Pour chaque format (2x2x2, 2x2x3, 3x3, 2^4) et chaque corps (F2, F3, F5) :
- tirage uniforme jusqu'à obtenir 5 tenseurs dont le rang > 2 sur la clôture est certifié
  (mineur 3x3 non nul d'un aplatissement, ou hors de R_q pour 2x2x2, ou contraction hors de R_q) ;
- en plus, au format 2^4, 2 tenseurs « cas B » (tous les aplatissements de rang <= 2, rang > 2) :
  tirage uniforme conditionné sur F2 et F3 (rejet), points aléatoires des orbites de W4 et de
  W3 ⊗ v sous GL_2(F5)^4 sur F5 (le rejet y serait trop rare) ;
- contrôle négatif : un tenseur 2x2x2 de rang 3 sur F3 mais 2 sur F9 (z + Frob z) n'a aucun certificat
  jusqu'à D = 12.
Pour chacun : D par le solveur, certificat développé, témoin dual contrôlé sur tous les monômes.
Attendu par le théorème : D = 3d si q impair, 2d si q = 2.
"""

import json
import os
import random
import sys
import time

import rang
import temoins

ICI = os.path.dirname(os.path.abspath(__file__))
FORMATS = [(2, 2, 2), (2, 2, 3), (3, 3), (2, 2, 2, 2)]
CORPS = [2, 3, 5]
PAR_CASE = 5

_R = {}


def R(fmt, q):
    if (fmt, q) not in _R:
        _R[(fmt, q)] = rang.ensemble_R(fmt, q)
    return _R[(fmt, q)]


def certifier_rang(T, fmt, q):
    """Renvoie (description, None) si rang > 2 sur la clôture est certifié, (None, motif) sinon."""
    m = rang.mineur3(T, fmt, q)
    if m:
        return {"argument": "mineur 3x3 non nul", **m}, None
    if fmt == (2, 2, 2):
        v = rang.vect(T, fmt)
        if v not in R(fmt, q):
            return {"argument": "hors de R_q (2x2x2)", "disc_nul_et_concis": rang.concis_disc_nul(v, q)}, None
        return None, "rang <= 2 sur la clôture"
    if fmt == (2, 2, 2, 2):
        for j in range(4):
            for forme in rang.vecteurs_proj(list(range(q)), 2, 0, 1):
                C, f2 = rang.contracte(T, fmt, j, forme)
                C = {k: x % q for k, x in C.items() if x % q}
                if rang.vect(C, f2) not in R(f2, q):
                    return {"argument": "contraction hors de R_q", "mode": j, "forme": list(forme)}, None
        if q in (2, 3):
            if rang.vect(T, fmt) in R(fmt, q):
                return None, "rang <= 2 sur la clôture"
            return {"argument": "hors de R_q (2^4)"}, None
        return None, "non certifié"
    if fmt == (2, 2, 3):
        # restriction du mode 3 par une application 2x3 sur F_q
        from itertools import product
        for A in product(range(q), repeat=6):
            C = {}
            for (a, b, c), x in T.items():
                for k in range(2):
                    y = A[3 * k + c] * x
                    if y:
                        C[(a, b, k)] = (C.get((a, b, k), 0) + y) % q
            C = {k: v for k, v in C.items() if v}
            if rang.vect(C, (2, 2, 2)) not in R((2, 2, 2), q):
                return {"argument": "restriction 2x3 du mode 3 hors de R_q", "A": list(A)}, None
        return None, "non certifié"
    return None, "rang <= 2 (matrice)"


def tirage_uniforme(rng, fmt, q):
    return {al: x for al in rang.indices(fmt) for x in [rng.randrange(q)] if x}


def gl2(rng, q):
    while True:
        M = [rng.randrange(q) for _ in range(4)]
        if (M[0] * M[3] - M[1] * M[2]) % q:
            return M


def agir(T, fmt, mats, q):
    """(A_1 ⊗ ... ⊗ A_d) T, A_t matrices 2x2 en liste [a00, a01, a10, a11]."""
    from itertools import product
    out = {}
    for al, v in T.items():
        for be in product(range(2), repeat=len(fmt)):
            c = v
            for t in range(len(fmt)):
                c *= mats[t][2 * be[t] + al[t]]
            if c % q:
                out[be] = (out.get(be, 0) + c) % q
    return {k: x for k, x in out.items() if x}


def tirage_cas_B(rng, q):
    fmt = (2, 2, 2, 2)
    if q in (2, 3):
        essais = 0
        while True:
            essais += 1
            T = tirage_uniforme(rng, fmt, q)
            if max(rang.rangs_aplatissements(T, fmt, q)) <= 2:
                c, motif = certifier_rang(T, fmt, q)
                if c:
                    return T, {"mode_tirage": "uniforme conditionné", "essais": essais}
    # F5 : orbite de W4 ou de W3 ⊗ e1 (modes permutés)
    if rng.random() < 0.5:
        base = {(1, 0, 0, 0): 1, (0, 1, 0, 0): 1, (0, 0, 1, 0): 1, (0, 0, 0, 1): 1}
        nom = "W4"
    else:
        j = rng.randrange(4)
        base = {}
        for t in [s for s in range(4) if s != j]:
            al = [0] * 4
            al[t] = 1
            base[tuple(al)] = 1
        nom = f"W3 ⊗ e1 (mode {j})"
    mats = [gl2(rng, q) for _ in range(4)]
    return agir(base, fmt, mats, q), {"mode_tirage": f"orbite de {nom} sous GL2(F{q})^4", "matrices": mats}


def main():
    graine = int(sys.argv[1]) if len(sys.argv) > 1 else 20261211
    par_case = int(sys.argv[2]) if len(sys.argv) > 2 else PAR_CASE
    nb_cas_B = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    rng = random.Random(graine)
    os.makedirs(os.path.join(ICI, "journaux"), exist_ok=True)
    jpath = os.path.join(ICI, "journaux", f"aleatoire_{graine}.jsonl")
    out = open(jpath, "w")
    t0 = time.time()
    bilan = []
    num = 0

    def tester(T, fmt, q, info):
        nonlocal num
        num += 1
        d = len(fmt)
        attendu = 2 * d if q == 2 else 3 * d
        tag = f"aleatoire/g{graine}_{num:03d}_F{q}_" + "x".join(map(str, fmt))
        res = temoins.traiter(tag, str(q), 2, fmtT=(fmt, T), etiquette=tag, Kmax=3, verbeux=False)
        ligne = {"num": num, "format": fmt, "q": q, "T": sorted([list(k), v] for k, v in T.items()),
                 "aplatissements": rang.rangs_aplatissements(T, fmt, q), **info,
                 "D": res["D"], "attendu": attendu, "cert_ok": res.get("cert_ok"),
                 "dual_ok": res.get("dual_ok"), "dual_sortie": res.get("dual_sortie"),
                 "solveur_s": res["solveur_s"], "verdict": "conforme" if (res["D"] == attendu and res.get("cert_ok") and res.get("dual_ok")) else "ECART"}
        out.write(json.dumps(ligne, ensure_ascii=False) + "\n")
        out.flush()
        print(num, fmt, f"F{q}", "D =", res["D"], "attendu", attendu, ligne["verdict"], info.get("rang", {}).get("argument", ""),
              info.get("mode_tirage", ""), f"({res['solveur_s']} s)", flush=True)
        bilan.append(ligne["verdict"])

    rejets = {}
    for fmt in FORMATS:
        for q in CORPS:
            k = 0
            nrej = 0
            while k < par_case:
                T = tirage_uniforme(rng, fmt, q)
                c, motif = certifier_rang(T, fmt, q)
                if not c:
                    nrej += 1
                    continue
                k += 1
                tester(T, fmt, q, {"mode_tirage": "uniforme", "rang": c})
            rejets[f"{'x'.join(map(str, fmt))} F{q}"] = nrej
    for q in CORPS:
        for _ in range(nb_cas_B):
            T, info = tirage_cas_B(rng, q)
            c, motif = certifier_rang(T, (2, 2, 2, 2), q)
            assert c, "tenseur cas B non certifié"
            info["rang"] = c
            tester(T, (2, 2, 2, 2), q, info)
    # contrôle négatif : z + Frob(z) sur F3, z = (1, s) ⊗ (1, s) ⊗ (1, s), s^2 = 2
    K = rang.Fq2(3)
    s = (0, 1)
    u = [(1, 0), s]
    Tn = {}
    for al in rang.indices((2, 2, 2)):
        x = (1, 0)
        for t in range(3):
            x = K.mul(x, u[al[t]])
        v = K.trace(x)
        if v:
            Tn[al] = v
    m = rang.mineur3(Tn, (2, 2, 2), 3)
    import ns
    Sn = ns.Systeme((2, 2, 2), Tn, ns.Corps(3))
    jn = []
    for Kc in range(0, 4):
        cert, st = ns.primal(Sn, Kc)
        jn.append([Kc, list(st), cert is not None])
    negatif = {"controle_negatif": "z + Frob z sur F3", "T": sorted([list(k), v] for k, v in Tn.items()),
               "dans_R3": rang.vect(Tn, (2, 2, 2)) in R((2, 2, 2), 3), "primal_K0_a_3": jn}
    out.write(json.dumps(negatif, ensure_ascii=False) + "\n")
    print("contrôle négatif :", negatif, flush=True)
    resume = {"graine": graine, "tenseurs": len(bilan), "conformes": bilan.count("conforme"),
              "ecarts": bilan.count("ECART"), "rejets_tirage_uniforme": rejets, "duree_s": round(time.time() - t0, 1)}
    out.write(json.dumps(resume, ensure_ascii=False) + "\n")
    out.close()
    print(json.dumps(resume, ensure_ascii=False))


if __name__ == "__main__":
    main()
