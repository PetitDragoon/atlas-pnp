"""CYC-0096, contradicteur : tests hors du générateur.

Usage : python3 -B contre_tests.py [formats|solveur|bord|car2brut|axiomes|desequilibre|tout]
Chemin du brouillon relu pour le seul certificat entier de W : ../../../05_PROOFS/DRAFTS/CYC-0096.md
"""
import itertools
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ctr import *  # noqa

DRAFT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../05_PROOFS/DRAFTS/CYC-0096.md")
FIELDS = ["Q", "F2", "F3", "F4", "F5", "F9", "F1000003"]
FORMATS = [[2, 3, 4], [3, 3, 2], [2, 2, 2, 3]]
ALL_OK = True


def say(*a):
    print(*a, flush=True)


def fail(msg):
    global ALL_OK
    ALL_OK = False
    say("  ÉCHEC :", msg)


def base_certs(F):
    if F.char == 2:
        return cert_I3_char2(F), cert_W_char2(F)
    return cert_I3_det(F), cert_W_from_draft(F, DRAFT)


def rand_vec(F, n, rng, nonzero=True):
    while True:
        v = [F.rand(rng) for _ in range(n)]
        if not nonzero or any(x != F.zero for x in v):
            return v


def rand_injective(F, n, k, rng):
    while True:
        M = [[F.rand(rng) for _ in range(k)] for _ in range(n)]
        if rank(F, M) == k:
            return M


def embedded_W(F, fmt, rng):
    """W (modes 0,1,2) ⊗ vecteurs sur les autres modes, plongé par des injections aléatoires (formats ≥ 2 sur 3 modes)."""
    d = len(fmt)
    big = [t for t in range(d) if fmt[t] >= 2][:3]
    rest = [t for t in range(d) if t not in big]
    T0 = W_tensor(F)
    T1 = {}
    for J, v in T0.items():
        K = [0] * d
        for k, t in enumerate(big):
            K[t] = J[k]
        T1[tuple(K)] = v
    f1 = [2 if t in big else 1 for t in range(d)]
    maps = []
    for t in range(d):
        if t in big:
            maps.append(rand_injective(F, fmt[t], 2, rng))
        else:
            maps.append([[x] for x in rand_vec(F, fmt[t], rng)])
    return apply_maps(F, T1, f1, maps)[0]


def sum_rank_ones(F, fmt, r, rng):
    T = {}
    for _ in range(r):
        T = tadd(F, T, rank_one(F, [rand_vec(F, n, rng) for n in fmt]))
    return T


def degenerate_sum3(F, fmt, rng):
    """somme de trois tenseurs de rang un dont deux partagent des vecteurs sur une partie des modes
    (famille distincte des tenseurs tangents du rédacteur) ; filtrée par aplatissements ≤ 2."""
    d = len(fmt)
    for _ in range(400):
        a = [rand_vec(F, n, rng) for n in fmt]
        b = [rand_vec(F, n, rng) for n in fmt]
        c = [rand_vec(F, n, rng) for n in fmt]
        # partage aléatoire de vecteurs entre les trois termes
        for t in range(d):
            u = rng.random()
            if u < 0.35:
                b[t] = a[t][:]
            elif u < 0.6:
                c[t] = a[t][:]
            elif u < 0.8:
                c[t] = b[t][:]
        T = tadd(F, tadd(F, rank_one(F, a), rank_one(F, b)), rank_one(F, c))
        if T and max_flattening_rank(F, T, fmt) <= 2:
            return T
    return None


