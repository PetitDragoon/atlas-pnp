"""Caractéristique 2 : certificats de degré 2d, construits et vérifiés exactement.

(a) Construction réduite. Pour un mode t et deux multi-indices K, J avec K_t != J_t, on note K', J'
    les multi-indices obtenus en échangeant K_t et J_t. Comme Q_{r,K} Q_{r,J} = Q_{r,K'} Q_{r,J'},
      E1 = Q_{0,K} f_J - Q_{0,K'} f_{J'},   E2 = Q_{1,J} f_K - Q_{1,J'} f_{K'}
    donnent la relation linéaire (dans l'idéal, produits de degré <= 2d)
      E1 - E2 = -T_J Q_{0,K} + T_{J'} Q_{0,K'} + T_K Q_{1,J} - T_{K'} Q_{1,J'}.
    Avec f_J = Q_{0,J} + Q_{1,J} - T_J, on cherche 1 dans l'espace engendré, sur F_p.
    Si on le trouve, on écrit les multiplicateurs g_J et on vérifie sum g_J f_J = 1 par développement
    complet dans F_p[V], avec deg(g_J f_J) <= 2d.
(b) Contrôle brut sur F_2 (sans graduation ni symétrie) : 1 est-il dans l'espace des m*f_J, deg(m f_J) <= D ?
Usage : python3 -B car2.py
"""
import sys, time
from itertools import combinations_with_replacement
from commun import TEMOINS, multi_indices, variables, f, pmul, padd, pscal, deg, Q, R

def construction_reduite(T, dims, p):
    d = len(dims)
    Js = multi_indices(dims)
    idx = {("1",): 0}
    for r in range(R):
        for K in Js:
            idx[(r, K)] = len(idx)
    rels = []   # (vecteur dict idx->coef, description)
    for J in Js:
        v = {idx[(0, J)]: 1, idx[(1, J)]: 1}
        if T.get(J, 0): v[0] = (-T[J]) % p
        rels.append((v, ("f", J)))
    for t in range(d):
        for K in Js:
            for J in Js:
                if K[t] == J[t]:
                    continue
                Kp = K[:t] + (J[t],) + K[t+1:]
                Jp = J[:t] + (K[t],) + J[t+1:]
                v = {}
                for key, c in (((0, K), -T.get(J, 0)), ((0, Kp), T.get(Jp, 0)),
                               ((1, J), T.get(K, 0)), ((1, Jp), -T.get(Kp, 0))):
                    if c % p:
                        i = idx[key]; v[i] = (v.get(i, 0) + c) % p
                v = {i: c for i, c in v.items() if c}
                if v:
                    rels.append((v, ("E", t, K, J, Kp, Jp)))
    # élimination de Gauss avec suivi des combinaisons
    piv = {}   # pivot -> (vecteur, combinaison dict rel->coef)
    for n, (v, _) in enumerate(rels):
        v = dict(v); comb = {n: 1}
        while v:
            k = min(v)
            if k not in piv:
                inv = pow(v[k], p - 2, p)
                v = {i: c * inv % p for i, c in v.items()}
                comb = {i: c * inv % p for i, c in comb.items()}
                piv[k] = (v, comb)
                break
            pv, pc = piv[k]; c = v[k]
            for i, x in pv.items():
                v[i] = (v.get(i, 0) - c * x) % p
                if not v[i]: del v[i]
            for i, x in pc.items():
                comb[i] = (comb.get(i, 0) - c * x) % p
                if not comb[i]: del comb[i]
    # réduire la cible 1 (= vecteur {0:1})
    v = {0: 1}; comb = {}
    while v:
        k = min(v)
        if k not in piv:
            return None
        pv, pc = piv[k]; c = v[k]
        for i, x in pv.items():
            v[i] = (v.get(i, 0) - c * x) % p
            if not v[i]: del v[i]
        for i, x in pc.items():
            comb[i] = (comb.get(i, 0) + c * x) % p
            if not comb[i]: del comb[i]
    # multiplicateurs explicites
    g = {J: {} for J in Js}
    def ajoute(J, P, c):
        g[J] = padd(g[J], pscal(P, c % p, p), p)
    for n, lam in comb.items():
        desc = rels[n][1]
        if desc[0] == "f":
            ajoute(desc[1], {(): 1}, lam)
        else:
            _, t, K, J, Kp, Jp = desc
            ajoute(J, {Q(0, K): 1}, lam);  ajoute(Jp, {Q(0, Kp): 1}, -lam)
            ajoute(K, {Q(1, J): 1}, -lam); ajoute(Kp, {Q(1, Jp): 1}, lam)
    return g

