"""Test certifie << rang <= 3 >> pour des fonctions de quatre variables.

Usage : python3 -B rang4.py NOM [--lent]
(--lent : version sequentielle de stab.rank3_search, toutes les collisions
verifiees en exact ; par defaut : rang3_rapide.rank3_parallel)
Cibles :
  c2c2         C_2 (x) C_2                         (lemme L5, reponse connue 3)
  ab:a,b       (a - delta) (x) (b - delta) sur F_2^2 x F_2^2, a, b dans
               {1, 2, 1+i, 1-i} : contractions de C_3 (x) C_3 (une variable
               de chaque bloc contractee par <0|, <+|, <+i| ou <-i|).
  pp:u,w       phi_u (x) phi_w (x) C_2 sur F_2 x F_2 x F_2^2, phi contraction
               d'une variable de C_2 : u dans {p:(1,2), i:(i,1+i), m:(-i,1-i)}.

Methode (voir stab.rank3_search) : orbites du premier terme sous un groupe de
symetries de la cible (verifie par programme), puis classes projectives de
tous les etats modulo vect(f, g1) dans F_P^16, collisions verifiees en
arithmetique exacte sur Q(i).  Aucune collision verifiee => R(f) >= 4.
"""
import sys
import time
from stab import (GQ, stabilizer_states, gl_matrices, block_perm, act, canon,
                  orbit_reps, rank3_search, rank2_search, clause, tensor, a_minus_delta,
                  to_gq, check_identity)

WORKERS = 11
VALS = {"1": GQ(1), "2": GQ(2), "1+i": GQ(1, 1), "1-i": GQ(1, -1)}
PHI = {"p": [GQ(1), GQ(2)], "i": [GQ(0, 1), GQ(1, 1)], "m": [GQ(0, -1), GQ(1, -1)]}


def proportional(u, v):
    """u = lambda v exactement ?"""
    lam = None
    for a, b in zip(u, v):
        if b.iszero():
            if not a.iszero():
                return False
            continue
        r = a * b.inv()
        if lam is None:
            lam = r
        elif not (r - lam).iszero():
            return False
    return lam is not None


def permute_gq(perm, f, conj=False):
    out = [None] * len(f)
    for z, v in enumerate(f):
        out[perm[z]] = GQ(v.a, -v.b) if conj else v
    return out


def swap_perm(n, pos1, pos2):
    """Echange des bits pos1 et pos2."""
    perm = []
    for z in range(1 << n):
        b1 = (z >> pos1) & 1
        b2 = (z >> pos2) & 1
        w = z & ~((1 << pos1) | (1 << pos2))
        perm.append(w | (b2 << pos1) | (b1 << pos2))
    return perm


def build(name):
    if name == "c2c2":
        f = tensor(clause(2), clause(2))
        blocks = [2, 2]
        extra = [block_swap_22()]
    elif name.startswith("ab:"):
        a, b = name[3:].split(",")
        f = tensor(a_minus_delta(VALS[a]), a_minus_delta(VALS[b]))
        blocks = [2, 2]
        extra = [block_swap_22()]
    elif name.startswith("pp:"):
        u, w = name[3:].split(",")
        f = tensor(PHI[u], PHI[w], clause(2))
        blocks = [1, 1, 2]
        extra = [swap_perm(4, 0, 1)]
    elif name.startswith("ks:"):
        K = k_list()[int(name[3:])]
        f = tensor(K, clause(2))
        blocks = [1, 1, 2]
        extra = [swap_perm(4, 0, 1)]
    else:
        raise SystemExit("cible inconnue")
    return f, blocks, extra


def k_list():
    """Contractions de C_2 (x) C_2 sur une variable de chaque bloc par un
    terme s de F_2^2 : K(x1, y1) = sum_{a,b} s(a,b) C_2(x1,a) C_2(y1,b).
    Liste dedoublonnee a un scalaire pres, termes elementaires exclus
    (ordre deterministe)."""
    from stab import IEX
    C2 = clause(2)
    out = []
    seen = []
    for st in stabilizer_states(2):
        K = []
        for z in range(4):
            x1, y1 = z & 1, z >> 1
            acc = GQ(0)
            for a in range(2):
                for b in range(2):
                    sv = st[a | (b << 1)]
                    if sv >= 0:
                        acc = acc + IEX[sv] * C2[x1 | (a << 1)] * C2[y1 | (b << 1)]
            K.append(acc)
        if all(v.iszero() for v in K):
            continue
        if any(proportional(K, k2) for k2 in seen):
            continue
        seen.append(K)
        out.append(K)
    return out


def block_swap_22():
    return [((z >> 2) & 3) | ((z & 3) << 2) for z in range(16)]


def main():
    name = sys.argv[1]
    f, blocks, extra = build(name)
    t0 = time.time()
    states = stabilizer_states(4)
    # groupe : produit des GL par bloc, echanges de blocs, conjugaison ;
    # on ne garde que les generateurs qui fixent f a un scalaire pres.
    gens = []
    for pos, kb in enumerate(blocks):
        for M in gl_matrices(kb):
            mats = []
            for pos2, kb2 in enumerate(blocks):
                mats.append(M if pos2 == pos else tuple(1 << j for j in range(kb2)))
            gens.append(block_perm(blocks, mats))
    gens += extra
    kept = [p for p in gens if proportional(permute_gq(p, f), f)]
    conj_ok = proportional([GQ(v.a, -v.b) for v in f], f)
    print(f"cible {name} : {len(states)} etats ; generateurs gardes "
          f"{len(kept)}/{len(gens)} ; conjugaison {'oui' if conj_ok else 'non'}",
          flush=True)
    if "--sans-symetrie" in sys.argv:
        kept, conj_ok = [], False
        print("  option --sans-symetrie : chaque etat est son propre representant")
    reps, sizes = orbit_reps(states, kept, conj=conj_ok)
    assert sum(sizes) == len(states)
    print(f"orbites du premier terme : {len(reps)} (taille max {max(sizes)})",
          flush=True)
    f2, n2 = rank2_search(f, states)
    print(f"test exhaustif rang <= 2 (toutes les paires, sans symetrie) : "
          f"{n2} candidats mod P, {len(f2)} ecritures exactes", flush=True)
    for terms, sol in f2:
        print("  RANG <= 2 :", [str(c) for c in sol], terms)
    if "--lent" in sys.argv:
        found, stats = rank3_search(f, states, reps, verbose=True)
    else:
        from rang3_rapide import rank3_parallel
        found, stats = rank3_parallel(f, states, reps, workers=WORKERS,
                                      log=lambda m: print(m, flush=True))
    dt = time.time() - t0
    if found:
        print(f"ECRITURE A <= 3 TERMES TROUVEE ({len(found)} au total, 3 affichees) :")
        for item in found[:3]:
            if item[0] == "degenere":
                print("  cas degenere", item)
                continue
            terms, sol = item
            ok = check_identity(terms, sol, f)
            for g, c in zip(terms, sol):
                print("  coef", c, "terme", g)
            print("  verification exacte sur les 16 valeurs :", ok)
            nz = sum(1 for c in sol if not c.iszero())
            print("  nombre de termes de coefficient non nul :", nz)
    else:
        print("AUCUNE ecriture a <= 3 termes : R >= 4 (certifie).")
    print("statistiques :", stats, f"; temps {dt:.1f} s")


if __name__ == "__main__":
    main()
