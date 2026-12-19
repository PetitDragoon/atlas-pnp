"""CYC-0087, rédacteur : certificat explicite de y_A + y_B - 1 (idée 4 de C) et réfutation composée.

Pour r = 1, 2 : extrait sur Q un certificat de y_A + y_B - 1 dans I_{r+2}(P(fenêtre)) (dloc.py donne
d_loc(r) = r + 2), vérifie qu'il est à coefficients entiers, puis compose, dans G_{k,r} :
  2 y_0 - 1 = sum_m (-1)^m (y_m + y_{m+1} - 1)            (n impair)
  1 = (2 y_0 - 1)(2 y_0 - 1) - 4 (y_0^2 - y_0)
et vérifie l'identité exacte dans Z[x], de degré <= 2r + 4.  Une identité entière vaut sur tout corps,
en particulier sur F_3, où les voies de l'enroulement (A, B) sont vides.
Usage : python3 -B dloc_certificat.py
"""
import time
from fractions import Fraction
from outils import var, mono, padd, pmul, Graphe
from dloc import bipartition, systeme
from dcol_certificat import certificat_appartenance, completer, somme, deg_t


def y_tuple(r, col, z, cote):
    y = {}
    for cz in range(3):
        for c in __import__('itertools').product(range(3), repeat=r + 1):
            if c[r] == cz:
                continue
            if cote[tuple((ci - cz) % 3 for ci in c)] == 0:
                y[mono(var(z, cz), *[var(col[i], c[i]) for i in range(r + 1)])] = 1
    return y


def main():
    tout = True
    t0 = time.time()
    for r in (1, 2):
        cote, _, _, _ = bipartition(r)
        nv, z, A, B, E = systeme(r)
        cible = padd(padd(y_tuple(r, A, z, cote), y_tuple(r, B, z, cote)), {(): -1})
        T = certificat_appartenance(nv, [tuple(e) for e in E], [], cible, r + 2)
        ent = all(Fraction(c).denominator == 1 for c, _, _ in T)
        ok = somme(T, []) == cible and all(deg_t(t, []) <= r + 2 for t in T)
        print(f"r={r} : y_A + y_B - 1 dans I_{r + 2} : certificat de {len(T)} termes, vérifié {ok}, "
              f"coefficients entiers {ent}", flush=True)
        tout &= ok and ent
        with open(f"sorties/certificat_yloc_r{r}.txt", "w") as f:
            f.write(f"# r={r} : A_i -> {A}, B_i -> {B}, z -> {z} ; terme = (coef, monôme, axiome)\n")
            for t in T:
                f.write(f"{t[0]}\t{t[1]}\t{t[2]}\n")
        for k in ((1, 2, 3, 5) if r == 1 else (1, 2, 3)):
            t1 = time.time()
            G = Graphe(2 * k + 1, r)
            Eg = G.E
            C2 = []
            for m in range(G.n):
                loc = {A[i]: G.som(m, i) for i in range(r + 1)}
                loc.update({B[i]: G.som(m + 1, i) for i in range(r + 1)})
                loc[z] = G.z
                sg = (-1) ** m
                for (c, mm, ax) in T:
                    mg = [(loc[w], col) for (w, col) in mm]
                    if ax[0] == 'S':
                        axg = ('S', loc[ax[1]])
                    elif ax[0] == 'A':
                        axg = ('A', loc[ax[1]], loc[ax[2]], ax[3])
                    elif ax[0] == 'U':
                        axg = ('U', loc[ax[1]], ax[2], ax[3])
                    else:
                        axg = ('B', loc[ax[1]], ax[2])
                    C2.append((sg * c, mg, axg))
            col0 = [G.som(0, i) for i in range(r + 1)]
            y0 = y_tuple(r, col0, G.z, cote)
            fac = padd({m: 2 * c for m, c in y0.items()}, {(): -1})     # 2 y_0 - 1
            Tg = []
            for mu, c in fac.items():
                mlist = [(x // 3, x % 3) for x in mu]
                for (c2, m2, ax) in C2:
                    Tg.append((c * c2, mlist + m2, ax))
            y2 = padd(pmul(y0, y0), y0, -1)                                 # y_0^2 - y_0
            Ty = completer([], [], y2, Eg)
            Tg += [(-4 * c, m, ax) for (c, m, ax) in Ty]
            tot = somme(Tg, [])
            okid = tot == {(): 1}
            dm = max(deg_t(t, []) for t in Tg)
            okA = all(G.adj(t[2][1], t[2][2]) for t in Tg if t[2][0] == 'A')
            ent = all(Fraction(t[0]).denominator == 1 for t in Tg)
            tout &= okid and dm <= 2 * r + 4 and okA and ent
            print(f"  G_({k},{r}) : réfutation entière composée : {len(Tg)} termes ; somme = 1 dans Z[x] : {okid} ; "
                  f"degré {dm} (<= 2r+4 = {2 * r + 4}) ; arêtes {okA} ; entiers {ent}  [{time.time() - t1:.1f} s]",
                  flush=True)
    print("TOUT VRAI" if tout else "ÉCHEC", f"[{time.time() - t0:.1f} s]")


if __name__ == "__main__":
    main()
