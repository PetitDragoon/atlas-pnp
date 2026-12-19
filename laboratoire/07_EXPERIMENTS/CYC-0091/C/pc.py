# CYC-0091 explorateur C : degre du calcul polynomial (PC) sur F_p, petits cas, codage reduit.
# V_d = plus petit sous-espace de R_{<=d} contenant les E_uv et stable par f -> y*f (deg f <= d-1).
# Refutation PC de degre d <=> 1 dans V_d.
import sys, time
from ns import graphe

def pc(k, r, p, d, limite=600):
    V, E, idx, z = graphe(k, r)
    adj = [set() for _ in range(V)]
    for u, v in E: adj[u].add(v); adj[v].add(u)
    cid = {(): 0}; cdeg = [0]; cmon = [()]
    def col(m):
        c = cid.get(m)
        if c is None:
            c = len(cdeg); cid[m] = c; cdeg.append(len(m)); cmon.append(m)
        return c
    def ordre(c): return (cdeg[c], c)
    piv = {}
    file = []
    t0 = time.time()
    def ajouter(row):
        row = {c: x % p for c, x in row.items() if x % p}
        while row:
            lead = max(row, key=ordre)
            pr = piv.get(lead)
            if pr is None: break
            f = row[lead] * pow(pr[lead], p - 2, p) % p
            for c, x in pr.items():
                y = (row.get(c, 0) - f * x) % p
                if y: row[c] = y
                else: row.pop(c, None)
        if not row: return False
        lead = max(row, key=ordre)
        piv[lead] = row
        if cdeg[lead] <= d - 1: file.append(lead)
        return cdeg[lead] == 0
    def mult(row, lit):
        v, c = lit >> 1, lit & 1
        out = {}
        for col_, x in row.items():
            m = cmon[col_]
            ok = True
            for l in m:
                w, cw = l >> 1, l & 1
                if w == v:
                    if cw != c: ok = False
                    break
                if cw == c and w in adj[v]: ok = False; break
            if not ok: continue
            nm = tuple(sorted(set(m) | {lit}))
            cc = col(nm); out[cc] = (out.get(cc, 0) + x) % p
        return out
    for (u, v) in E:
        row = {}
        for a in (None, 0, 1):
            for b in (None, 0, 1):
                if a is not None and b is not None and a == b: continue
                lit = []; sg = 1
                if a is not None: lit.append(2 * u + a); sg = -sg
                if b is not None: lit.append(2 * v + b); sg = -sg
                c = col(tuple(sorted(lit))); row[c] = row.get(c, 0) + sg
        if ajouter(row): return True, len(piv), time.time() - t0
    while file:
        lead = file.pop()
        row = piv[lead]
        for lit in range(2 * V):
            if ajouter(mult(row, lit)): return True, len(piv), time.time() - t0
        if time.time() - t0 > limite: return None, len(piv), time.time() - t0
    return False, len(piv), time.time() - t0

if __name__ == '__main__':
    k, r, p, dmax = map(int, sys.argv[1:5])
    for d in range(2, dmax + 1):
        ok, rg, t = pc(k, r, p, d)
        print(f"PC G_{{{k},{r}}} p={p} d={d} refutation={ {True:'OUI', False:'non', None:'TEMPS'}[ok]} dim={rg} temps={t:.1f}s", flush=True)
        if ok: break