def run_one(F, fmt, T, rng, label, expect=None, witness=True):
    d = len(fmt)
    mfr = max_flattening_rank(F, T, fmt)
    (fI, TI, gI), (fW, TW, gW) = base_certs(F)
    k = 2 if F.char == 2 else 3
    if mfr >= 3:
        parts, maps = case_A(F, T, fmt)
        kind = f"cas A, aplatissement {parts}"
        R, g = transport(F, fmt, T, parts, maps, fI, TI, gI)
    else:
        res = case_B_search(F, T, fmt, rng)
        if res is None:
            lams = concise_maps(F, T, fmt)
            Tt, rfmt = apply_maps(F, T, fmt, lams)
            has, ncol = solve_graded(F, Ring(F, rfmt), Tt, 3)
            say(f"  {F.name} {fmt} {label} : aplatissements ≤ 2, aucune contraction vers W trouvée ; "
                f"solveur sur la réduction concise {rfmt} : certificat de degré ≤ {3 * len(rfmt)} : {has}")
            if has:
                fail("certificat sans contraction : contre-exemple au lemme 7.1 ou recherche incomplète")
            if expect == "certificat":
                fail("contraction attendue")
            return "rang≤2"
        parts, maps = res
        kind = f"cas B, regroupement {parts}"
        R, g = transport(F, fmt, T, parts, maps, fW, TW, gW)
    ok, D, nt = verify_certificate(R, T, g)
    good = ok and D <= k * d
    msg = f"  {F.name} {fmt} {label} : {kind} ; certificat transporté : somme = 1 {ok}, degré {D} (borne {k * d}), {nt} termes"
    if witness and F.char != 2:
        cnt, viol = check_witness(F, R, T, 2 * d - 1)
        msg += f" ; témoin L : {viol} violation sur {cnt} couples (m, J), deg m ≤ {2 * d - 1}"
        good = good and viol == 0
    say(msg)
    if expect == "rang≤2":
        fail("certificat trouvé pour un tenseur de rang ≤ 2")
    if not good:
        fail(label)
    return "certificat"


def t_formats():
    say("== Formats non carrés et corps non premiers : transport + témoin, sur tenseurs aléatoires, W plongé, sommes dégénérées, rang 2")
    for name in FIELDS:
        F = field(name)
        rng = random.Random(sum(map(ord, name)))
        for fmt in FORMATS:
            d = len(fmt)
            wit = True
            run_one(F, fmt, {J: F.rand(rng) for J in indices(fmt)}, rng, "aléatoire", witness=wit)
            run_one(F, fmt, embedded_W(F, fmt, rng), rng, "W plongé", expect="certificat", witness=(d == 3))
            if d == 4:
                W4 = {}
                for t in range(4):
                    J = [0] * 4
                    J[t] = 1
                    W4[tuple(J)] = F.one
                mp = [rand_injective(F, fmt[t], 2, rng) for t in range(4)]
                run_one(F, fmt, apply_maps(F, W4, [2, 2, 2, 2], mp)[0], rng, "W₄ plongé", expect="certificat", witness=False)
            n_cert = n_r2 = 0
            for _ in range(6 if d == 3 else 3):
                T = degenerate_sum3(F, fmt, rng)
                if T is None:
                    continue
                r = run_one(F, fmt, T, rng, "somme dégénérée de 3", witness=False)
                n_cert += r == "certificat"
                n_r2 += r == "rang≤2"
            T2 = sum_rank_ones(F, fmt, 2, rng)
            run_one(F, fmt, T2, rng, "rang exactement 2", expect="rang≤2", witness=False)


def t_solver():
    say("== Solveur gradué exact (lemme 1.2), petits formats, hors générateur")
    rng = random.Random(7)
    cases = []
    for name in ["F2", "F3", "F4", "F5", "F9"]:
        F = field(name)
        cases.append((F, [2, 2, 2], embedded_W(F, [2, 2, 2], rng), "W tourné"))
        cases.append((F, [2, 2, 2], sum_rank_ones(F, [2, 2, 2], 2, rng), "rang 2"))
        cases.append((F, [2, 2, 3], {J: F.rand(rng) for J in indices([2, 2, 3])}, "aléatoire 2×2×3"))
        cases.append((F, [2, 2, 3], sum_rank_ones(F, [2, 2, 3], 2, rng), "rang 2, 2×2×3"))
        for i in range(6):
            cases.append((F, [2, 2, 2], {J: F.rand(rng) for J in indices([2, 2, 2])}, f"aléatoire 2×2×2 nº {i + 1}"))
            T3 = degenerate_sum3(F, [2, 2, 3], rng)
            if T3:
                cases.append((F, [2, 2, 3], T3, f"somme dégénérée 2×2×3 nº {i + 1}"))
    for F, fmt, T, label in cases:
        R = Ring(F, fmt)
        res = []
        for k in (2, 3):
            ok, n = solve_graded(F, R, T, k)
            res.append(ok)
        D = next((3 * k for k, ok in zip((2, 3), res) if ok), None)
        mfr = max_flattening_rank(F, T, fmt)
        say(f"  {F.name} {fmt} {label} : certificat en degré 6 : {res[0]}, en degré 9 : {res[1]} → D = {D if D else '> 9'} ; aplat. max {mfr}")
        has = mfr >= 3 or case_B_search(F, T, fmt, rng) is not None
        want = (6 if F.char == 2 else 9) if has else None
        say(f"    classement indépendant (mineur 3 × 3 ou contraction trouvée) : {'rang > 2' if has else 'rang ≤ 2'} ; D prédit {want if want else '∞'}")
        if label.startswith("rang 2") and any(res):
            fail("rang 2 avec certificat")
        if D != want:
            fail(f"{label} : D = {D}, prédit {want}")


