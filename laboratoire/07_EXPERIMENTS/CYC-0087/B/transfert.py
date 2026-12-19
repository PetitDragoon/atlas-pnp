# CYC-0087, explorateur B : vérification exacte (sur Q, fractions) des deux lemmes du transfert.
#  (T1) Pour la fenêtre Gamma_m = {z} U colonne m U colonne m+1 (un cycle impair de longueur 2r+3),
#       K_m + K_{m+1} appartient à l'idéal de P(Gamma_m) en degré 3, et W(Gamma_m) -+ K appartient aussi.
#  (T2) K prend, sur tous les états (c_z = 0, c(m,r) != 0), des valeurs multiples impairs de 3.
#  (T3) D_col(r) : degré NS exact sur Q de P({z} U colonne) U {K}.
import sys
from colonne import poly_K, ns_degre, valeurs_K

def fenetre(r):
    # sommets : (m,i) -> i, (m+1,i) -> r+1+i, z -> 2r+2 ; arêtes de Gamma_m
    a = lambda i: i; b = lambda i: r+1+i; z = 2*r+2
    E = [(a(0), b(0))] + [(a(i), b(i+1)) for i in range(r)] + [(b(i), a(i+1)) for i in range(r)]
    E += [(z, a(r)), (z, b(r))]
    return 2*r+3, E, a, b, z

def somme(*ps):
    out = {}
    for c0, p in ps:
        for m, c in p.items(): out[m] = out.get(m, 0) + c0*c
    return {m: c for m, c in out.items() if c}

def W_cycle(seq):
    poly = {}
    for i in range(len(seq)):
        u, v = seq[i], seq[(i+1) % len(seq)]
        for c in range(3):
            for (x, cx, y, cy, sg) in ((u, c, v, (c+1) % 3, 1), (v, c, u, (c+1) % 3, -1)):
                mm = frozenset([(x, cx), (y, cy)]); poly[mm] = poly.get(mm, 0) + sg
    return {m: c for m, c in poly.items() if c}

if __name__ == '__main__':
    rmax = int(sys.argv[1])
    for r in range(1, rmax+1):
        nv, E, a, b, z = fenetre(r)
        Km = poly_K(r, lambda i, c: (a(i), c), lambda c: (z, c))
        Km1 = poly_K(r, lambda i, c: (b(i), c), lambda c: (z, c))
        u = [a(i) if i % 2 == 0 else b(i) for i in range(r+1)]
        v = [b(i) if i % 2 == 0 else a(i) for i in range(r+1)]
        W = W_cycle([z] + u[::-1] + v)
        res = {}
        for nom, cible in (("K_m + K_{m+1}", somme((1, Km), (1, Km1))),
                           ("W - K_m", somme((1, W), (-1, Km))), ("W + K_m", somme((1, W), (1, Km))),
                           ("W - K_{m+1}", somme((1, W), (-1, Km1))), ("W + K_{m+1}", somme((1, W), (1, Km1)))):
            res[nom] = ns_degre(nv, E, [], 3, p=0, cible=cible)
        print(f"r={r} : degré d'appartenance (<= 3 ou None) : " + ", ".join(f"{k} -> {v}" for k, v in res.items()), flush=True)
        print(f"      valeurs de K sur les états : {valeurs_K(r)}", flush=True)
    for r in (1, 2):
        nv = r+2; zz = r+1
        K = poly_K(r, lambda i, c: (i, c), lambda c: (zz, c))
        print(f"D_col({r}) sur Q exact =", ns_degre(nv, [(zz, r)], [K], 5, p=0), flush=True)
