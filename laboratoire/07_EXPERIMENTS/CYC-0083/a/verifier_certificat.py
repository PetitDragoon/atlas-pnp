"""Recalcul indépendant (chaînes de caractères, sans le code de preuve_uniforme.py) des clauses
d'un certificat preuve_nN : chaque ligne du fichier .matrices doit être un mot de n lettres 1..6 ;
on recalcule les cinq lignes, les orbites (rotations de chaînes), la numérotation par ordre
d'apparition, et on exige l'égalité exacte avec le fichier .cnf. Puis kissat donne un second avis.
Usage : python3 -B verifier_certificat.py N dossier"""
import sys, subprocess, pathlib
n = int(sys.argv[1]); d = pathlib.Path(sys.argv[2])
A = ["00111", "01011", "01100", "01101", "10001", "10010"]
mats = [l.strip() for l in (d / f"preuve_n{n}.matrices").read_text().split("\n") if l.strip()]
lignes_cnf = [l for l in (d / f"preuve_n{n}.cnf").read_text().split("\n") if l.strip()]
entete = lignes_cnf[0].split(); assert entete[:2] == ["p", "cnf"]
cnf = [sorted(map(int, l.split()[:-1])) for l in lignes_cnf[1:]]
assert len(cnf) == len(mats) == int(entete[3])
def orb(s):  # plus petite rotation, lue comme entier avec la position i au bit i (convention du certificat)
    return min(int((s[i:] + s[:i])[::-1], 2) for i in range(len(s)))
num = {}
for k, w in enumerate(mats):
    assert len(w) == n and set(w) <= set("123456")
    rows = ["".join(A[int(c) - 1][j] for c in w) for j in range(5)]
    lits = set()
    for r in rows:
        assert "0" in r, "ligne pleine dans une clause gardée (clause vraie)"
        if "1" not in r: continue  # f(0...0) = 0 : littéral faux, omis
        c = "".join("1" if ch == "0" else "0" for ch in r)
        a, b = orb(r), orb(c)
        rep = min(a, b)
        if rep not in num: num[rep] = len(num) + 1
        lits.add(num[rep] if a == rep else -num[rep])
    assert not any(-l in lits for l in lits), "tautologie gardée"
    assert sorted(lits) == cnf[k], (k, w, sorted(lits), cnf[k])
assert len(num) == int(entete[2])
r = subprocess.run(["kissat", "-q", str(d / f"preuve_n{n}.cnf")], capture_output=True, text=True)
print(f"n = {n} : {len(mats)} clauses recalculées à l'identique ; kissat : code {r.returncode} ({'UNSAT' if r.returncode == 20 else '?'})")
