"""CYC-0091, expérimentateur, E3 : test linéaire Q1-d de C.

Pour chaque face orientée Q, f_Q = sum_{(u->v) côté de Q} sigma_{u->v} - 2, avec
sigma_{u->v} = sum_a x_{u,a} x_{v,a+1}. Les 2|E| formes sigma_{u->v} sont linéairement
indépendantes (supports de monômes disjoints) et indépendantes des constantes.
On cherche les lambda dans F^faces tels que sum lambda_Q f_Q soit une constante modulo
les relations de degré 2 sigma_e + sigma_{-e} = 1, c'est-à-dire tels que, pour chaque arête
{u,v}, le coefficient de sigma_{u->v} égale celui de sigma_{v->u}. On calcule la dimension
de cet espace sur F_p (rang d'une matrice |E| x |faces|), et, pour une base, la constante
obtenue (sum_e mu_e - 2 sum lambda_Q, mu_e le coefficient commun).

Usage : python3 -B e3_q1d.py [kmax rmax]   (par défaut 4 4)
"""
import sys
from faces import faces, cotes_orientes


def noyau(M, ncols, p):
    """Base du noyau de M (liste de lignes, dict col -> val) sur F_p."""
    rows = [dict(r) for r in M]
    piv = {}  # col -> ligne réduite (pivot normalisé à 1)
    for r in rows:
        r = {c: v % p for c, v in r.items() if v % p}
        # réduction par les pivots existants
        changed = True
        while changed:
            changed = False
            for c in list(r):
                if c in piv and r.get(c, 0):
                    f = r[c]
                    for cc, vv in piv[c].items():
                        r[cc] = (r.get(cc, 0) - f * vv) % p
                        if r[cc] == 0:
                            del r[cc]
                    changed = True
                    break
        if r:
            c0 = min(r)
            inv = pow(r[c0], p - 2, p)
            r = {c: v * inv % p for c, v in r.items()}
            # réduction des anciens pivots par le nouveau (forme échelonnée réduite)
            for c, pr in piv.items():
                if pr.get(c0, 0):
                    f = pr[c0]
                    for cc, vv in r.items():
                        pr[cc] = (pr.get(cc, 0) - f * vv) % p
                        if pr[cc] == 0:
                            del pr[cc]
            piv[c0] = r
    libres = [c for c in range(ncols) if c not in piv]
    base = []
    for fcol in libres:
        x = [0] * ncols
        x[fcol] = 1
        for c, pr in piv.items():
            x[c] = (-pr.get(fcol, 0)) % p
        base.append(x)
    return len(piv), base


def test(k, r, p):
    n, N, E, F = faces(k, r)
    nf = len(F)
    # coefficient de sigma_{u->v} : somme des lambda_Q des faces qui parcourent u->v
    par = {}
    for q, (_, _, _, cyc) in enumerate(F):
        for (u, v) in cotes_orientes(cyc):
            par.setdefault((u, v), []).append(q)
    M = []
    for (a, b) in E:
        row = {}
        for q in par.get((a, b), []):
            row[q] = row.get(q, 0) + 1
        for q in par.get((b, a), []):
            row[q] = row.get(q, 0) - 1
        M.append(row)
    rang, base = noyau(M, nf, p)
    assert rang + len(base) == nf
    for lam in base:  # contrôle : chaque vecteur de base annule toutes les lignes
        assert all(sum(v * lam[q] for q, v in row.items()) % p == 0 for row in M)
    consts = []
    for lam in base:
        mu = 0
        for (a, b) in E:
            mu += sum(lam[q] for q in par.get((a, b), []))
        consts.append((mu - 2 * sum(lam)) % p)
    coh = sum(1 for (a, b) in E if len(par.get((a, b), [])) == 1)
    return nf, len(E), rang, len(base), consts, coh


def main():
    kmax = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    rmax = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    print("| (k,r) | faces | arêtes | cohérentes = n(2r-1) ? | dim F_2 (constante) | dim F_3 | dim F_5 |")
    print("|---|---|---|---|---|---|---|")
    for k in range(1, kmax + 1):
        for r in range(1, rmax + 1):
            res = {p: test(k, r, p) for p in (2, 3, 5)}
            nf, ne, _, _, _, coh = res[2]
            n = 2 * k + 1
            c2 = res[2][4]
            print(f"| ({k},{r}) | {nf} | {ne} | {coh} = {n*(2*r-1)} {'oui' if coh == n*(2*r-1) else 'NON'} | "
                  f"{res[2][3]} ({', '.join(map(str, c2)) or '-'}) | {res[3][3]} | {res[5][3]} |")


if __name__ == "__main__":
    main()
