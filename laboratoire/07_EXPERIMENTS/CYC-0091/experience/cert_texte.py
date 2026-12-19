"""Transcrit un certificat binaire de ns_cert en texte lisible.
Sommet s = i*n + j (niveau i, colonne j), z = n(r+1) ; couleurs 0, 1, 2.
Ligne : y | v | alpha (liste « sommet:couleur »). Le certificat affirme
sum y * sum_{h in H} h(x_alpha * S_v) = |H| * c * 1 modulo les monômes impropres.
Usage : python3 -B cert_texte.py certificat.bin > certificat.txt"""
import struct, sys
f = open(sys.argv[1], "rb")
K, R, P, D = struct.unpack("<4Q", f.read(32)); ny, = struct.unpack("<Q", f.read(8))
n = 2 * K + 1
print(f"# G_{{{K},{R}}}, p = {P}, degré {D}, {ny} lignes ; sommet (i,j) codé i*{n}+j, z = {n*(R+1)}")
for _ in range(ny):
    key, = struct.unpack("<Q", f.read(8)); v = f.read(1)[0]; y, = struct.unpack("<I", f.read(4))
    m = key >> 56
    a = [((key >> (8 * (6 - i))) & 0xFF) for i in range(m)]
    print(f"{y} | {v} | " + " ".join(f"{b//3}:{b%3}" for b in a))
