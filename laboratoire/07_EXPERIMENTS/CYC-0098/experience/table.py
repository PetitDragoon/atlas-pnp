"""CYC-0098 · expérimentateur · rejoue la vérification de la table n <= 6 sur les pièces des trois explorateurs.

Pour chaque pièce : empreinte SHA-256 du fichier déposé, conversion au format canonique (conv.py),
contrôle exact (vcert pour un certificat, temoin.py par le support pour un témoin, et brut quand
c'est faisable), temps mesuré. Une ligne JSON par contrôle dans journaux/table.jsonl.

Usage : python3 -I table.py [--sans-brut] [filtre]
"""
import hashlib
import json
import os
import subprocess
import sys
import time

ICI = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(ICI, "..")
PIE = os.path.join(ICI, "pieces")
JOUR = os.path.join(ICI, "journaux", "table.jsonl")

# (case, explorateur, nature, source, mode de conversion, arguments, contrôles supplémentaires)
# case = (p, n, D) ; pour un témoin, D est la valeur exacte et le témoin vit au degré D - 2.
# p = 0 : ℚ (contrôle sur ℤ). « mod » : témoin entier réduit modulo p.
P = []


def cert(p, n, D, ex, src, mode, *args):
    P.append(dict(p=p, n=n, D=D, ex=ex, nature="certificat", src=src, mode=mode, args=list(args)))


def tem(p, n, D, ex, src, mode, *args, mod=None, brut=False):
    P.append(dict(p=p, n=n, D=D, ex=ex, nature="temoin", src=src, mode=mode, args=list(args), mod=mod, brut=brut))


A = "A/sorties/"
B = "B/sorties/"
BT = "B/temoins/"
CC = "C/certificats/"
CT = "C/temoins/"

# ---------- 𝔽2
cert(2, 2, 4, "A", A + "B_p2_n2.json", "cert-A")
tem(2, 2, 4, "A", A + "K_p2_q1_n2_D2.json", "tem-A", brut=True)
cert(2, 2, 4, "B", B + "I3_F2_D4.cert.json", "cert-B")
tem(2, 2, 4, "B", BT + "I3_F2_D2.txt", "tem-Btxt", brut=True)
cert(2, 2, 4, "C", CC + "cert_n2_p2_e2.txt", "cert-C", 2, 2, 2)
tem(2, 2, 4, "C", CT + "php_n2_p2_e1.txt", "tem-C", 2, 2, 1, brut=True)

cert(2, 3, 6, "A", A + "D2_n3_cert6.json", "cert-A")
tem(2, 3, 6, "A", A + "D2_n3_temoin4.json", "tem-A", brut=True)
cert(2, 3, 6, "B", B + "I4_F2_D6.cert.json", "cert-B")
tem(2, 3, 6, "B", BT + "I4_F2_D4.txt", "tem-Btxt", brut=True)
cert(2, 3, 6, "C", CC + "cert_n3_p2_e3.txt", "cert-C", 3, 2, 3)
tem(2, 3, 6, "C", CT + "php_n3_p2_e2.txt", "tem-C", 3, 2, 2, brut=True)

cert(2, 4, 8, "A", A + "B_p2_n4.json", "cert-A")
tem(2, 4, 8, "A", A + "D2_n4_temoin6.json", "tem-A", brut=True)
cert(2, 4, 8, "B", B + "I5_F2_D8.cert.json", "cert-B")
tem(2, 4, 8, "B", BT + "I5_F2_D6.txt", "tem-Btxt", brut=True)
cert(2, 4, 8, "C", CC + "cert_n4_p2_e4.txt", "cert-C", 4, 2, 4)
tem(2, 4, 8, "C", CT + "php_n4_p2_e3.txt", "tem-C", 4, 2, 3, brut=True)

cert(2, 5, 8, "A", A + "B_p2_n5.json", "cert-A")
tem(2, 5, 8, "A", A + "D2_n5_temoin6.json", "tem-A", brut=True)
cert(2, 5, 8, "B", B + "I6_F2_D8.cert.json", "cert-B")
tem(2, 5, 8, "B", BT + "I6_F2_D6.txt", "tem-Btxt", brut=True)
cert(2, 5, 8, "C", CC + "cert_n5_p2_e4.txt", "cert-C", 5, 2, 4)
tem(2, 5, 8, "C", CT + "php_n5_p2_e3.txt", "tem-C", 5, 2, 3, brut=True)

cert(2, 6, 8, "A", A + "B_p2_n6.json", "cert-A")
tem(2, 6, 8, "A", A + "D2_n6_temoin6.json", "tem-A", brut=True)
cert(2, 6, 8, "B", B + "I7_F2_D8.cert.json", "cert-B")
tem(2, 6, 8, "B", BT + "I7_F2_D6.txt", "tem-Btxt", brut=True)
cert(2, 6, 8, "C", CC + "cert_n6_p2_e4.txt", "cert-C", 6, 2, 4)
tem(2, 6, 8, "C", CT + "php_n6_p2_e3.txt", "tem-C", 6, 2, 3, brut=True)

