"""O2 · Influences des symétries bloc-symétriques et des majorités signées (CYC-0082, explorateur B).
Les influences d'une fonction bloc-symétrique se calculent sur la table réduite : pour une coordonnée du
bloc 1, Inf^(p) = sum_{k1,k2} C(s1-1,k1) C(s2,k2) p^{k1+k2} (1-p)^{n-1-k1-k2} [g(k1,k2) != g(k1+1,k2)].
    python3 -B influences_blocs.py
"""
from math import comb
import blocs as B, majorites_signees as MS


def infl(g, s1, s2, p):
    n = s1 + s2
    w = lambda k: p ** k * (1 - p) ** (n - 1 - k)
    i1 = sum(comb(s1 - 1, a) * comb(s2, b) * w(a + b) for a in range(s1) for b in range(s2 + 1) if g[a][b] != g[a + 1][b])
    i2 = sum(comb(s1, a) * comb(s2 - 1, b) * w(a + b) for a in range(s1 + 1) for b in range(s2) if g[a][b] != g[a][b + 1])
    return i1, i2


def shapley(g, s1, s2):
    n = s1 + s2
    w = lambda k: 1 / (n * comb(n - 1, k))       # int_0^1 p^k (1-p)^{n-1-k} dp
    i1 = sum(comb(s1 - 1, a) * comb(s2, b) * w(a + b) for a in range(s1) for b in range(s2 + 1) if g[a][b] != g[a + 1][b])
    i2 = sum(comb(s1, a) * comb(s2 - 1, b) * w(a + b) for a in range(s1 + 1) for b in range(s2) if g[a][b] != g[a][b + 1])
    return i1, i2


if __name__ == "__main__":
    cas = []
    for s1, s2 in ((4, 5), (6, 7)):
        st, g, _, _ = B.cherche(s1, s2)
        cas.append((f"bloc ({s1},{s2}) trouvé par SAT", g, s1, s2))
    for a, b in ((6, 3), (5, 4), (6, 5)):
        cas.append((f"majorité signée L({a},{b})", MS.table(a, b), a, b))
    for nom, g, s1, s2 in cas:
        u = infl(g, s1, s2, 0.5)
        ph = shapley(g, s1, s2)
        print(f"{nom}, arité {s1 + s2} : Inf uniformes (bloc 1, bloc 2) = ({u[0]:.4f}, {u[1]:.4f}) ; "
              f"Shapley = ({ph[0]:.4f}, {ph[1]:.4f}) ; Inf^(0.3) = {tuple(round(x, 4) for x in infl(g, s1, s2, 0.3))}")
