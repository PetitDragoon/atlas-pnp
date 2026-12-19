"""CYC-0086, explorateur B : tables du rapport (markdown) à partir des sorties JSON.
Usage : python3 -B tableaux.py  (lit resultats[_ET]_n{n}_k{k}.json et brute_n{n}_k1_brut.json)"""
import json
import math
import os
from fractions import Fraction


def charger(suffixe, n, k):
    f = f"resultats{suffixe}_n{n}_k{k}.json"
    if not os.path.exists(f):
        return None
    out = []
    for o in json.load(open(f)):
        o = dict(o)
        o['taille'] *= 2
        o['r'] = (1 << (k - 1)) * o['rprime']
        o['rord'] = (1 << k) * (1 << (k - 1)) * o['sum_elin']
        out.append(o)
    return out


def st(paires):
    N = sum(w for w, _ in paires)
    S = sum(w * v for w, v in paires)
    moy = Fraction(S, N)
    var = Fraction(sum(w * v * v for w, v in paires), N) - moy * moy
    lam = sum(Fraction(w) * max(Fraction(0), 1 - v / moy) for w, v in paires) / N
    ml = sum(w * math.log(v) for w, v in paires) / N
    vl = sum(w * (math.log(v) - ml) ** 2 for w, v in paires) / N
    return N, min(v for _, v in paires), max(v for _, v in paires), float(moy), math.sqrt(var) / float(moy), lam, vl


def main():
    print("### Loi de r et de r_ord sous nu=_k\n")
    print("| base | n | k | |E=_k| | orbites | r min | r max | r moyen | CV | Lambda | Var ln r | Lambda (r_ord) | Var ln r_ord | 2 Phi(sd/2) - 1 |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for suffixe, base, ns in (('', 'B2', (4, 5)), ('_ET', 'ET', (4, 5))):
        for n in ns:
            if suffixe == '':
                d1 = json.load(open(f"brute_n{n}_k1_brut.json"))
                a = st([(1, v[0]) for v in d1.values()])
                b = st([(1, v[1]) for v in d1.values()])
                print(f"| {base} | {n} | 1 | {a[0]} | — | {a[1]} | {a[2]} | {a[3]:.2f} | {a[4]:.3f} | {float(a[5]):.4f} | {a[6]:.3f} | {float(b[5]):.4f} | {b[6]:.3f} | — |")
            for k in range(2, 10):
                O = charger(suffixe, n, k)
                if O is None:
                    continue
                a = st([(o['taille'], o['r']) for o in O])
                b = st([(o['taille'], o['rord']) for o in O])
                ln = 2 * 0.5 * (1 + math.erf(math.sqrt(a[6]) / 2 / math.sqrt(2))) - 1
                print(f"| {base} | {n} | {k} | {a[0]} | {len(O)} | {a[1]} | {a[2]} | {a[3]:.2f} | {a[4]:.3f} | "
                      f"{float(a[5]):.4f} | {a[6]:.3f} | {float(b[5]):.4f} | {b[6]:.3f} | {ln:.3f} |")
    print("\n### Lambda exacts (B2)\n")
    for n in (4, 5):
        for k in range(2, 9):
            O = charger('', n, k)
            if O is None:
                continue
            a = st([(o['taille'], o['r']) for o in O])
            print(f"- n = {n}, k = {k} : Lambda = {a[5]}")
    print("\n### Décomposition de Var ln r (B2)\n")
    print("| n | k | Var ln r | Var ln NT | Var ln(NW/NT) | Var ln(r'/NW) | 2 cov |")
    print("|---|---|---|---|---|---|---|")
    for n in (4, 5):
        for k in range(2, 9):
            O = charger('', n, k)
            if O is None:
                continue
            N = sum(o['taille'] for o in O)
            comp = [(o['taille'], math.log(o['NT']), math.log(o['NW'] / o['NT']), math.log(o['rprime'] / o['NW'])) for o in O]
            moy = [sum(w * c[i] for w, *c in comp) / N for i in range(3)]
            cov = [[sum(w * (c[i] - moy[i]) * (c[j] - moy[j]) for w, *c in comp) / N for j in range(3)] for i in range(3)]
            tot = sum(cov[i][j] for i in range(3) for j in range(3))
            print(f"| {n} | {k} | {tot:.3f} | {cov[0][0]:.3f} | {cov[1][1]:.3f} | {cov[2][2]:.3f} | {2*(cov[0][1]+cov[0][2]+cov[1][2]):.3f} |")
    print("\n### Brassage (tirage de référence)\n")
    print("| base | n | k | portes ET / k | P(sortie ET) | P(delta≠0) | P(delta≠0 \\| sortie) | P(delta≠0 \\| interne) | P(pi Y = pi Z = 0 \\| sortie ET) | E dim D | P(dim D = p+t) | dim D max | rejet |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for suffixe, base, ns in (('', 'B2', (4, 5)), ('_ET', 'ET', (4, 5))):
        for n in ns:
            pt = n * (n - 1) // 2 + n * (n - 1) * (n - 2) // 6
            for k in range(2, 10):
                O = charger(suffixe, n, k)
                if O is None:
                    continue
                N = sum(o['taille'] for o in O)
                E = lambda c: sum(o['taille'] * o[c] for o in O) / N
                pET = 1 - E('noET')
                mo, mi = E('M_out'), E('M_int')
                H = {}
                Ho = {}
                for o in O:
                    for d, v in o['Hdim'].items():
                        H[int(d)] = H.get(int(d), 0) + o['taille'] * v / N
                    for d, v in o['Hdim_out'].items():
                        Ho[int(d)] = Ho.get(int(d), 0) + o['taille'] * v / N
                ed = sum(d * v for d, v in H.items())
                pfull = H.get(pt, 0)
                dmax = max(d for d, v in H.items() if v > 0)
                p0 = (Ho.get(0, 0) - (1 - mo)) / mo if mo > 0 else float('nan')
                rej = f"{E('rej_ref')/pET:.3f}" if 'rej_ref' in O[0] else "—"
                so = f"{E('Sq_out')/mo:.3f}" if mo > 0 else "—"
                si = f"{E('Sq_int')/mi:.3f}" if mi > 0 else "—"
                print(f"| {base} | {n} | {k} | {E('ET_moy'):.2f} / {k} | {mo:.3f} | {E('Sq')/pET:.3f} | {so} | {si} | "
                      f"{max(p0, 0):.3f} | {ed:.2f} | {pfull:.4f} | {dmax} | {rej} |")
    print("\n### Par distance à la sortie (B2) : P(delta≠0) et densité de dF\n")
    for suffixe, base, ns in (('', 'B2', (4, 5)), ('_ET', 'ET', (4, 5))):
        for n in ns:
            for k in range(2, 10):
                O = charger(suffixe, n, k)
                if O is None or 'prof_delta' not in O[0]:
                    continue
                Pd, Dn = {}, {}
                for o in O:
                    for d, (x, y) in o['prof_delta'].items():
                        t = Pd.setdefault(int(d), [0, 0])
                        t[0] += o['taille'] * x
                        t[1] += o['taille'] * y
                    for d, (x, y) in o['prof_densite'].items():
                        t = Dn.setdefault(int(d), [0, 0])
                        t[0] += o['taille'] * x
                        t[1] += o['taille'] * y
                print(f"- {base}, n = {n}, k = {k} : " + " ; ".join(
                    f"d = {d} : {Pd[d][0]/Pd[d][1]:.3f} / {Dn[d][0]/Dn[d][1]:.3f}" for d in sorted(Pd)))


if __name__ == '__main__':
    main()
