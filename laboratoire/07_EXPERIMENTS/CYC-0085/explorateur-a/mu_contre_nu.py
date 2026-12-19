"""CYC-0085, explorateur A : loi mu_s des circuits tirés au hasard contre nu (n = 4).

mu_s : s portes tirées indépendamment ; la porte i lit deux nœuds uniformes parmi
les n + 2 sources (0, 1, x_1..x_n) et les i - 1 portes précédentes, et applique
l'une des 16 fonctions de B2 ; la sortie est la dernière porte. Simulation
(graine fixe), donc estimation : ce n'est pas nu. On compare, pour le profil de
degrés 2 et 3 (10 bits à n = 4), la distance à l'uniforme sous mu_s (estimée) et
sous nu = uniforme sur E_s (exacte, tableau couts_n4.bin), ainsi que la masse
« une variable inessentielle ». Le bruit d'échantillonnage sur la distance est
indiqué par la même statistique calculée sur des tirages uniformes.
"""
import random
import array
import sys

n = 4
N = 1 << n
FULL = (1 << N) - 1
Ssets = [S for S in range(N) if bin(S).count('1') in (2, 3)]


def profil(F):
    v = 0
    for k, S in enumerate(Ssets):
        s = 0
        sub = S
        while True:
            s ^= (F >> sub) & 1
            if sub == 0:
                break
            sub = (sub - 1) & S
        v |= s << k
    return v


def ess(F):
    m = 0
    for i in range(n):
        for x in range(N):
            if not (x >> i) & 1 and ((F >> x) & 1) != ((F >> (x | (1 << i))) & 1):
                m |= 1 << i
                break
    return m


XS = []
for i in range(n):
    t = 0
    for x in range(N):
        if (x >> i) & 1:
            t |= 1 << x
    XS.append(t)
SOURCES = [0, FULL] + XS


def porte(g, u, v):
    # g sur 4 bits : sortie pour (a, b) = (0,0), (0,1), (1,0), (1,1)
    r = 0
    if g & 1:
        r |= ~u & ~v
    if g & 2:
        r |= ~u & v
    if g & 4:
        r |= u & ~v
    if g & 8:
        r |= u & v
    return r & FULL


def tirer(s, rng):
    nodes = list(SOURCES)
    for _ in range(s):
        u = nodes[rng.randrange(len(nodes))]
        v = nodes[rng.randrange(len(nodes))]
        nodes.append(porte(rng.randrange(16), u, v))
    return nodes[-1]


def tv_empirique(cnt, total, Q):
    return 0.5 * sum(abs(cnt.get(y, 0) / total - 1 / Q) for y in range(Q))


def main():
    C = array.array('b')
    with open(sys.argv[1], 'rb') as fh:
        C.frombytes(fh.read())
    rng = random.Random(20261204)
    T = 200000
    Q = 1 << len(Ssets)
    PROF = [profil(F) for F in range(1 << N)]
    ESS = [ess(F) for F in range(1 << N)]
    # bruit : tirages uniformes sur toutes les fonctions
    cnt = {}
    for _ in range(T):
        F = rng.randrange(1 << N)
        cnt[PROF[F]] = cnt.get(PROF[F], 0) + 1
    print(f"bruit (tirages uniformes, {T}) : TV estimée {tv_empirique(cnt, T, Q):.4f}")
    for s in [4, 6, 7, 10, 20, 40]:
        cnt = {}
        iness = 0
        for _ in range(T):
            F = tirer(s, rng)
            cnt[PROF[F]] = cnt.get(PROF[F], 0) + 1
            iness += ESS[F] != (1 << n) - 1
        j = min(s, 7)
        E = [F for F in range(1 << N) if C[F] <= j]
        cn = {}
        for F in E:
            cn[PROF[F]] = cn.get(PROF[F], 0) + 1
        tvn = tv_empirique(cn, len(E), Q)
        inn = sum(1 for F in E if ESS[F] != (1 << n) - 1) / len(E)
        print(f"s={s}: mu_s : TV profil ~ {tv_empirique(cnt, T, Q):.4f}, "
              f"mu(une inessentielle) ~ {iness / T:.4f} | nu sur E_{j} : TV profil = {tvn:.4f}, "
              f"nu(une inessentielle) = {inn:.4f}")


if __name__ == '__main__':
    main()
