"""O1 · Recompte indépendant des symétries pliées et idempotentes du cas nº 16 (CYC-0082, explorateur B).

Arités 3, 4, 5 : énumération exhaustive des tables pliées et idempotentes, chacune contrôlée par
noyau.est_symetrie (parcours sans clauses). Contre-épreuve : nombre de tables satisfaisant les clauses
de noyau.clauses_preservation (produit cartésien), qui doit coïncider.
Arité 6 : compte par retour arrière sur les clauses (2^31 tables, élagage), si demandé.

    python3 -B recompte.py          # arités 3 à 5, majorité 3 à 21
    python3 -B recompte.py 6        # ajoute l'arité 6
"""
import sys, time
import noyau as N


def tables_pliees_idempotentes(n):
    libres = [x for x in range(1, 1 << (n - 1))]          # coordonnée n-1 à 0, x != 0
    plein = (1 << n) - 1
    for m in range(1 << len(libres)):
        t = [0] * (1 << n)
        t[plein] = 1
        for k, x in enumerate(libres):
            b = (m >> k) & 1
            t[x] = b
            t[plein ^ x] = 1 - b
        yield t


def compte_exhaustif(n):
    tot = uni = 0
    cl = N.clauses_preservation(n)
    tot2 = 0
    for t in tables_pliees_idempotentes(n):
        ok = N.est_symetrie(t, n)
        ok2 = all(any(t[x] for x in c) for c in cl)
        assert ok == ok2, "désaccord entre les deux contrôles"
        if ok:
            tot += 1
            if N.est_unate(t, n):
                uni += 1
    return tot, uni


def compte_retour_arriere(n):
    """Compte les modèles du CNF plié par retour arrière (variables 1..2^{n-1}-1)."""
    cnf = N.cnf_pliee(n, N.clauses_preservation(n))
    nv = (1 << (n - 1)) - 1
    # chaque clause est surveillée par sa variable de plus grand indice
    par_der = [[] for _ in range(nv + 1)]
    for c in cnf:
        par_der[max(abs(l) for l in c)].append(c)
    val = [None] * (nv + 1)

    def rec(v):
        if v > nv:
            return 1
        tot = 0
        for b in (False, True):
            val[v] = b
            if all(any((val[abs(l)] if l > 0 else not val[abs(l)]) for l in c) for c in par_der[v]):
                tot += rec(v + 1)
        val[v] = None
        return tot

    return rec(1), len(cnf)


if __name__ == "__main__":
    t0 = time.time()
    for n in (3, 4, 5):
        tot, uni = compte_exhaustif(n)
        print(f"arité {n} : {tot} symétries pliées et idempotentes, dont {uni} unates ({time.time() - t0:.1f} s)", flush=True)
    for n in range(3, 22, 2):
        ok = N.est_symetrie(N.majorite(n), n) if n <= 13 else None
        print(f"majorité d'arité {n} : {'symétrie' if ok else ('non' if ok is False else 'non calculé ici')}", flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "6":
        k, nc = compte_retour_arriere(6)
        print(f"arité 6 : {k} symétries pliées et idempotentes ({nc} clauses pliées, {time.time() - t0:.0f} s)")
