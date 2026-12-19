"""Certificat exhaustif « rang > 4 » pour un vecteur à trois bits.

Toute écriture Psi = a1 g1 + ... + a4 g4 (termes distincts, indépendants,
indices i1 < i2 < i3 < i4 dans la liste des 1080 termes) se voit quand la
boucle passe par (g1, g2) = (i1, i2) : dans V / <Psi, g1, g2>, les images
de g3 et g4 (indices > i2) sont proportionnelles ou nulles.  Aucune
réduction par symétrie.  Calcul modulo P (premier = 1 mod 4), puis chaque
candidat est contrôlé modulo P2 et exactement sur Q(i) (certif.Certifier
.exact_dependent).  Les écritures en au plus 3 termes sont traitées à part
par certif.Certifier (rank_le1, rank_le2, rank_le3).

Usage : python3 -B rang4_3bits.py NOM [processus]
"""
import sys
import time
from multiprocessing import Pool
from stab import P
from certif import Certifier, gmod, proj_key
from stab import I

_cert = None
_psi = None


def _init(psi):
    global _cert, _psi
    _cert = Certifier(3)
    _psi = psi


def reduce_basis(vecs):
    basis, pivs = [], []
    for v in vecs:
        w = list(v)
        for b, pc in zip(basis, pivs):
            if w[pc]:
                f = w[pc]
                w = [(x - f * y) % P for x, y in zip(w, b)]
        pc = next((j for j, x in enumerate(w) if x), None)
        if pc is None:
            return None
        inv = pow(w[pc], P - 2, P)
        w = [x * inv % P for x in w]
        for t in range(len(basis)):
            if basis[t][pc]:
                f = basis[t][pc]
                basis[t] = [(x - f * y) % P for x, y in zip(basis[t], w)]
        basis.append(w)
        pivs.append(pc)
    return basis, pivs


def work(i1):
    cert, psi = _cert, _psi
    mods = cert.mods
    n = len(mods)
    pm = gmod(psi, P, I)
    nmod = 0
    exact = []
    for i2 in range(i1 + 1, n):
        rb = reduce_basis([pm, mods[i1], mods[i2]])
        if rb is None:
            # Psi, g1, g2 dépendants : rang <= 2, traité ailleurs ; contrôle exact
            nmod += 1
            if cert.exact_dependent(psi, [i1, i2]):
                exact.append((i1, i2))
            continue
        basis, pivs = rb
        table = {}
        for idx in range(i2 + 1, n):
            w = mods[idx]
            for b, pc in zip(basis, pivs):
                f = w[pc]
                if f:
                    w = [(x - f * y) % P for x, y in zip(w, b)]
            k = proj_key(w)
            if k is None:
                cand = [i1, i2, idx]
            elif k in table:
                cand = [i1, i2, table[k], idx]
            else:
                table[k] = idx
                continue
            nmod += 1
            if cert.exact_dependent(psi, cand):
                exact.append(tuple(cand))
                if len(exact) > 3:
                    return nmod, exact
    return nmod, exact


def rank_gt4(psi, procs=10, log=print):
    t0 = time.time()
    cert = Certifier(3)
    if cert.rank_le1(psi):
        return 1, None
    if cert.rank_le2(psi)[1]:
        return 2, cert.rank_le2(psi)[1][0]
    nm, ex = cert.rank_le3(psi, list(range(len(cert.states))), max_exact=1)
    if ex:
        return 3, ex[0]
    log(f"   rang >= 4 certifié ({time.time()-t0:.1f} s) ; test du rang 4 sur {procs} processus")
    tot = 0
    found = []
    with Pool(procs, initializer=_init, initargs=(psi,)) as pool:
        for nmod, exact in pool.imap_unordered(work, range(len(cert.states)), chunksize=4):
            tot += nmod
            found.extend(exact)
            if found:
                pool.terminate()
                break
    log(f"   candidats mod P : {tot} ; écritures exactes en 4 termes : {len(found)} ; durée {time.time()-t0:.0f} s")
    if found:
        return 4, found[0]
    return 5, None


def ctensor(*vs):
    out = [(1, 0)]
    for v in vs:
        new = []
        for b in v:
            for a in out:
                new.append((a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]))
        out = new
    return out


PHI = {"2": [(1, 0), (2, 0)], "i": [(0, 1), (1, 1)], "mi": [(0, -1), (1, -1)],
       "34": [(3, 0), (4, 0)]}

TARGETS = {
    "phi2_cube": ctensor(PHI["2"], PHI["2"], PHI["2"]),          # témoin : rang 4 attendu
    "phi2_phii_phimi": ctensor(PHI["2"], PHI["i"], PHI["mi"]),   # contraction de C_2^{(x)3}
    "phi2_phi2_phii": ctensor(PHI["2"], PHI["2"], PHI["i"]),
    "phi2_phii_phii": ctensor(PHI["2"], PHI["i"], PHI["i"]),
    "phii_phii_phimi": ctensor(PHI["i"], PHI["i"], PHI["mi"]),
    "phi2_phi2_phimi": ctensor(PHI["2"], PHI["2"], PHI["mi"]),
}

if __name__ == "__main__":
    name = sys.argv[1]
    procs = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    psi = TARGETS[name]
    print(f"== {name} : {psi}", flush=True)
    r, w = rank_gt4(psi, procs, log=lambda s: print(s, flush=True))
    if r <= 4:
        print(f"   RANG {r}, écriture : termes {w}")
    else:
        print("   RANG >= 5 (certifié)")
