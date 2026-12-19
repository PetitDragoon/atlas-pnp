"""CYC-0091, expérimentateur, E1 : vérification TERME À TERME, sans réduction par symétrie,
d'un certificat de ns_cert.

On développe explicitement le polynôme
    F = sum_{(alpha, v, y)} y * sum_{h in H} h(x_alpha) * S_{h(v)},  S_w = x_{w,0} + x_{w,1} + x_{w,2} - 1,
monôme par monôme dans F_p[x] (aucune canonisation, aucune orbite), avec h parcourant les
|H| = 2n * 6 éléments (rotations, réflexion, permutations des couleurs ; p > 3).
Chaque monôme produit est multilinéaire (v hors du domaine d'alpha). On sépare :
  - les monômes IMPROPRES (deux couleurs sur un sommet : multiple de (U) ; même couleur aux deux
    bouts d'une arête : multiple de (A)), de degré <= d ; ils sont dans l'idéal au degré <= d ;
  - les monômes propres : on vérifie qu'ils ont tous un coefficient nul, sauf le monôme 1.
Alors F - (partie impropre) = c, c != 0, donc c^{-1} * (sum_w G_w S_w - partie impropre) = 1 est
une réfutation de degré <= d au codage booléen (les axiomes (B) ne servent pas).

Usage : python3 -B verif_explicite.py certificat.bin
"""
import struct
import sys


def main():
    f = open(sys.argv[1], "rb")
    K, R, P, D = struct.unpack("<4Q", f.read(32))
    ny, = struct.unpack("<Q", f.read(8))
    rows = []
    for _ in range(ny):
        key, = struct.unpack("<Q", f.read(8))
        v = f.read(1)[0]
        y, = struct.unpack("<I", f.read(4))
        m = key >> 56
        rows.append(([((key >> (8 * (6 - i))) & 0xFF) for i in range(m)], v, y))
    assert P > 3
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
    H = []
    for t in range(n):
        for fl in (0, 1):
            g = [0] * N
            for i in range(R + 1):
                for j in range(n):
                    g[s(j, i)] = s((t - j) if fl else (t + j), i)
            g[z] = z
            assert all((g[a], g[b]) in adj for (a, b) in adj)
            for pc in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
                H.append((g, pc))
    coef = {}
    nimp = 0
    degmax = 0
    for (alpha, v, y) in rows:
        for (g, pc) in H:
            base = [g[b // 3] * 3 + pc[b % 3] for b in alpha]
            w = g[v]
            terms = [(tuple(sorted(base + [w * 3 + a])), y) for a in range(3)] + [(tuple(sorted(base)), P - y)]
            for mono, c in terms:
                degmax = max(degmax, len(mono))
                vs = [x // 3 for x in mono]
                col = {}
                propre = len(set(vs)) == len(vs)
                if propre:
                    for x in mono:
                        col[x // 3] = x % 3
                    propre = not any((a, b) in adj and col[a] == col[b] for a in col for b in col if a < b)
                if not propre:
                    nimp += 1
                    continue
                coef[mono] = (coef.get(mono, 0) + c) % P
    autres = sum(1 for mono, c in coef.items() if mono != () and c)
    c0 = coef.get((), 0)
    print(f"G_{{{K},{R}}}, p={P}, {ny} lignes x |H|={len(H)} : {len(coef)} monômes propres distincts, "
          f"{nimp} termes impropres écartés (dans l'idéal), degré max {degmax}")
    print(f"monômes propres non constants de coefficient non nul : {autres} ; coefficient de 1 : {c0}")
    ok = autres == 0 and c0 != 0 and degmax <= D
    print("VERDICT : " + (f"identité vérifiée terme à terme, réfutation de degré <= {D} sur F_{P}" if ok else "ÉCHEC"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
