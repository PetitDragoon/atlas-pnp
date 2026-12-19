"""CYC-0086, test H, expérimentateur 1 — tables, calibration, k*, κ et
application des règles figées du protocole. Écrit du Markdown sur la sortie
standard. Bibliothèque standard seule.

Usage : python3 -B analyse.py > sorties/tables.md
"""
import math, os
from commun import *

S_TH = {n: 2 ** n / n for n in range(4, 11)}   # ŝ de substitution (écart déclaré)
MIN_CNT = 2000          # niveau pris en compte : au moins 2 000 tirages (P0, P1)
MIN_ESS = 500           # et, pour P2, une taille effective d'au moins 500

# Valeurs du § 4 de CYC-0086-experience.md (et de sorties/tables*.md du rédacteur)
REF4 = {  # n = 5 : k -> (|E⁼ₖ|, ν p_0,25, ρ p_0,25, ν E[D], ρ E[D], ν p_0,1, Λ)
    (5, 2): (1140, 0.3509, 0.4800, 0.1702, 0.2120, 0.7368, 0.2021),
    (5, 3): (11570, 0.2861, 0.3745, 0.1790, 0.2071, 0.8704, 0.3252),
    (5, 4): (109826, 0.2334, 0.2903, 0.1648, 0.1852, 0.8181, 0.3624),
    (5, 5): (995240, 0.2011, 0.2423, 0.1522, 0.1648, 0.8003, 0.4614),
    (5, 6): (8430800, 0.1632, 0.2234, 0.1412, 0.1607, 0.7873, 0.4989),
    (4, 2): (456, 0.6842, 0.7600, 0.2149, 0.2500, None, 0.2021),
    (4, 3): (2474, 0.6993, 0.7179, 0.2243, 0.2376, None, 0.3300),
    (4, 4): (10624, 0.6024, 0.6153, 0.1758, 0.1855, None, 0.3807),
    (4, 5): (24184, 0.6318, 0.6736, 0.1899, 0.2106, None, 0.3922),
    (4, 6): (25008, 0.6166, 0.6570, 0.1845, 0.2070, None, 0.4083),
    (4, 7): (2720, 0.6515, 0.6573, 0.2007, 0.2177, None, 0.2407),
}


def charger_exact():
    ex = {}
    for nom in ('exact_n4.txt', 'exact_n5.txt', 'exact_n6_k5.txt', 'exact_n6_k6.txt', 'exact_n5_k7.txt'):
        p = os.path.join(SORTIES, nom)
        if os.path.exists(p):
            ex.update(lire_exact(p))
    return ex


def niveaux(n, cel):
    """Lois P0 (par k), P1 et P2 (par k′) : dict niveau -> cumul."""
    return {'P0': par_k(cel), 'P1': par_kp(cel), 'P2': par_kp(cel)}


def est(loi, tot, o, cond=None):
    return moyenne(tot, o, pondere=(loi == 'P2'), cond=cond)


def niveau_ok(loi, tot):
    if tot is None or tot['cnt'] < MIN_CNT:
        return False
    return loi != 'P2' or ess(tot) >= MIN_ESS


def transition(loi, lv, ks, o):
    """Plus petit niveau k tel que p ≤ ½ à k et à tous les niveaux examinés
    au-delà, une fois que p a dépassé ½ à un niveau antérieur (passage du
    déséquilibre à l'équilibre). None s'il n'y en a pas."""
    ps = [(k, est(loi, lv[k], o)[0]) for k in ks]
    dernier_haut = None
    for k, p in ps:
        if p > 0.5:
            dernier_haut = k
    if dernier_haut is None or dernier_haut == ks[-1]:
        return None
    return min(k for k, p in ps if k > dernier_haut)