# ---------- 𝔽3
cert(0, 2, 6, "A", A + "DET_n2.json", "cert-A")          # entier : vaut pour tout p
tem(3, 2, 6, "A", A + "K_p3_q2_n2_D4.json", "tem-A", brut=True)
cert(3, 2, 6, "B", B + "I3_F3_D6.cert.json", "cert-B")
tem(3, 2, 6, "B", BT + "multi_n2_p3.txt", "tem-Btxt", brut=True)
cert(3, 2, 6, "C", CC + "cert_n2_p3_e3.txt", "cert-C", 2, 3, 3)
tem(3, 2, 6, "C", "formule", "tem-Cformule", 2, 3, brut=True)

cert(3, 3, 6, "A", A + "B_p3_n3.json", "cert-A")
tem(3, 3, 6, "A", A + "K_p3_q2_n3_D4.json", "tem-A", brut=True)
cert(3, 3, 6, "B", B + "I4_F3_D6.cert.json", "cert-B")
tem(3, 3, 6, "B", BT + "I4_F3_D4.txt", "tem-Btxt", brut=True)
cert(3, 3, 6, "C", CC + "cert_n3_p3_e3.txt", "cert-C", 3, 3, 3)
tem(3, 3, 6, "C", CT + "php_n3_p3_e2.txt", "tem-C", 3, 3, 2, brut=True)

cert(3, 4, 6, "A", A + "B_p3_n4.json", "cert-A")
tem(3, 4, 6, "A", A + "K_p3_q2_n4_D4.json", "tem-A", brut=True)
cert(3, 4, 6, "B", B + "I5_F3_D6.cert.json", "cert-B")
tem(3, 4, 6, "B", BT + "I5_F3_D4.txt", "tem-Btxt", brut=True)
cert(3, 4, 6, "C", CC + "cert_n4_p3_e3.txt", "cert-C", 4, 3, 3)
tem(3, 4, 6, "C", CT + "php_n4_p3_e2.txt", "tem-C", 4, 3, 2, brut=True)

cert(3, 5, 8, "A", A + "D3_n5_cert8.json", "cert-A")
tem(3, 5, 8, "A", A + "D3_n5_temoin6.json", "tem-A", brut=True)
cert(3, 5, 8, "B", B + "I6_F3_D8.cert.json", "cert-B")
tem(3, 5, 8, "B", BT + "I6_F3_D6.txt", "tem-Btxt", brut=True)
cert(3, 5, 8, "C", CC + "cert_n5_p3_e4.txt", "cert-C", 5, 3, 4)
tem(3, 5, 8, "C", CT + "php_n5_p3_e3.txt", "tem-C", 5, 3, 3, brut=True)

# D3(6) = 10 : certificat de B (contrôlé à part, 5 millions de termes) ; témoins au degré 8
tem(3, 6, 10, "A", A + "D3_n6_temoin8.json", "tem-A")
tem(3, 6, 10, "B", BT + "I7_F3_D8.txt", "tem-Btxt")
tem(3, 6, 10, "B-H", BT + "H_n6_p3_D8.txt", "tem-Btxt")
tem(3, 6, 10, "C", CT + "php_n6_p3_e4.txt", "tem-C", 6, 3, 4)

# ---------- 𝔽5
cert(0, 3, 8, "A", A + "DET_n3.json", "cert-A")
cert(0, 4, 10, "A", A + "DET_n4.json", "cert-A")
cert(0, 5, 12, "A", A + "DET_n5.json", "cert-A")
cert(0, 2, 6, "B", B + "I3_det_D6.cert.json", "cert-B")
cert(0, 3, 8, "B", B + "I4_det_D8.cert.json", "cert-B")
cert(0, 4, 10, "B", B + "I5_det_D10.cert.json", "cert-B")
cert(0, 5, 12, "B", B + "I6_det_D12.cert.json", "cert-B")
tem(5, 2, 6, "A", A + "K_p5_q2_n2_D4.json", "tem-A", brut=True)
tem(5, 3, 8, "A", A + "K_p5_q3_n3_D6.json", "tem-A", brut=True)
tem(5, 4, 10, "A", A + "K_p5_q4_n4_D8.json", "tem-A")
tem(5, 2, 6, "B", BT + "multi_n2_p0.txt", "tem-Btxt", mod=5, brut=True)
tem(5, 3, 8, "B", BT + "multi_n3_p5.txt", "tem-Btxt", brut=True)
tem(5, 4, 10, "B", BT + "multi_n4_p5.txt", "tem-Btxt")
cert(5, 2, 6, "C", CC + "cert_n2_p5_e3.txt", "cert-C", 2, 5, 3)
cert(5, 3, 8, "C", CC + "cert_n3_p5_e4.txt", "cert-C", 3, 5, 4)
cert(5, 4, 10, "C", CC + "cert_n4_p5_e5.txt", "cert-C", 4, 5, 5)
tem(5, 2, 6, "C", "formule", "tem-Cformule", 2, 5, brut=True)
tem(5, 3, 8, "C", "formule", "tem-Cformule", 3, 5, brut=True)
tem(5, 4, 10, "C", "formule", "tem-Cformule", 4, 5)

