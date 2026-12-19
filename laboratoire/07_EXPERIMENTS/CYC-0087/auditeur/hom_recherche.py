"""CYC-0087, auditeur : recherche d'homomorphismes G_{k,r} -> G_{k',r'} (bibliothèque standard).

Retour arrière avec filtrage des domaines (vérification en avant) et choix du sommet au plus
petit domaine. Chaque témoin trouvé est revérifié arête par arête. Une réponse « n'existe pas »
vient d'une recherche complète (aucun plafond atteint).
Usage : python3 -B hom_recherche.py k r k' r' [plafond]
"""
import sys
import time


def graphe(k, r):
    n = 2 * k + 1
    som = lambda v, i: i * n + (v % n)
    z = (r + 1) * n
    E = set()
    for v in range(n):
        w = (v + 1) % n
        E.add((som(v, 0), som(w, 0)))
        for i in range(r):
            E.add((som(v, i), som(w, i + 1)))
            E.add((som(w, i), som(v, i + 1)))
        E.add((z, som(v, r)))
    N = z + 1
    vois = {u: set() for u in range(N)}
    for a, b in E:
        vois[a].add(b)
        vois[b].add(a)
    return N, vois


def cherche(k, r, kp, rp, plafond=50_000_000):
    Ns, vs = graphe(k, r)
    Nd, vd = graphe(kp, rp)
    dom = {u: set(range(Nd)) for u in range(Ns)}
    h = {}
    noeuds = [0]

    def rec(dom):
        noeuds[0] += 1
        if noeuds[0] > plafond:
            raise TimeoutError
        libres = [u for u in range(Ns) if u not in h]
        if not libres:
            return True
        u = min(libres, key=lambda x: (len(dom[x]), -len(vs[x])))
        for x in sorted(dom[u]):
            h[u] = x
            nd = dict(dom)
            nd[u] = {x}
            ok = True
            for w in vs[u]:
                if w in h:
                    if h[w] not in vd[x]:
                        ok = False
                        break
                else:
                    nd[w] = dom[w] & vd[x]
                    if not nd[w]:
                        ok = False
                        break
            if ok and rec(nd):
                return True
            del h[u]
        return False

    t0 = time.time()
    try:
        trouve = rec(dom)
    except TimeoutError:
        return "indécidé", noeuds[0], time.time() - t0, None
    if trouve:
        assert all(h[b] in vd[h[a]] for a in range(Ns) for b in vs[a])
        return "existe", noeuds[0], time.time() - t0, dict(h)
    return "n'existe pas", noeuds[0], time.time() - t0, None


if __name__ == "__main__":
    k, r, kp, rp = map(int, sys.argv[1:5])
    plafond = int(sys.argv[5]) if len(sys.argv) > 5 else 50_000_000
    res, nds, dt, h = cherche(k, r, kp, rp, plafond)
    print(f"G_{{{k},{r}}} -> G_{{{kp},{rp}}} : {res} ({nds} noeuds, {dt:.1f} s)")