def t_border():
    say("== Rang 3 sur 𝔽₂ mais 2 sur 𝔽₄ : tranches I et C (polynôme caractéristique x² + x + 1)")
    F = field("F2")
    fmt = [2, 2, 2]
    T = {(0, 0, 0): 1, (1, 1, 0): 1, (0, 1, 1): 1, (1, 0, 1): 1, (1, 1, 1): 1}
    # rang sur 𝔽₂ : aucune combinaison non nulle des tranches n'est de rang 1 (pinceau sans racine)
    pencil = []
    for s, t in [(1, 0), (0, 1), (1, 1)]:
        M = [[(s * T.get((a, b, 0), 0) + t * T.get((a, b, 1), 0)) % 2 for b in range(2)] for a in range(2)]
        pencil.append((s, t, rank(F, M)))
    say(f"  rangs des tranches s·M1 + t·M2 sur 𝔽₂ : {pencil} → aucun rang 1, donc rang sur 𝔽₂ ≥ 3")
    # zéro commun sur 𝔽₄ : T = Σ_i x_i ⊗ y_i ⊗ z_i ; on cherche par force brute
    F4 = field("F4")
    T4 = dict(T)
    found = None
    vecs = [[a, b] for a in range(4) for b in range(4) if (a, b) != (0, 0)]
    for x1 in vecs:
        for y1 in vecs:
            for z1 in vecs:
                R1 = rank_one(F4, [x1, y1, z1])
                rest = {}
                for J in indices(fmt):
                    v = F4.sub(T4.get(J, 0), R1.get(J, 0))
                    if v:
                        rest[J] = v
                if rest and all(rank(F4, flattening(F4, rest, fmt, [t])[0]) == 1 for t in range(3)):
                    found = (x1, y1, z1)
                    break
            if found:
                break
        if found:
            break
    say(f"  décomposition en deux termes sur 𝔽₄ trouvée : {found is not None} (premier terme {found}) → rang 2 sur 𝔽̄₂, pas de certificat")
    R = Ring(F, fmt)
    res = [solve_graded(F, R, T, k)[0] for k in (2, 3)]
    say(f"  solveur sur 𝔽₂ : certificat en degré 6 : {res[0]}, en degré 9 : {res[1]}")
    say(f"  forme normale vers W : {to_W(F, T)}")
    if found is None or any(res):
        fail("tenseur de bord")
    return T


def t_axioms(T):
    say("== Avec axiomes de corps x² = x sur 𝔽₂ (hypothèse « variables libres » retirée), même tenseur")
    F = field("F2")
    fmt = [2, 2, 2]
    R = Ring(F, fmt)
    n = R.nvars

    def ml(mono):  # réduction multilinéaire : bitmask
        b = 0
        for v in mono:
            b |= 1 << v
        return b
    for D in range(3, 13):
        # vecteurs : polynômes multilinéaires (ensembles de bitmasks) de m·f_J, deg m ≤ D − 3, m multilinéaire
        basis = {}
        target_hit = False
        for J in indices(fmt):
            fJ = R.f(T, J)
            for dm in range(0, D - 2):
                for m in itertools.combinations(range(n), dm):
                    v = 0
                    s = {}
                    for mm in fJ:
                        key = ml(m + mm)
                        s[key] = s.get(key, 0) ^ 1
                    vec = 0
                    for key, c in s.items():
                        if c:
                            vec |= 1 << key
                    # élimination sur bits (pivot = bit le plus haut)
                    while vec:
                        h = vec.bit_length() - 1
                        if h in basis:
                            vec ^= basis[h]
                        else:
                            basis[h] = vec
                            break
        t = 1  # monôme 1 = bitmask 0 → bit 0
        while t:
            h = t.bit_length() - 1
            if h in basis:
                t ^= basis[h]
            else:
                break
        if t == 0:
            say(f"  avec x² = x : certificat (réduit multilinéaire) dès deg m + 3 ≤ {D}")
            return
    say("  avec x² = x : pas de certificat jusqu'au degré 12")


