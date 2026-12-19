"""Transport (cycle 96, corollaire 3.2 (a)) : I_{n+1} est l'image de I_N (N > n+1) par sélection des
n+1 premières lignes et colonnes ; un certificat de XY = I_{n+1} n'utilise que les f_ij, i, j <= n,
et vaut tel quel pour XY = I_N. Usage : python3 -I transporter.py cert.json N sortie.json"""
import json, sys
d = json.load(open(sys.argv[1])); d["N"] = int(sys.argv[2]); d["construction"] = f"transport de {sys.argv[1]}"
json.dump(d, open(sys.argv[3], "w"))