cert(5, 5, 10, "A", A + "B_p5_n5.json", "cert-A")
tem(5, 5, 10, "A", A + "K_p5_q4_n5_D8.json", "tem-A")
cert(5, 5, 10, "B", B + "I6_ch_F5_D10.cert.json.gz", "cert-B")
tem(5, 5, 10, "B", BT + "I6_F5_D8.txt", "tem-Btxt")
tem(5, 5, 10, "C", CT + "php_n5_p5_e4.txt", "tem-C", 5, 5, 4)

cert(5, 6, 10, "A", A + "B_p5_n6.json", "cert-A")
tem(5, 6, 10, "A", A + "K_p5_q4_n6_D8.json", "tem-A")
tem(5, 6, 10, "B", BT + "I7_F5_D8.txt", "tem-Btxt")
tem(5, 6, 10, "C", CT + "php_n6_p5_e4.txt", "tem-C", 6, 5, 4)

# ---------- 𝔽7 et ℚ
tem(7, 2, 6, "A", A + "K_p7_q2_n2_D4.json", "tem-A", brut=True)
tem(7, 3, 8, "A", A + "K_p7_q3_n3_D6.json", "tem-A", brut=True)
tem(7, 4, 10, "A", A + "K_p7_q4_n4_D8.json", "tem-A")
tem(7, 5, 12, "A", A + "K_p7_q5_n5_D10.json", "tem-A")
tem(7, 6, 14, "A", A + "K_p7_q6_n6_D12.json", "tem-A")
tem(0, 2, 6, "A", A + "K_p0_q2_n2_D4.json", "tem-A", brut=True)
tem(0, 3, 8, "A", A + "K_p0_q3_n3_D6.json", "tem-A", brut=True)
tem(0, 4, 10, "A", A + "K_p0_q4_n4_D8.json", "tem-A")
tem(0, 5, 12, "A", A + "K_p0_q5_n5_D10.json", "tem-A")
tem(7, 3, 8, "B", BT + "multi_n3_p7.txt", "tem-Btxt", brut=True)
tem(7, 4, 10, "B", BT + "multi_n4_p7.txt", "tem-Btxt")
tem(7, 5, 12, "B", BT + "multi_n5_p7.txt", "tem-Btxt")
tem(7, 6, 14, "B", BT + "multi_n6_p7.txt", "tem-Btxt")
tem(0, 2, 6, "B", BT + "multi_n2_p0.txt", "tem-Btxt", brut=True)
tem(0, 3, 8, "B", BT + "multi_n3_p0.txt", "tem-Btxt", brut=True)
tem(0, 4, 10, "B", BT + "multi_n4_p0.txt", "tem-Btxt")
tem(0, 5, 12, "B", BT + "multi_n5_p0.txt", "tem-Btxt")
tem(0, 6, 14, "B", BT + "multi_n6_p0.txt", "tem-Btxt")
cert(7, 2, 6, "C", CC + "cert_n2_p7_e3.txt", "cert-C", 2, 7, 3)
cert(7, 3, 8, "C", CC + "cert_n3_p7_e4.txt", "cert-C", 3, 7, 4)
cert(7, 4, 10, "C", CC + "cert_n4_p7_e5.txt", "cert-C", 4, 7, 5)
tem(7, 2, 6, "C", "formule", "tem-Cformule", 2, 7, brut=True)
tem(7, 3, 8, "C", "formule", "tem-Cformule", 3, 7, brut=True)
tem(7, 4, 10, "C", "formule", "tem-Cformule", 4, 7)
tem(0, 2, 6, "C", "formule", "tem-Cformule", 2, 0, brut=True)
tem(0, 3, 8, "C", "formule", "tem-Cformule", 3, 0, brut=True)
tem(0, 4, 10, "C", "formule", "tem-Cformule", 4, 0)
tem(0, 5, 12, "C", "formule", "tem-Cformule", 5, 0)
tem(0, 6, 14, "C", "formule", "tem-Cformule", 6, 0)

# ---------- hors table : e2(7) >= 5 (C)
tem(2, 7, 10, "C", CT + "php_n7_p2_e4.txt", "tem-C", 7, 2, 4)

