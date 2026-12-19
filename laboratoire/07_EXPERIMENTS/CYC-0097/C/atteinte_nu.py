"""nu(S) est-il atteint par max_z |D(z)| quand nu >= 3 ? Essai sur P(Z_m), n = 2 (exhaustif)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from itertools import product, combinations
from semirings import SR, D_of
from temoins import nu_and_width


def PZm(m):
    def mul(x, y):
        r = 0
        for i in range(m):
            if x >> i & 1:
                for j in range(m):
                    if y >> j & 1:
                        r |= 1 << ((i + j) % m)
        return r
    return SR(f"P(Z{m})", list(range(2 ** m)), lambda x, y: x | y, mul, 0, 1)


if __name__ == '__main__':
    for m in (4,):
        S = PZm(m)
        nu, w = nu_and_width(S)
        best = 0
        for z in product(S.E, repeat=4):
            best = max(best, len(D_of(S, 2, z)))
        print(f"{S.name}: nu={nu} largeur={w} max|D| (n=2, exhaustif) = {best}")
