"""CYC-0091, expérimentateur : relèvement sur Q d'un certificat de ns_cert (bonus de E1).

L'élimination de ns_cert est une suite déterministe d'opérations rationnelles (ordre des
lignes et des pivots fixé). Pour un premier « bon » (aucune annulation accidentelle), les
coefficients y extraits sont les réductions modulo p d'une même solution rationnelle. On
recolle plusieurs premiers par le théorème chinois, on reconstruit des fractions, puis on
REVÉRIFIE EXACTEMENT sur Q, avec des Fraction, que

    sum y * L(alpha, v) = c * e[vide],  c != 0,

en coordonnées d'orbites, avec une canonisation par force brute sur le groupe H d'ordre
2n*6 (rotations, réflexion, S3), indépendante des programmes C. Comme |H| est inversible
dans Q, c'est une réfutation de degré d sur Q (même argument que verif_cert.c).

Usage : python3 -B cert_rationnel.py cert_p1.bin cert_p2.bin ...
"""
import struct
import sys
from fractions import Fraction
from math import gcd, isqrt


def lire(fn):
    with open(fn, "rb") as f:
        K, R, P, D = struct.unpack("<4Q", f.read(32))
        ny, = struct.unpack("<Q", f.read(8))
        L = []
        for _ in range(ny):
            key, = struct.unpack("<Q", f.read(8))
            v = f.read(1)[0]
            y, = struct.unpack("<I", f.read(4))
            L.append((key, v, y))
    return (K, R, D), P, L


def crt(res, mods):
    x, M = 0, 1
    for r, m in zip(res, mods):
        t = ((r - x) * pow(M, -1, m)) % m
        x += M * t
        M *= m
    return x % M, M


def recons(a, M):
    """Reconstruction rationnelle : n/d = a mod M avec |n|, d <= sqrt(M/2)."""
    B = isqrt(M // 2)
    r0, r1, s0, s1 = M, a % M, 0, 1
    while r1 > B:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    if s1 == 0 or abs(s1) > B:
        return None
    if gcd(r1, abs(s1)) != 1:
        return None
    return Fraction(r1, s1)


def main():
    certs = [lire(fn) for fn in sys.argv[1:]]
    (K, R, D) = certs[0][0]
    assert all(c[0] == (K, R, D) for c in certs)
    supports = [[(k, v) for (k, v, _) in c[2]] for c in certs]
    if any(s != supports[0] for s in supports):
        print("SUPPORTS DIFFÉRENTS selon le premier : relèvement impossible tel quel")
        return 2
    mods = [c[1] for c in certs]
    Y = []
    for i, (k, v) in enumerate(supports[0]):
        a, M = crt([c[2][i][2] for c in certs], mods)
        q = recons(a, M)
        if q is None:
            print(f"reconstruction rationnelle impossible pour la ligne {i} (module {M.bit_length()} bits)")
            return 3
        Y.append((k, v, q))
    hmax = max(max(abs(q.numerator), q.denominator) for _, _, q in Y)
    print(f"G_{{{K},{R}}}, degré {D}, {len(Y)} lignes ; premiers {mods} ; hauteur max {hmax} ({hmax.bit_length()} bits)")
    # --- vérification exacte sur Q ---
    n = 2 * K + 1
    N = n * (R + 1) + 1
    z = N - 1

    def s(j, i):
        return i * n + (j % n)

    adj = set()
    for j in range(n):
        adj.add((s(j, 0), s(j + 1, 0)))
        for i in range(R):
            adj.add((s(j, i), s(j + 1, i + 1)))
            adj.add((s(j + 1, i), s(j, i + 1)))
        adj.add((z, s(j, R)))
    adj |= {(b, a) for (a, b) in adj}
    perms = [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]
    H = []
    for t in range(n):
        for fl in (0, 1):
            g = [0] * N
            for i in range(R + 1):
                for j in range(n):
                    g[s(j, i)] = s((t - j) if fl else (t + j), i)
            g[z] = z
            assert all((g[a], g[b]) in adj for (a, b) in adj)
            for pc in perms:
                H.append((g, pc))

    def canon(pairs):
        best = None
        for g, pc in H:
            k = tuple(sorted(g[v] * 3 + pc[a] for v, a in pairs))
            if best is None or k < best:
                best = k
        return best

    acc = {}
    for key, v, y in Y:
        m = key >> 56
        pairs = [(((key >> (8 * (6 - i))) & 0xFF) // 3, ((key >> (8 * (6 - i))) & 0xFF) % 3) for i in range(m)]
        dom = {u for u, _ in pairs}
        assert v not in dom and m <= D - 1
        assert all(not ((u, w) in adj and a == b) for (u, a) in pairs for (w, b) in pairs)
        c0 = canon(pairs)
        acc[c0] = acc.get(c0, 0) - y
        for a in range(3):
            if any((u, v) in adj and b == a for (u, b) in pairs):
                continue
            c1 = canon(pairs + [(v, a)])
            acc[c1] = acc.get(c1, 0) + y
    c = acc.get((), 0)
    autres = sum(1 for k, val in acc.items() if k != () and val != 0)
    print(f"vérification exacte sur Q : orbites touchées {len(acc)}, coordonnées non vides non nulles {autres}, coefficient de e[vide] = {c}")
    # --- vérification terme à terme sur Z (sans orbites) : F = sum y sum_h h(x_alpha) S_{h(v)} ---
    coef = {}
    nimp = 0
    for key, v, y in Y:
        m = key >> 56
        base0 = [((key >> (8 * (6 - i))) & 0xFF) for i in range(m)]
        for g, pc in H:
            base = [g[b // 3] * 3 + pc[b % 3] for b in base0]
            w = g[v]
            for mono, cc in [(tuple(sorted(base + [w * 3 + a])), y) for a in range(3)] + [(tuple(sorted(base)), -y)]:
                vs = [x // 3 for x in mono]
                col = {x // 3: x % 3 for x in mono}
                if len(set(vs)) != len(vs) or any((a, b) in adj and col[a] == col[b] for a in col for b in col if a < b):
                    nimp += 1
                    continue
                coef[mono] = coef.get(mono, 0) + cc
    autres2 = sum(1 for mono, val in coef.items() if mono != () and val != 0)
    print(f"vérification terme à terme sur Q : {len(coef)} monômes propres, {nimp} termes impropres écartés, "
          f"{autres2} monômes propres non constants non nuls, coefficient de 1 = {coef.get((), 0)} (|H| = {len(H)})")
    if len(sys.argv) > 1 and Y:
        with open(sys.argv[1].rsplit('/', 1)[0] + f"/cert_G{K}{R}_Q_d{D}.txt", "w") as out:
            out.write(f"# G_{{{K},{R}}}, certificat rationnel de degré {D} : y | v | alpha (sommet:couleur), sommet (i,j) = i*{n}+j, z = {z}\n")
            for key, v, y in Y:
                m = key >> 56
                out.write(f"{y} | {v} | " + " ".join(f"{((key >> (8 * (6 - i))) & 0xFF)//3}:{((key >> (8 * (6 - i))) & 0xFF)%3}" for i in range(m)) + "\n")
    if autres == 0 and c != 0 and autres2 == 0:
        dens = 1
        for _, _, q in Y:
            dens = dens * q.denominator // gcd(dens, q.denominator)
        print(f"VERDICT : réfutation de degré {D} sur Q (dénominateur commun {dens}, facteurs à éviter pour la réduction modulo p)")
        return 0
    print("VERDICT : échec de la vérification sur Q")
    return 1


if __name__ == "__main__":
    sys.exit(main())