# Plafond du contrôle brut : nombre de monômes de degré <= Dp - 2 en 2nN variables, fois N^2 n.
PLAFOND_BRUT = 3e9


def empreinte(chemin):
    h = hashlib.sha256()
    with open(chemin, "rb") as fh:
        for bloc in iter(lambda: fh.read(1 << 20), b""):
            h.update(bloc)
    return h.hexdigest()


def nb_monomes(V, d):
    from math import comb
    return sum(comb(V + k - 1, k) for k in range(d + 1))


def lancer(cmd):
    t0 = time.time()
    r = subprocess.run(cmd, capture_output=True, text=True)
    dt = time.time() - t0
    ligne = r.stdout.strip().splitlines()[-1] if r.stdout.strip() else ""
    try:
        res = json.loads(ligne)
    except Exception:
        res = {"sortie": r.stdout[-500:], "erreur": r.stderr[-500:]}
    return res, round(dt, 2), r.returncode


def main():
    sans_brut = "--sans-brut" in sys.argv
    filtre = [a for a in sys.argv[1:] if not a.startswith("--")]
    os.makedirs(PIE, exist_ok=True)
    out = open(JOUR, "a")
    for pc in P:
        nom = f"{pc['ex']}_p{pc['p']}_n{pc['n']}_D{pc['D']}_{pc['nature']}"
        if filtre and not any(f in nom or f in pc["src"] for f in filtre):
            continue
        dest = os.path.join(PIE, nom + ".txt")
        if pc["src"] == "formule":
            emp = "formule (engendré ici)"
        else:
            emp = empreinte(os.path.join(R, pc["src"]))
        src = "formule" if pc["src"] == "formule" else os.path.join(R, pc["src"])
        args = [str(a) for a in pc["args"]]
        if pc["mode"] == "tem-Cformule":
            cmd = [sys.executable, "-I", os.path.join(ICI, "conv.py"), pc["mode"]] + args + [dest]
        else:
            cmd = [sys.executable, "-I", os.path.join(ICI, "conv.py"), pc["mode"], src] + args + [dest]
        t0 = time.time()
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode:
            rec = dict(piece=nom, source=pc["src"], sha256=emp, erreur_conversion=r.stderr[-800:])
            print(json.dumps(rec, ensure_ascii=False)); out.write(json.dumps(rec, ensure_ascii=False) + "\n"); out.flush()
            continue
        tconv = round(time.time() - t0, 2)
        rec = dict(piece=nom, case=f"D_{pc['p'] or 'Q'}({pc['n']}) = {pc['D']}", explorateur=pc["ex"],
                   nature=pc["nature"], source=pc["src"], sha256=emp, conversion_s=tconv)
        if pc["nature"] == "certificat":
            res, dt, rc = lancer([os.path.join(ICI, "vcert"), dest])
            rec.update(controle="vcert", resultat=res.get("verdict"), deg=res.get("deg_max_gf"),
                       termes=res.get("termes"), secondes=dt)
            ok = res.get("verdict") == "VERIFIE" and res.get("D") <= pc["D"]
            rec["conforme_a_la_case"] = bool(ok)
        else:
            cmd = [sys.executable, "-I", os.path.join(ICI, "temoin.py"), dest]
            if pc.get("mod"):
                cmd += ["--mod", str(pc["mod"])]
            res, dt, rc = lancer(cmd)
            rec.update(controle="support", resultat=res.get("verdict"), Dp=res.get("Dp"),
                       support=res.get("support"), couples=res.get("couples_controles"), secondes=dt)
            ok = res.get("verdict") == "VERIFIE" and res.get("Dp") == pc["D"] - 2
            if pc.get("mod"):
                ok = ok and res.get("p") == pc["mod"]
            elif pc["p"] and res.get("p") != pc["p"]:
                ok = False
            rec["conforme_a_la_case"] = bool(ok)
            if pc.get("brut") and not sans_brut and not pc.get("mod"):
                N = pc["n"] + 1
                cout = nb_monomes(2 * pc["n"] * N, pc["D"] - 4) * N * N * pc["n"]
                if cout <= PLAFOND_BRUT:
                    res2, dt2, rc2 = lancer([os.path.join(ICI, "brut"), dest])
                    rec.update(brut=res2.get("verdict"), brut_monomes=res2.get("monomes_m"),
                               brut_produits=res2.get("produits"), brut_secondes=dt2)
                    rec["conforme_a_la_case"] = rec["conforme_a_la_case"] and res2.get("verdict") == "VERIFIE"
                else:
                    rec["brut"] = f"non fait (coût estimé {cout:.2e} produits)"
        print(json.dumps(rec, ensure_ascii=False), flush=True)
        out.write(json.dumps(rec, ensure_ascii=False) + "\n")
        out.flush()


if __name__ == "__main__":
    main()
