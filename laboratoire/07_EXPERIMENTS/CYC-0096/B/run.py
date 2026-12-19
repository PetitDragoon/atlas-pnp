"""CYC-0096, B : D_F(T) exact pour un témoin et un corps, avec certificat et témoin dual vérifiés.
Usage : python3 -B run.py TEMOIN CORPS [jmax] [--blocs] [--r=3]
  TEMOIN in I3 W Wc S U3 W4 W5 I2 ; CORPS : Q ou un premier p.
Écrit sorties/TEMOIN_CORPS.cert (certificat) et .dual (témoin dual)."""
import os
import sys
import time
import ns2

def ecrire(fn, pb, data, kind):
    with open(fn, "w") as f:
        f.write("# %s ; dims=%s ; T=%s\n" % (kind, pb.dims, sorted(pb.T.items())))
        f.write("# variables : index -> (mode t, indice a, terme i) : %s\n" % sorted((v, k) for k, v in pb.var.items()))
        if kind == "certificat":
            for al in sorted(data):
                for m in sorted(data[al]):
                    f.write("%s\t%s\t%s\n" % (",".join(map(str, al)), ",".join(map(str, m)), data[al][m]))
        else:
            for mu in sorted(data):
                f.write("%s\t%s\n" % (",".join(map(str, mu)), data[mu]))

def main():
    nom, ks = sys.argv[1], sys.argv[2]
    jmax = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 4
    fine = "--blocs" not in sys.argv
    r = 2
    for a in sys.argv:
        if a.startswith("--r="):
            r = int(a[4:])
    K = ns2.corps(ks)
    dims, T = ns2.temoin(nom)
    pb = ns2.Probleme(dims, T, graduation_fine=fine, r=r)
    d = pb.d
    os.makedirs("sorties", exist_ok=True)
    suff = "" if r == 2 else "_r%d" % r
    t0 = time.time()
    print("témoin %s dims %s corps %s ; r = %d termes ; %d variables ; %d poids de graduation" % (nom, dims, K.nom, r, pb.nv, len(pb.W)))
    jstar = None
    for j in range(2, jmax + 1):
        t1 = time.time()
        cert, nc, nl = ns2.primal(pb, j, K)
        print("  P_%d (degré <= %d) : %d colonnes, %d lignes, %s, %.2fs" % (j, j * d, nc, nl, "RÉSOLUBLE" if cert else "incompatible", time.time() - t1))
        if cert:
            jstar = j
            break
    if jstar is None:
        print("  aucun certificat jusqu'au degré %d" % (jmax * d))
        print("TEMPS %.2f" % (time.time() - t0))
        return
    D = jstar * d
    t1 = time.time()
    ok, dm = ns2.verifier_certificat(pb, cert, K, D)
    nterm = sum(len(g) for g in cert.values())
    dens = ""
    if K.p == 0:
        from math import lcm
        den = 1
        for g in cert.values():
            for c in g.values():
                den = lcm(den, c.denominator)
        dens = " ; dénominateur commun %d" % den
    print("  certificat : %d termes, degré max %d, vérifié par développement : %s%s (%.2fs)" % (nterm, dm, ok, dens, time.time() - t1))
    ecrire("sorties/%s_%s%s.cert" % (nom, ks, suff), pb, cert, "certificat")
    # minorant : témoin dual pour Q_{jstar-1}, vérifié en force brute au degré D-1
    t1 = time.time()
    L, nmon, neq = ns2.dual(pb, jstar - 1, K)
    if L is None:
        print("  ERREUR : dual introuvable")
    else:
        ok2, nchk = ns2.verifier_dual(pb, L, K, D - 1)
        dens = ""
        if K.p == 0:
            from math import lcm
            den = 1
            for c in L.values():
                den = lcm(den, c.denominator)
            dens = " ; dénominateur commun %d" % den
        print("  témoin dual (Q_%d) : support %d monômes ; vérifié par force brute sur %d produits m*f, deg m <= %d : %s%s (%.2fs)" % (jstar - 1, len(L), nchk, D - 1 - d, ok2, dens, time.time() - t1))
        ecrire("sorties/%s_%s%s.dual" % (nom, ks, suff), pb, L, "dual")
    print("RESULTAT %s %s D=%d (multiplicateurs %d)" % (nom, K.nom, D, D - d))
    print("TEMPS %.2f" % (time.time() - t0))

main()
