"""CYC-0086, explorateur B : tables exactes à partir des sorties de comptage.py.

Usage : python3 -B analyse.py n k1 k2 ...
Pour chaque k : loi de r(F) et de r_ord(F) sous nu=_k, Lambda (exact), Var ln r,
parts des déplacements non nuls (tirage de référence), loi de dim D(Gamma),
tranche de lecture unique (O4), décomposition de r en (ensembles T) x
(câblages) x (multiplicité des types).
"""
import json
import math
import os
import sys
SUFFIXE = '' if os.environ.get('PNP_BASE', 'B2') == 'B2' else '_ET'
from fractions import Fraction


def charger(n, k):
    if k == 1:
        d = json.load(open(f"brute_n{n}_k1_brut.json"))
        # chaque fonction est sa propre « orbite » ; r et r_ord donnés
        return [{'taille': 1, 'r': v[0], 'rord': v[1], 'ess': None, 'brut': True} for v in d.values()]
    out = []
    for o in json.load(open(f"resultats{SUFFIXE}_n{n}_k{k}.json")):
        o = dict(o)
        o['taille'] *= 2  # F et non F
        o['r'] = (1 << (k - 1)) * o['rprime']
        o['rord'] = (1 << k) * (1 << (k - 1)) * o['sum_elin']
        out.append(o)
    return out


def stats(paires):
    """paires : liste de (poids entier = nb de fonctions, valeur entière)."""
    N = sum(w for w, _ in paires)
    S = sum(w * v for w, v in paires)
    moy = Fraction(S, N)
    var = Fraction(sum(w * v * v for w, v in paires), N) - moy * moy
    lam = sum(Fraction(w, 1) * abs(Fraction(1, N) - Fraction(v, S)) for w, v in paires) / 2
    lam2 = sum(Fraction(w, N) * max(Fraction(0), 1 - Fraction(v) / moy) for w, v in paires)
    assert lam == lam2, "identité Lambda = E(1 - r/rbar)+"
    borne = 0.5 * math.sqrt(var) / float(moy)
    assert float(lam) <= borne + 1e-12, "Lambda <= sd/(2 moy)"
    ml = sum(w * math.log(v) for w, v in paires) / N
    vl = sum(w * (math.log(v) - ml) ** 2 for w, v in paires) / N
    return {
        'N': N, 'min': min(v for _, v in paires), 'max': max(v for _, v in paires),
        'moy': moy, 'cv': math.sqrt(var) / float(moy), 'Lambda': lam, 'borne_sd': borne,
        'varln': vl,
    }


def ligne_stats(nom, s):
    return (f"{nom:6s} N={s['N']:>8d} min={s['min']:>10d} max={s['max']:>12d} moy={float(s['moy']):>14.2f} "
            f"CV={s['cv']:.3f} Lambda={float(s['Lambda']):.4f} (1/2 sd/moy={s['borne_sd']:.3f}) Var ln r={s['varln']:.3f}")


