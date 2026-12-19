"""CYC-0086, test H, expérimentateur 1 — diagnostics de P1 et P2 là où la loi
exacte est connue (n = 5 et 6) : pour chaque tirage, on retrouve la
complexité exacte C(F) (si C(F) est dans les niveaux énumérés) et r(F) ;
on mesure la part des circuits réduits minimaux (C(F) = k′), la corrélation
entre log r̂ et log r, et l'estimateur « oracle » (P1 restreint à C(F) = k′,
repondéré par 1/r(F) exact).

Usage : python3 -B diagnostic_r.py n dossier_niveaux fichier_echantillons kmax_exact
"""
import sys, struct, math, array, bisect, collections

REC = struct.Struct('<HHfffffffBBBBxxxxQ')
LV = struct.Struct('<QIIQ')


def charger_niveaux(n, dossier, kmax):
    cles = []
    for k in range(1, kmax + 1):
        data = open(f'{dossier}/niveau_n{n}_k{k}.bin', 'rb').read()
        for off in range(0, len(data), LV.size):
            key, cnt, ca, s = LV.unpack_from(data, off)
            cles.append((key, k, cnt))
    cles.sort()
    K = array.array('Q', (c[0] for c in cles))
    L = array.array('b', (c[1] for c in cles))
    C = array.array('I', (c[2] for c in cles))
    return K, L, C


def main():
    n = int(sys.argv[1]); dossier = sys.argv[2]; fich = sys.argv[3]; kmax = int(sys.argv[4])
    N = 1 << n; FULL = (1 << N) - 1
    K, L, C = charger_niveaux(n, dossier, kmax)
    # entrées triviales : constantes et littéraux (niveau 0)
    data = open(fich, 'rb').read()
    st = collections.defaultdict(lambda: {'tot': 0, 'min': 0, 'pluspetit': 0, 'inconnu': 0,
                                          'sx': 0.0, 'sy': 0.0, 'sxx': 0.0, 'syy': 0.0, 'sxy': 0.0, 'm': 0,
                                          'or_w': 0.0, 'or_wy': 0.0, 'or_w2': 0.0, 'or_w2y': 0.0, 'or_w2yy': 0.0})
    for off in range(0, len(data), REC.size):
        k, kp, lr, y01, y025, yz, Dm, dyz0, dyz1, and0, and1, triv, pad, tt = REC.unpack_from(data, off)
        if triv or kp < 2 or kp > kmax + 1:
            continue
        key = min(tt, tt ^ FULL)
        i = bisect.bisect_left(K, key)
        s = st[kp]
        s['tot'] += 1
        if i < len(K) and K[i] == key:
            c = L[i]
            if c == kp:
                s['min'] += 1
                x = lr + (kp - 1) * math.log(2)      # log r̂ complet
                y = math.log(C[i] * 2 ** (kp - 1))  # log r exact
                s['sx'] += x; s['sy'] += y; s['sxx'] += x * x; s['syy'] += y * y; s['sxy'] += x * y; s['m'] += 1
                w = 1.0 / (C[i] * 2 ** (kp - 1))
                s['or_w'] += w; s['or_wy'] += w * y01; s['or_w2'] += w * w; s['or_w2y'] += w * w * y01; s['or_w2yy'] += w * w * y01 * y01
            elif c < kp:
                s['pluspetit'] += 1
        else:
            s['inconnu'] += 1
    print(f"# n={n} niveaux exacts 1..{kmax} ; colonnes : k′ tirages part(C=k′) part(C<k′) part(C>{kmax}) corr(log r̂, log r) pente E[log r − log r̂] oracle_p01 ± IC")
    for kp in sorted(st):
        s = st[kp]
        tot = s['tot']; m = s['m']
        if m > 2:
            mx = s['sx'] / m; my = s['sy'] / m
            vx = s['sxx'] / m - mx * mx; vy = s['syy'] / m - my * my; cxy = s['sxy'] / m - mx * my
            corr = cxy / math.sqrt(vx * vy) if vx > 0 and vy > 0 else float('nan')
            pente = cxy / vx if vx > 0 else float('nan')
            biais = my - mx
        else:
            corr = pente = biais = float('nan')
        if s['or_w'] > 0:
            p = s['or_wy'] / s['or_w']
            ss = s['or_w2yy'] - 2 * p * s['or_w2y'] + p * p * s['or_w2']
            h = 1.96 * math.sqrt(max(ss, 0)) / s['or_w']
        else:
            p = h = float('nan')
        print(f"{kp} {tot} {s['min']/tot:.4f} {s['pluspetit']/tot:.4f} {s['inconnu']/tot:.4f} {corr:.3f} {pente:.3f} {biais:.3f} {p:.4f} {h:.4f}")


if __name__ == '__main__':
    main()