def verifie(T, dims, g, p):
    tot, dm = {}, 0
    for J, gJ in g.items():
        if gJ:
            P = pmul(gJ, f(T, dims, J, p), p)
            dm = max(dm, deg(P)); tot = padd(tot, P, p)
    return tot == {(): 1}, dm, sum(len(x) for x in g.values())

def brut_F2(T, dims, D):
    """1 appartient-il à l'espace engendré par les m*f_J, deg(m*f_J) <= D, sur F_2 ? (bitsets)"""
    d = len(dims)
    V = variables(dims)
    Js = multi_indices(dims)
    mons = {}
    def num(m):
        if m not in mons: mons[m] = len(mons)
        return mons[m]
    piv = {}
    def reduit(x):
        while x:
            h = x.bit_length() - 1
            if h in piv: x ^= piv[h]
            else: return x
        return 0
    ncol = 0
    for k in range(0, D - d + 1):
        for m in combinations_with_replacement(V, k):
            for J in Js:
                x = 0
                for r in range(R):
                    x ^= 1 << num(tuple(sorted(m + Q(r, J))))
                if T.get(J, 0) % 2:
                    x ^= 1 << num(m)
                ncol += 1
                x = reduit(x)
                if x: piv[x.bit_length() - 1] = x
    un = 1 << num(())
    return reduit(un) == 0, ncol, len(piv)

def main():
    ok = True
    print("(a) Construction réduite au degré 2d, par corps")
    for nom in ["I3", "W", "Wcomplete", "S", "unite3", "W4"]:
        T, dims = TEMOINS[nom]()
        d = len(dims)
        for p in [2, 3, 5, 7, 1000003]:
            t0 = time.time()
            g = construction_reduite(T, dims, p)
            if g is None:
                print(f"  {nom:10s} p={p:<8d} aucune combinaison ne donne 1 (attendu pour p impair)  {time.time()-t0:.2f}s")
                ok &= (p != 2)
            else:
                good, dm, nterm = verifie(T, dims, g, p)
                print(f"  {nom:10s} p={p:<8d} certificat trouvé ; somme = 1 : {good} ; degré max = {dm} (2d = {2*d}) ;"
                      f" termes des multiplicateurs = {nterm}  {time.time()-t0:.2f}s")
                ok &= good and dm == 2 * d and p == 2
    print("(b) Contrôle brut sur F_2, sans graduation : 1 dans l'espace des m*f_J de degré <= D ?")
    for nom, Ds in [("I3", [3, 4]), ("W", [5, 6]), ("S", [5, 6]), ("Wcomplete", [5, 6])]:
        T, dims = TEMOINS[nom]()
        for D in Ds:
            t0 = time.time()
            res, ncol, rk = brut_F2(T, dims, D)
            print(f"  {nom:10s} D={D}: {'OUI' if res else 'non'}  (colonnes {ncol}, rang {rk})  {time.time()-t0:.1f}s")
            ok &= (res == (D == 2 * len(dims)))
    print("VERDICT :", "conforme : degré 2d sur F_2, rien en dessous ; aucune construction réduite en caractéristique impaire" if ok else "ÉCART")
    sys.exit(0 if ok else 1)

if __name__ == "__main__":
    main()
