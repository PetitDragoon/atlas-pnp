"""R2 : recompte des symétries pliées et idempotentes aux arités 3, 4, 5 (et 6 par un énumérateur
à propagation), des unates, et de l'arité où la majorité cesse d'être une symétrie.

    python3 -B r2_recompte.py
"""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import noyau as K


def enumerer_brut(n):
    """Toutes les fonctions pliées idempotentes, filtrées par les clauses, puis recontrôlées
    une à une par le contrôle direct est_symetrie (indépendant des clauses)."""
    cl = K.clauses_symetrie(n)
    nv = (1 << (n - 1)) - 1
    res = []
    for m in range(1 << nv):
        vrais = {x for x in range(1, nv + 1) if m >> (x - 1) & 1}
        ok = True
        for c in cl:
            if not any((l > 0 and l in vrais) or (l < 0 and -l not in vrais) for l in c):
                ok = False
                break
        if ok:
            res.append(K.valeurs_depuis_modele(vrais, n))
    return cl, res


def enumerer_propagation(n):
    """Énumération complète par retour arrière avec propagation unitaire (sans solveur externe)."""
    cl = K.clauses_symetrie(n)
    nv = (1 << (n - 1)) - 1
    occ = {}
    for k, c in enumerate(cl):
        for l in c:
            occ.setdefault(-l, []).append(k)   # clauses rendues plus dures quand l devient faux
    ordre = sorted(range(1, nv + 1), key=lambda x: (bin(x).count("1"), x))
    val = {}
    compte = 0
    sols = []

    def propager(l, trace):
        pile = [l]
        while pile:
            l = pile.pop()
            v = abs(l)
            if v in val:
                if val[v] != (l > 0):
                    return False
                continue
            val[v] = l > 0
            trace.append(v)
            for k in occ.get(l, []):
                libres = []
                sat = False
                for m in cl[k]:
                    a = abs(m)
                    if a in val:
                        if val[a] == (m > 0):
                            sat = True
                            break
                    else:
                        libres.append(m)
                if sat:
                    continue
                if not libres:
                    return False
                if len(libres) == 1:
                    pile.append(libres[0])
        return True

    # clauses unitaires initiales
    trace0 = []
    for c in cl:
        if len(c) == 1 and not propager(c[0], trace0):
            return cl, 0, []

    def rec(idx):
        nonlocal compte
        while idx < len(ordre) and ordre[idx] in val:
            idx += 1
        if idx == len(ordre):
            compte += 1
            if len(sols) < 200000:
                sols.append({v for v, b in val.items() if b})
            return
        v = ordre[idx]
        for l in (-v, v):
            trace = []
            if propager(l, trace):
                rec(idx + 1)
            for u in trace:
                del val[u]

    rec(0)
    return cl, compte, sols


def main():
    print("== R2 : recompte indépendant ==")
    for n in (3, 4, 5):
        t0 = time.time()
        cl, res = enumerer_brut(n)
        controle = all(K.est_symetrie(f, n) for f in res)
        un = sum(1 for f in res if K.est_unate(f, n)[0])
        print(f"arité {n} : {len(cl)} clauses ; {len(res)} symétries pliées idempotentes ; "
              f"{un} unates, {len(res) - un} non unates ; contrôle direct de chacune : {controle} "
              f"({time.time() - t0:.1f} s)", flush=True)
    # cohérence des deux énumérateurs à l'arité 5
    cl, c5, _ = enumerer_propagation(5)
    print(f"arité 5, énumérateur à propagation : {c5} (doit égaler le brut)", flush=True)
    t0 = time.time()
    cl, c6, sols6 = enumerer_propagation(6)
    un6 = sum(1 for s in sols6 if K.est_unate(K.valeurs_depuis_modele(s, 6), 6)[0])
    print(f"arité 6 : {len(cl)} clauses ; {c6} symétries ; {un6} unates ({time.time() - t0:.1f} s)", flush=True)

    print("== Majorité ==")
    for n in range(3, 16, 2):
        # contrôle par compositions : la majorité ne dépend que des tailles des classes
        ok = majorite_symetrie(n)
        print(f"arité {n} : majorité symétrie = {ok}", flush=True)
    for n in (3, 5, 7, 9):
        print(f"   contrôle direct arité {n} : {K.est_symetrie(K.majorite(n), n)}", flush=True)


def compositions(n, k):
    if k == 1:
        yield (n,)
        return
    for a in range(n + 1):
        for r in compositions(n - a, k - 1):
            yield (a,) + r


def majorite_symetrie(n, temoin=False):
    """Pour une fonction symétrique, seules comptent les tailles s_a des classes : la ligne j a
    pour poids la somme des s_a sur les mots a de lettre j égale à 1."""
    for s in compositions(n, 6):
        poids = [sum(s[a] for a in range(6) if K.LETTRE[a][j]) for j in range(5)]
        if all(2 * w < n for w in poids):
            return (False, s, poids) if temoin else False
    return True


if __name__ == "__main__":
    main()
    print("témoin d'échec de la majorité à l'arité 9 :", majorite_symetrie(9, temoin=True))
