# CYC-0087, explorateur B : D_col(r) exact (étape finale « colonne ») pour r <= rmax, sur F_p (p grand) et sur Q pour r petit.
import sys
from colonne import poly_K, ns_degre
rmax, dmax = int(sys.argv[1]), int(sys.argv[2])
for r in range(1, rmax+1):
    nv = r+2; zz = r+1
    K = poly_K(r, lambda i, c: (i, c), lambda c: (zz, c))
    dp = ns_degre(nv, [(zz, r)], [K], dmax)
    dq = ns_degre(nv, [(zz, r)], [K], dmax, p=0) if r <= 3 else 'non calculé'
    print(f"D_col({r}) : F_1000003 -> {dp}, Q -> {dq}", flush=True)
