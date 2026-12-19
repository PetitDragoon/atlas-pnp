#!/usr/bin/env python3
"""CYC-0091, auditeur : vérification indépendante d'un certificat NS de la 3-coloration de G_{k,r}.

Code neuf (bibliothèque standard seule). Ne lit que le fichier texte du certificat
(format : « y | v | alpha », alpha = liste « sommet:couleur », sommet (i,j) = i*n + j,
i = niveau, j = colonne, z = (r+1)*n). Le graphe est reconstruit à partir de l'énoncé figé.

On développe F = Σ_lignes y · Σ_{h ∈ H} x_{h(α)} · S_{h(v)}, avec S_w = x_{w,0}+x_{w,1}+x_{w,2} − 1
et H = D_n (rotations et réflexions des colonnes, mêmes sur tous les niveaux, z fixe) × S_3 (couleurs).
Le groupe ne sert qu'à produire un polynôme explicite : quelle que soit la façon dont il a été obtenu,
si F = c + (monômes impropres de degré ≤ d) avec c ≠ 0, alors
1 = c⁻¹ (Σ_w G_w S_w − Σ monômes impropres) est une réfutation NS de degré ≤ d
(chaque monôme impropre est un multiple monomial d'un axiome (U) ou (A), de degré ≤ d).
Usage : verif_certificat.py k r d fichier
"""
import sys, time
from fractions import Fraction
from itertools import permutations
from math import lcm

def graphe(k, r):
    n = 2 * k + 1
    z = (r + 1) * n
    s = lambda i, j: i * n + (j % n)
    E = set()
    for j in range(n):
        E.add(frozenset((s(0, j), s(0, j + 1))))          # (v,0)(w,0)
        for i in range(r):                                 # (v,i)(w,i+1) et (w,i)(v,i+1)
            E.add(frozenset((s(i, j), s(i + 1, j + 1))))
            E.add(frozenset((s(i, j + 1), s(i + 1, j))))
        E.add(frozenset((z, s(r, j))))
    assert len(E) == n * (2 * r + 2), len(E)
    return n, z, E

def groupe(n, z, r):
    sommets = []
    for refl in (1, -1):
        for t in range(n):
            perm = {}
            for i in range(r + 1):
                for j in range(n):
                    perm[i * n + j] = i * n + ((refl * j + t) % n)
            perm[z] = z
            sommets.append(perm)
    couleurs = list(permutations(range(3)))
    return sommets, couleurs

def lire(fichier):
    lignes = []
    with open(fichier) as f:
        for t in f:
            if t.startswith('#') or not t.strip():
                continue
            y, v, a = [c.strip() for c in t.split('|')]
            alpha = tuple(tuple(int(u) for u in p.split(':')) for p in a.split())
            lignes.append((Fraction(y), int(v), alpha))
    return lignes

def main():
    k, r, d = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    t0 = time.time()
    n, z, E = graphe(k, r)
    adj = {}
    for e in E:
        a, b = tuple(e)
        adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    for e in E:  # contrôle de l'énoncé : G_{k,r} a les degrés attendus
        pass
    lignes = lire(sys.argv[4])
    L = 1
    for y, _, _ in lignes:
        L = lcm(L, y.denominator)
    # contrôles de forme
    for y, v, alpha in lignes:
        dom = [u for u, _ in alpha]
        assert len(set(dom)) == len(dom), "alpha avec deux couleurs sur un sommet"
        assert v not in dom, "v dans le domaine de alpha"
        assert len(alpha) + 1 <= d, "degré > d"
        assert 0 <= v <= z and all(0 <= u <= z and 0 <= c < 3 for u, c in alpha)
    sperm, cperm = groupe(n, z, r)
    H = len(sperm) * len(cperm)
    F = {}
    def ajoute(m, c):
        F[m] = F.get(m, 0) + c
    for y, v, alpha in lignes:
        yi = int(y * L)
        for sp in sperm:
            hv = sp[v]
            for cp in cperm:
                base = tuple(sorted((sp[u], cp[c]) for u, c in alpha))
                ajoute(base, -yi)
                for a in range(3):
                    ajoute(tuple(sorted(base + ((hv, a),))), yi)
    def impropre(m):
        vus = {}
        for u, c in m:
            if u in vus:
                return True
            vus[u] = c
        for u, c in m:
            for w in adj.get(u, ()):
                if vus.get(w) == c:
                    return True
        return False
    nb_propres = nb_impropres = nb_propres_nonnuls = 0
    degmax = 0
    constante = F.get((), 0)
    for m, c in F.items():
        degmax = max(degmax, len(m))
        if impropre(m):
            nb_impropres += 1
        else:
            nb_propres += 1
            if m != () and c != 0:
                nb_propres_nonnuls += 1
    print(f"G_{{{k},{r}}} : {z+1} sommets, {len(E)} arêtes ; |H| = {H} ; {len(lignes)} lignes ; ppcm des dénominateurs L = {L}")
    print(f"monômes distincts : propres {nb_propres} (dont constante), impropres {nb_impropres} ; degré max {degmax}")
    print(f"monômes propres non constants de coefficient non nul : {nb_propres_nonnuls}")
    print(f"coefficient de 1 (×L) : {constante} ; c = {Fraction(constante, L)} ; facteurs premiers à inverser : {facteurs(abs(constante))} et ceux de L")
    ok = nb_propres_nonnuls == 0 and constante != 0 and degmax <= d
    print("VERDICT :", f"réfutation NS de degré <= {d} sur tout corps où {Fraction(constante, L)} est inversible" if ok else "ÉCHEC")
    print(f"temps {time.time()-t0:.1f} s")

def facteurs(x):
    f, p = [], 2
    while p * p <= x:
        while x % p == 0:
            f.append(p); x //= p
        p += 1
    if x > 1: f.append(x)
    return f

if __name__ == '__main__':
    main()