def main():
    n = int(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        O = charger(n, k)
        print(f"=== n={n} k={k} : {len(O)} orbites, |E=_k| = {sum(o['taille'] for o in O)}")
        sr = stats([(o['taille'], o['r']) for o in O])
        so = stats([(o['taille'], o['rord']) for o in O])
        print(ligne_stats('r', sr))
        print(ligne_stats('r_ord', so))
        print(f"   Lambda exact (r) = {sr['Lambda']}")
        if k == 1:
            continue
        # décomposition : NT (ensembles T), NW (câblages sans multiplicité de type)
        snt = stats([(o['taille'], int(round(o['NT']))) for o in O])
        snw = stats([(o['taille'], int(round(o['NW']))) for o in O])
        print(ligne_stats('NT', snt))
        print(ligne_stats('NW', snw))
        # décomposition de ln r' = ln NT + ln(NW/NT) + ln(r'/NW)
        N = sum(o['taille'] for o in O)
        comp = [(o['taille'], math.log(o['NT']), math.log(o['NW'] / o['NT']), math.log(o['rprime'] / o['NW'])) for o in O]
        moy = [sum(w * c[i] for w, *c in comp) / N for i in range(3)]
        cov = [[sum(w * (c[i] - moy[i]) * (c[j] - moy[j]) for w, *c in comp) / N for j in range(3)] for i in range(3)]
        print(f"   Var ln r = {sum(cov[i][j] for i in range(3) for j in range(3)):.3f} = Var ln NT {cov[0][0]:.3f} "
              f"+ Var ln(NW/NT) {cov[1][1]:.3f} + Var ln(r'/NW) {cov[2][2]:.3f} + 2 cov {2*(cov[0][1]+cov[0][2]+cov[1][2]):.3f}")
        # tirage de référence
        E = lambda cle: sum(o['taille'] * o[cle] for o in O) / N
        pET = 1 - E('noET')
        print(f"   P(Gamma a une porte ET) = {pET:.4f} ; portes ET par circuit = {E('ET_moy'):.3f} / {k}")
        if pET > 0:
            print(f"   P(delta != 0 | tirage de reference) = {E('Sq')/pET:.4f}")
        mo, mi = E('M_out'), E('M_int')
        if mo > 0:
            print(f"   sortie : P(sortie ET) = {mo:.4f}, P(delta != 0 | v = sortie) = {E('Sq_out')/mo:.4f}")
        if mi > 0:
            print(f"   internes : P(une porte interne ET) = {mi:.4f}, P(delta != 0 | v interne) = {E('Sq_int')/mi:.4f}")
        ta, tz = E('T_all'), E('T_nz')
        tao, tzo = E('T_all_out'), E('T_nz_out')
        if ta > 0:
            s = f"   parts brutes des triplets : toutes {tz/ta:.4f}"
            if tao > 0:
                s += f", sortie {tzo/tao:.4f}"
            if ta - tao > 0:
                s += f", internes {(tz-tzo)/(ta-tao):.4f}"
            print(s)
        if pET > 0 and 'rej_ref' in O[0]:
            print(f"   rejet (C(F_v,theta) < k) : tirage de reference {E('rej_ref')/pET:.4f} ; "
                  f"triplets {E('rej_triplets')/E('T_all'):.4f} ; sortie "
                  f"{(E('rej_sortie')/E('trip_sortie')) if E('trip_sortie') > 0 else float('nan'):.4f}")
        if 'prof_delta' in O[0]:
            P_ = {}
            Dn = {}
            for o in O:
                for d, (x, y) in o['prof_delta'].items():
                    t = P_.setdefault(int(d), [0, 0])
                    t[0] += o['taille'] * x
                    t[1] += o['taille'] * y
                for d, (x, y) in o['prof_densite'].items():
                    t = Dn.setdefault(int(d), [0, 0])
                    t[0] += o['taille'] * x
                    t[1] += o['taille'] * y
            print("   par distance a la sortie (portes ET) : " + "; ".join(
                f"d={d}: P(delta!=0)={P_[d][0]/P_[d][1]:.3f}, densite(dF)={Dn[d][0]/Dn[d][1]:.3f}"
                for d in sorted(P_)))
        for cle, nom in (('Hdim', 'dim D'), ('Hdim_out', 'dim D_sortie'), ('Hdim_int', 'dim D_internes')):
            H = {}
            for o in O:
                for d, v in o[cle].items():
                    H[int(d)] = H.get(int(d), 0) + o['taille'] * v / N
            moy = sum(d * v for d, v in H.items())
            print(f"   loi de {nom} : " + ", ".join(f"{d}: {H[d]:.4f}" for d in sorted(H)) + f"  (moyenne {moy:.3f})")
        print(f"   P(dim D = p + t = {n*(n-1)//2 + n*(n-1)*(n-2)//6}) = "
              f"{sum(o['taille'] * o['Hdim'].get(str(n*(n-1)//2 + n*(n-1)*(n-2)//6), 0) for o in O)/N:.4f}")
        # tranche O4
        if k <= n - 1:
            tr = [o for o in O if o['ess'] == k + 1]
            Nt = sum(o['taille'] for o in tr)
            ok_ro = all(o['nonRO'] == 0 for o in tr)
            ok_f = all(o['bloc'] is not None and o['bloc'] == o['rprime'] for o in tr)
            print(f"   tranche O4 (ess = k+1) : part {Fraction(Nt, N)} = {Nt/N:.4f} ; lecture unique {ok_ro} ; "
                  f"r' = prod (2b-3)!! {ok_f}")
            if tr:
                st = stats([(o['taille'], o['r']) for o in tr])
                print('   ' + ligne_stats('r|O4', st))
            hors = [o for o in O if o['ess'] != k + 1]
            if hors:
                ro_h = sum(o['taille'] for o in hors if o['nonRO'] == 0)
                print(f"   hors tranche : {sum(o['taille'] for o in hors)} fonctions, dont {ro_h} à circuits tous de lecture unique")
        # essentielles
        hess = {}
        for o in O:
            hess[o['ess']] = hess.get(o['ess'], 0) + o['taille']
        print(f"   variables essentielles : {dict(sorted(hess.items()))}")


if __name__ == '__main__':
    main()
