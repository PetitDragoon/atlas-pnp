"""CYC-0096, B : transport d'un certificat par regroupement de modes et application linéaire.

Lemme (vérifié ici sur des cas) : si T' = (A_1 x ... x A_d')(T regroupé selon une partition
G_1, ..., G_d' des modes), la substitution V'^{(s)}_{b,i} -> sum A_s[b, a_{G_s}] prod_{t in G_s} V^{(t)}_{a_t,i}
envoie f'_beta sur sum_alpha (prod_s A_s[beta_s, alpha_{G_s}]) f_alpha. Un certificat de T' de degré
k d' devient un certificat de T de degré k d (multiplicateurs de bidegré (c0, c1), c0 + c1 <= k - 1).
Donc D_F(T)/d <= D_F(T')/d'.

Le script lit un certificat de T' (sorties/*.cert), construit celui de T, et le VÉRIFIE par
développement complet (ns2.verifier_certificat).

Usage : python3 -B restriction.py CAS CORPS     CAS in S_depuis_I3, U3_depuis_I3, W4_depuis_W, Wc_depuis_W
"""
import sys
import ns2


def lire_cert(fn, K):
    cert = {}
    for line in open(fn):
        if line.startswith("#"):
            continue
        a, m, c = line.split()
        c = ns2.Fraction(c) if K.p == 0 else int(c)
        cert.setdefault(tuple(map(int, a.split(","))), {})[tuple(map(int, m.split(",")))] = K.norm(c)
    return cert


def pmul(P, Q, K):
    R = {}
    for m, a in P.items():
        for n, b in Q.items():
            mu = tuple(x + y for x, y in zip(m, n))
            R[mu] = K.norm(R.get(mu, 0) + a * b)
    return {m: c for m, c in R.items() if not K.zero(c)}


def transporter(pbT, pbTp, groupes, A, certp, K):
    """A[s] : dict (b, tuple des a_t pour t in G_s) -> coef."""
    nv = pbT.nv
    sigma = {}
    for (s, b, i), v in pbTp.var.items():
        P = {}
        for (bb, ag), c in A[s].items():
            if bb != b or c == 0:
                continue
            m = [0] * nv
            for t, a in zip(groupes[s], ag):
                m[pbT.var[(t, a, i)]] += 1
            m = tuple(m)
            P[m] = K.norm(P.get(m, 0) + c)
        sigma[v] = P
    un = {tuple([0] * nv): K.norm(1)}
    cert = {}
    for beta, g in certp.items():
        # sigma(g'_beta)
        Sg = {}
        for mp, c in g.items():
            P = dict(un)
            for v, ex in enumerate(mp):
                for _ in range(ex):
                    P = pmul(P, sigma[v], K)
            for m, cc in P.items():
                Sg[m] = K.norm(Sg.get(m, 0) + c * cc)
        # coefficient prod_s A_s[beta_s, alpha_{G_s}]
        for alpha in pbT.alphas:
            coef = 1
            for s, G in enumerate(groupes):
                coef *= A[s].get((beta[s], tuple(alpha[t] for t in G)), 0)
                if coef == 0:
                    break
            if coef == 0:
                continue
            ga = cert.setdefault(alpha, {})
            for m, cc in Sg.items():
                ga[m] = K.norm(ga.get(m, 0) + coef * cc)
    for alpha in list(cert):
        cert[alpha] = {m: c for m, c in cert[alpha].items() if not K.zero(c)}
    return cert


def cas(nom):
    if nom == "S_depuis_I3":
        # aplatissement (12|3) de S, lignes 00, 01, 11 : B = [[1,0,1],[0,0,1],[0,1,1]], det = -1
        # A_1 sélectionne ces lignes ; A_2 = (B^{-1})^T, entière.
        rows = [(0, 0), (0, 1), (1, 1)]
        A1 = {(b, rows[b]): 1 for b in range(3)}
        Binv = [[1, -1, 0], [0, -1, 1], [0, 1, 0]]  # B^{-1} ; l image est contrôlée plus bas
        A2 = {(c, (a,)): Binv[a][c] for c in range(3) for a in range(3)}
        return "S", "I3", [[0, 1], [2]], [A1, A2]
    if nom == "U3_depuis_I3":
        A1 = {(b, (b,)): 1 for b in range(3)}
        A2 = {(c, (c, c)): 1 for c in range(3)}
        return "U3", "I3", [[0], [1, 2]], [A1, A2]
    if nom == "W4_depuis_W":
        A1 = {(b, (b,)): 1 for b in range(2)}
        A3 = {(c, (c, 0)): 1 for c in range(2)}  # contraction du mode 4 par e_1^*
        return "W4", "W", [[0], [1], [2, 3]], [A1, A1, A3]
    if nom == "Wc_depuis_W":
        A = {(b, (b,)): 1 for b in range(2)}
        return "Wc", "W", [[0], [1], [2]], [A, A, A]
    raise ValueError(nom)


def main():
    nom, ks = sys.argv[1], sys.argv[2]
    K = ns2.corps(ks)
    nT, nTp, groupes, A = cas(nom)
    dT, TT = ns2.temoin(nT)
    dTp, TTp = ns2.temoin(nTp)
    # contrôle : T' = (A_1 x ... ) T regroupé
    img = {}
    pbT = ns2.Probleme(dT, TT)
    for alpha, c in TT.items():
        for beta in ns2.Probleme(dTp, TTp).alphas:
            coef = 1
            for s, G in enumerate(groupes):
                coef *= A[s].get((beta[s], tuple(alpha[t] for t in G)), 0)
            if coef:
                img[beta] = img.get(beta, 0) + coef * c
    img = {k: v for k, v in img.items() if v}
    assert img == TTp, ("image incorrecte", img, TTp)
    pbTp = ns2.Probleme(dTp, TTp)
    certp = lire_cert("sorties/%s_%s.cert" % (nTp, ks), K)
    Dp = max(sum(m) for g in certp.values() for m in g) + pbTp.d
    k = Dp // pbTp.d
    cert = transporter(pbT, pbTp, groupes, A, certp, K)
    ok, dm = ns2.verifier_certificat(pbT, cert, K, k * pbT.d)
    integ = ""
    if K.p == 0:
        integ = " ; coefficients entiers : %s" % all(c.denominator == 1 for g in cert.values() for c in g.values())
    print("%s %s : certificat de %s (degré %d) transporté vers %s : degré %d, %d termes, vérifié : %s%s"
          % (nom, K.nom, nTp, Dp, nT, dm, sum(len(g) for g in cert.values()), ok, integ))


if __name__ == "__main__":
    main()