def t_car2brut():
    say("== Caractéristique 2 : minorant 2d sans graduation (tous les multiplicateurs de degré ≤ d − 1)")
    rng = random.Random(3)
    for name in ["F2", "F4"]:
        F = field(name)
        for fmt in [[2, 3, 4], [3, 3, 2]]:
            T = {J: F.rand(rng) for J in indices(fmt)}
            R = Ring(F, fmt)
            d = len(fmt)
            monos = [m for dg in range(d) for m in itertools.combinations_with_replacement(range(R.nvars), dg)]
            ok, ncol = solve_general(F, R, T, monos)
            say(f"  {F.name} {fmt} aléatoire : certificat de degré ≤ {2 * d - 1} (multiplicateurs quelconques de degré ≤ {d - 1}, {ncol} colonnes) : {ok}")
            if ok:
                fail("minorant 2d")


def t_unbalanced():
    say("== Nécessité de l'équilibrage dans le transport : certificat de W déséquilibré par une syzygie de Koszul")
    F = field("F5")
    rng = random.Random(11)
    fmt = [2, 2, 2, 2]
    T = embedded_W(F, fmt, rng)
    # forcer T à 4 modes actifs : W₄ tourné
    T4 = {}
    for t in range(4):
        J = [0] * 4
        J[t] = 1
        T4[tuple(J)] = F.one
    maps = [rand_injective(F, 2, 2, rng) for _ in range(4)]
    T = apply_maps(F, T4, fmt, maps)[0]
    res = case_B_search(F, T, fmt, rng)
    parts, mp = res
    fW, TW, gW = cert_W_from_draft(F, DRAFT)
    Rb = Ring(F, fW)
    # syzygie : g_b += h f_c, g_c −= h f_b, h = (X^{(s)}_{0,1})^3 concentré sur le bloc du paquet de taille 2
    h = {(Rb.var(0, 0, 1),) * 3: F.one}
    b, c = (0, 0, 0), (1, 1, 1)
    g2 = {J: dict(p) for J, p in gW.items()}
    Rb.addto(g2[b], Rb.mul(h, Rb.f(TW, c)))
    Rb.addto(g2[c], Rb.mul(h, Rb.f(TW, b)), F.neg(F.one))
    okb, Db, _ = verify_certificate(Rb, TW, g2)
    R, g = transport(F, fmt, T, parts, mp, fW, TW, g2)
    ok, D, _ = verify_certificate(R, T, g)
    R0, g0 = transport(F, fmt, T, parts, mp, fW, TW, gW)
    ok0, D0, _ = verify_certificate(R0, T, g0)
    say(f"  regroupement {parts} ; certificat de W déséquilibré : somme 1 {okb}, degré {Db}, équilibré {balanced(Rb, g2)}")
    say(f"  transport du certificat équilibré : degré {D0} ; du déséquilibré : somme 1 {ok}, degré {D} (> 3d = 12 : la graduation est nécessaire)")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "tout"
    t0 = time.time()
    if what in ("formats", "tout"):
        t_formats()
    if what in ("solveur", "tout"):
        t_solver()
    if what in ("bord", "axiomes", "tout"):
        T = t_border()
        if what != "bord":
            t_axioms(T)
    if what in ("car2brut", "tout"):
        t_car2brut()
    if what in ("desequilibre", "tout"):
        t_unbalanced()
    say(f"VERDICT : {'OK' if ALL_OK else 'ÉCHECS'} ({time.time() - t0:.1f} s)")


if __name__ == "__main__":
    main()