def main():
    ex = charger_exact()
    cels = {}
    for n in range(5, 11):
        p = os.path.join(SORTIES, f'cellules_n{n}.txt')
        if os.path.exists(p) or os.path.exists(p + '.gz'):
            cels[n] = lire_cellules(p)
    print('# CYC-0086 · test H · expérimentateur 1 · tables produites par analyse.py\n')
    for n, (cel, ent) in sorted(cels.items()):
        print(f'- n = {n} : `{ent.strip()}`')
    print()

    # ---------- A. contrôle ----------
    print('## A. Contrôle de la loi exacte à n = 4 et 5 (contre le § 4 de CYC-0086-experience.md)\n')
    print('| n | k | \\|E⁼ₖ\\| (ici / réf.) | Λ (ici / réf.) | ν p_0,25 (ici / réf.) | ρ p_0,25 | ν E[D] | ρ E[D] | ν p_0,1 | écart max |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for (n, k), r in sorted(REF4.items()):
        e = ex.get((n, k))
        if not e:
            continue
        ecarts = [abs(e['Lambda'] - r[6]), abs(e['nu']['y025'] - r[1]), abs(e['rho']['y025'] - r[2]),
                  abs(e['nu']['Dm'] - r[3]), abs(e['rho']['Dm'] - r[4])]
        if r[5] is not None:
            ecarts.append(abs(e['nu']['y01'] - r[5]))
        ok = e['E'] == r[0]
        print(f"| {n} | {k} | {e['E']} / {r[0]} {'✓' if ok else '✗'} | {f(e['Lambda'],4)} / {f(r[6],4)} | {f(e['nu']['y025'],4)} / {f(r[1],4)} | "
              f"{f(e['rho']['y025'],4)} / {f(r[2],4)} | {f(e['nu']['Dm'],4)} / {f(r[3],4)} | {f(e['rho']['Dm'],4)} / {f(r[4],4)} | "
              f"{f(e['nu']['y01'],4) + (' / ' + f(r[5],4) if r[5] is not None else '')} | {max(ecarts):.1e} |")
    print()

    # ---------- B. loi exacte ----------
    print('## B. Loi exacte ν⁼ₖ et ρₖ (n = 4, 5, 6)\n')
    print('| n | k | \\|E⁼ₖ\\| | r moyen | Λ = TV(ν⁼,ρ) | Var ln r | ν p_0,1 | ν p_0,25 | ν p_z | ν E[D] | ρ p_0,1 | ρ p_0,25 | ρ p_z | ρ E[D] | ν part ET | ν D(Y,Z) |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    for (n, k), e in sorted(ex.items()):
        if k < 2:
            continue
        a, b = e['nu'], e['rho']
        print(f"| {n} | {k} | {e['E']} | {f(e['rmoy'],2)} | {f(e['Lambda'],4)} | {f(e['varlnr'],3)} | {f(a['y01'],4)} | {f(a['y025'],4)} | {f(a['yz'],4)} | {f(a['Dm'],4)} | "
              f"{f(b['y01'],4)} | {f(b['y025'],4)} | {f(b['yz'],4)} | {f(b['Dm'],4)} | {f(a['and'],3)} | {f(a['dyz'],3)} |")
    print()
    print('Uniforme sur toutes les fonctions (binomiale exacte) :\n')
    print('| n | t | p_0,1 | p_0,25 | p_z | E[D] |')
    print('|---|---|---|---|---|---|')
    for n in range(4, 11):
        u = binom_ref(n)
        print(f'| {n} | {math.comb(n,3)} | {f(u[0],4)} | {f(u[1],5)} | {f(u[2],4)} | {f(u[3],4)} |')
    print()

    # ---------- C. calibration ----------
    print('## C. Calibration des proxys contre la loi exacte ν⁼ₖ (niveau par niveau)\n')
    print('P0 au niveau k = circuits aléatoires de taille initiale k ; P1 et P2 au niveau k = circuits de taille réduite k′ = k. Écart = proxy − exact (IC à 95 % du proxy).\n')
    retenu = {}
    for loi in ('P0', 'P1', 'P2'):
        retenu[loi] = {'max': 0.0, 'signes': [], 'lignes': []}
    for n in (5, 6):
        if n not in cels:
            continue
        cel = cels[n][0]
        L = niveaux(n, cel)
        print(f'### n = {n}\n')
        print('| k | exact ν p_0,1 | ρ p_0,1 | P0 p_0,1 | Δ P0 | P1 p_0,1 | Δ P1 | P2 p_0,1 | Δ P2 | ν p_0,25 | P0 | P1 | P2 | ν p_z | P0 | P1 | P2 | ν E[D] | P0 | P1 | P2 |')
        print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
        for k in range(2, 8):
            e = ex.get((n, k))
            if not e:
                continue
            row = [str(k), f(e['nu']['y01'], 4), f(e['rho']['y01'], 4)]
            for loi in ('P0', 'P1', 'P2'):
                tot = L[loi].get(k)
                m, h = est(loi, tot, 'y01')
                d = m - e['nu']['y01']
                retenu[loi]['max'] = max(retenu[loi]['max'], abs(d))
                retenu[loi]['signes'].append(d)
                retenu[loi]['lignes'].append((n, k, d, h))
                row += [fic(m, h, 3), f(d, 3)]
            for o in ('y025', 'yz', 'Dm'):
                row.append(f(e['nu'][o], 4))
                for loi in ('P0', 'P1', 'P2'):
                    row.append(f(est(loi, L[loi].get(k), o)[0], 3))
            print('| ' + ' | '.join(row) + ' |')
        print()
    print('### Règle de rétention (|p_proxy − p_exact| ≤ 0,10 sur p_0,1 à tous les niveaux communs, n = 5 et 6)\n')
    print('| proxy | écart maximal | niveau de l’écart maximal | IC du proxy à ce niveau | niveaux en excès | signe des écarts | retenu ? |')
    print('|---|---|---|---|---|---|---|')
    for loi in ('P0', 'P1', 'P2'):
        R = retenu[loi]
        pire = max(R['lignes'], key=lambda x: abs(x[2]))
        exces = [f'({a},{b})' for a, b, d, h in R['lignes'] if abs(d) > 0.10]
        pos = sum(1 for d in R['signes'] if d > 0)
        print(f"| {loi} | {f(R['max'],4)} | n = {pire[0]}, k = {pire[1]} | ± {f(pire[3],4)} | {', '.join(exces) if exces else 'aucun'} | "
              f"{pos} positifs sur {len(R['signes'])} | {'oui' if R['max'] <= 0.10 else 'non'} |")
    print()

    # ---------- D. saturation ----------
    print('## D. Saturation : taille réduite moyenne de P1 en fonction de la taille initiale k\n')
    print('| n | 2ⁿ/n | k′ moyen à k = ⌈2ⁿ/n⌉ | à 2·2ⁿ/n | à 4·2ⁿ/n | à 6·2ⁿ/n | pente dk′/dk sur la dernière moitié (IC) | plateau observé ? |')
    print('|---|---|---|---|---|---|---|---|')
    sat = {}
    for n, (cel, _) in sorted(cels.items()):
        km = kp_moyen(cel)
        ks = sorted(km)
        def at(x):
            k = min(ks, key=lambda z: abs(z - x))
            return km[k]
        moitie = [k for k in ks if k >= ks[-1] / 2]
        xs = moitie; ys = [km[k][0] for k in xs]
        mx = sum(xs) / len(xs); my = sum(ys) / len(ys)
        sxx = sum((x - mx) ** 2 for x in xs); sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        b = sxy / sxx
        res = sum((y - my - b * (x - mx)) ** 2 for x, y in zip(xs, ys)) / (len(xs) - 2)
        hb = Z * math.sqrt(res / sxx)
        sat[n] = (b, hb)
        s = S_TH[n]
        print(f'| {n} | {f(s,1)} | {f(at(s)[0],2)} | {f(at(2*s)[0],2)} | {f(at(4*s)[0],2)} | {f(at(6*s)[0],2)} | {f(b,4)} ± {f(hb,4)} | {"non" if b - hb > 0 else "oui"} |')
    print()

    # ---------- E. tables n = 7 à 10 ----------
    print('## E. Tables par n (7 à 10)\n')
    print('Colonnes : niveau, tirages (P2 : taille effective), taille réduite moyenne (P0 seulement), p_0,1, p_0,25, p_z, E[D] (IC à 95 %), part des sorties « ET », densité moyenne D des deux entrées des sorties « ET ».\n')
    kstar = {}
    for n in range(5, 11):
        if n not in cels:
            continue
        cel = cels[n][0]
        L = niveaux(n, cel)
        km = kp_moyen(cel)
        print(f'### n = {n} (t = {math.comb(n,3)}, 2ⁿ/n = {f(S_TH[n],1)})\n')
        for loi in ('P0', 'P1', 'P2'):
            lv = L[loi]
            print(f'**{loi}**\n')
            print('| niveau | tirages | k′ moyen | p_0,1 | p_0,25 | p_z | E[D] | part ET | D(Y,Z) |')
            print('|---|---|---|---|---|---|---|---|---|')
            ks = sorted(k for k in lv if k >= 2 and niveau_ok(loi, lv[k]))
            kmax_aff = max(ks) if ks else 0
            pas = 1 if kmax_aff <= 40 else (2 if kmax_aff <= 80 else (5 if kmax_aff <= 200 else 10))
            k1 = kz = None
            for k in ks:
                tot = lv[k]
                p1 = est(loi, tot, 'y01'); pz = est(loi, tot, 'yz')
                if k1 is None and p1[0] <= 0.5:
                    k1 = k
                if kz is None and pz[0] <= 0.5:
                    kz = k
                if k <= 12 or k % pas == 0 or k == ks[-1]:
                    a = 'and0' if loi == 'P0' else 'and1'
                    dy = 'dyz0' if loi == 'P0' else 'dyz1'
                    nb = int(tot['cnt']) if loi != 'P2' else f"{int(ess(tot))} (sur {int(tot['cnt'])})"
                    kpm = f(km[k][0], 1) if loi == 'P0' else '—'
                    print(f"| {k} | {nb} | {kpm} | {fic(*p1)} | {fic(*est(loi, tot, 'y025'))} | {fic(*pz)} | {fic(*est(loi, tot, 'Dm'))} | "
                          f"{fic(*est(loi, tot, a))} | {fic(*est(loi, tot, dy, cond=a))} |")
            ext = (min(est(loi, lv[k], 'y01')[0] for k in ks), max(est(loi, lv[k], 'y01')[0] for k in ks)) if ks else (float('nan'),) * 2
            k1t = transition(loi, lv, ks, 'y01'); kzt = transition(loi, lv, ks, 'yz')
            kstar[(n, loi)] = (k1, kz, ks[-1] if ks else None, ext, k1t, kzt)
            print(f"\nNiveaux retenus : {ks[0] if ks else '—'} à {ks[-1] if ks else '—'} ; k* (p_0,1 ≤ ½, lecture littérale) = {k1 if k1 else 'non atteint'}, "
                  f"(transition) = {k1t if k1t else 'aucune'} ; k*_z littéral = {kz if kz else 'non atteint'}, transition = {kzt if kzt else 'aucune'} ; "
                  f"p_0,1 entre {f(ext[0])} et {f(ext[1])}.\n")

    # ---------- F. k*, κ ----------
    print('## F. k*(n), κ(n), k*_z(n), κ_z(n)\n')
    print('ŝ(n) : substitution déclarée ŝ(n) = 2ⁿ/n (la taille réduite moyenne de P1 ne cesse pas de croître, § D). Pour P0, le niveau est la taille initiale.\n')
    print('k* littéral : premier niveau où p ≤ ½. k* de transition : premier niveau à partir duquel p ≤ ½ partout au-delà, après un niveau où p > ½.\n')
    print('| n | proxy | dernier niveau examiné | dernier niveau / ŝ | k* littéral | k* transition | κ | k*_z littéral | k*_z transition | κ_z | p_0,1 min–max |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for n in range(5, 11):
        for loi in ('P0', 'P1', 'P2'):
            if (n, loi) not in kstar:
                continue
            k1, kz, kl, ext, k1t, kzt = kstar[(n, loi)]
            s = S_TH[n]
            print(f"| {n} | {loi} | {kl} | {f(kl/s,2)} | {k1 if k1 else '> ' + str(kl)} | {k1t if k1t else '—'} | {f(k1t/s,3) if k1t else '—'} | "
                  f"{kz if kz else '> ' + str(kl)} | {kzt if kzt else '—'} | {f(kzt/s,3) if kzt else '—'} | {f(ext[0])}–{f(ext[1])} |")
    print()

    # ---------- G. point de rupture 1 ----------
    print('## G. Point de rupture 1 de C : écart ρ − ν sur p_0,25 (loi exacte)\n')
    print('| n | ' + ' | '.join(f'k = {k}' for k in range(2, 8)) + ' |')
    print('|---|' + '---|' * 6)
    for n in (4, 5, 6):
        cells = []
        for k in range(2, 8):
            e = ex.get((n, k))
            cells.append(f(e['rho']['y025'] - e['nu']['y025'], 4) if e else '—')
        print(f'| {n} | ' + ' | '.join(cells) + ' |')
    print()

    # ---------- H. sensibilité au mélange des tailles initiales ----------
    print('## H. Sensibilité de P1 et P2 à la plage des tailles initiales mélangées\n')
    print('p_0,1 au niveau k′ quand on ne garde que les tailles initiales k ≤ K/2 (K = ⌈6·2ⁿ/n⌉), contre toutes.\n')
    print('| n | k′ | P1 (k ≤ K/2) | P1 (tous) | P2 (k ≤ K/2) | P2 (tous) |')
    print('|---|---|---|---|---|---|')
    for n in range(5, 11):
        if n not in cels:
            continue
        cel = cels[n][0]
        K = max(k for k, _ in cel)
        a = par_kp(cel, kmax=K // 2); b = par_kp(cel)
        for kp in sorted({3, 6, max(3, round(S_TH[n] / 2)), round(S_TH[n])}):
            if kp in a and kp in b and niveau_ok('P2', a[kp]):
                print(f"| {n} | {kp} | {fic(*moyenne(a[kp],'y01'))} | {fic(*moyenne(b[kp],'y01'))} | {fic(*moyenne(a[kp],'y01',True))} | {fic(*moyenne(b[kp],'y01',True))} |")
    print()

    # ---------- I. tables condensées ----------
    print('## I. Tables condensées (n = 7 à 10) pour le compte rendu\n')
    print('| n | loi | niveau | niveau/ŝ | tirages (P2 : effectifs) | k′ moyen | p_0,1 | p_0,25 | p_z | E[D] | part ET | D(Y,Z) des entrées ET |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for n in range(7, 11):
        if n not in cels:
            continue
        cel = cels[n][0]
        L = niveaux(n, cel); km = kp_moyen(cel); sh = S_TH[n]
        for loi in ('P0', 'P1', 'P2'):
            lv = L[loi]
            ks = sorted(k for k in lv if k >= 2 and niveau_ok(loi, lv[k]))
            cibles = [3, 6] + [round(x * sh) for x in (0.5, 1, 2, 4, 6)]
            choix = sorted({min(ks, key=lambda z: abs(z - c)) for c in cibles if c <= ks[-1]} | {ks[-1]})
            for k in choix:
                tot = lv[k]
                a = 'and0' if loi == 'P0' else 'and1'; dy = 'dyz0' if loi == 'P0' else 'dyz1'
                nb = int(tot['cnt']) if loi != 'P2' else int(ess(tot))
                print(f"| {n} | {loi} | {k} | {f(k/sh,2)} | {nb} | {f(km[k][0],1) if loi == 'P0' else '—'} | {fic(*est(loi, tot, 'y01'))} | {fic(*est(loi, tot, 'y025'))} | "
                      f"{fic(*est(loi, tot, 'yz'))} | {fic(*est(loi, tot, 'Dm'))} | {fic(*est(loi, tot, a), 2)} | {fic(*est(loi, tot, dy, cond=a))} |")
    print()


if __name__ == '__main__':
    main()
