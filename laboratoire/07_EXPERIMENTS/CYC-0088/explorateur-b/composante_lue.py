"""CYC-0088, exploration B : expérience O8 (bibliothèque standard seulement).

Pour f_n(Z) = sum_x c_x Z_{1,x1}...Z_{n,xn} (2n variables, ordre Z_{i,b} -> indice 2(i-1)+b),
construit plusieurs circuits (programmes en ligne droite), vérifie lesquels coïncident avec f_n
sur tout {0,1}^{2n} (calcul fonctionnel), puis calcule pour chacun :
  Q1  la projection sur le motif (monômes Z_{1,x1}...Z_{n,xn}) de la composante de degré n de [C]
      -- la seule donnée sur le circuit que lisent la borne de bord et la conclusion (l. 289-346) ;
  Q2  la composante de degré n complète (égale à f_n ?) ;
  Q3  le décalage de Kronecker  sum_nu a^{e(nu)} [C]_{n,nu}  (avis de la l. 522), en des points a
      non booléens (entiers modulo un grand premier ; GF(256) en caractéristique 2) ;
  Q4  la projection sur le motif de la multilinéarisée ML([C]), calculée par Möbius à partir des
      seules valeurs du circuit sur le cube (donnée de sorte V).
Les c_x du texte (comptes de chemins d'une machine universelle) ne sont pas explicites : ce sont
des paramètres (--table). Usage : python3 -I composante_lue.py [n] [graine]
"""
import itertools, random, sys

# ---------- polynômes formels : dict exposants -> coefficient entier ----------
def padd(P, Q, s=1):
    R = dict(P)
    for m, v in Q.items():
        R[m] = R.get(m, 0) + s * v
        if R[m] == 0: del R[m]
    return R
def pmul(P, Q):
    R = {}
    for m1, v1 in P.items():
        for m2, v2 in Q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            R[m] = R.get(m, 0) + v1 * v2
    return {m: v for m, v in R.items() if v != 0}
def pmod(P, p):
    return {m: v % p for m, v in P.items() if v % p}
def deg_comp(P, d):
    return {m: v for m, v in P.items() if sum(m) == d}

# ---------- circuits : liste de portes ----------
# ('x', i) | ('k', c) | ('+', j, k) | ('-', j, k) | ('*', j, k) ; la sortie est la dernière porte
def formal(C, N):
    vals = []
    for g in C:
        if g[0] == 'x':
            m = [0] * N; m[g[1]] = 1; vals.append({tuple(m): 1})
        elif g[0] == 'k':
            vals.append({tuple([0] * N): g[1]} if g[1] else {})
        elif g[0] == '+': vals.append(padd(vals[g[1]], vals[g[2]]))
        elif g[0] == '-': vals.append(padd(vals[g[1]], vals[g[2]], -1))
        else: vals.append(pmul(vals[g[1]], vals[g[2]]))
    return vals[-1]
def evaluate(C, point, add, sub, mul, const):
    vals = []
    for g in C:
        if g[0] == 'x': vals.append(point[g[1]])
        elif g[0] == 'k': vals.append(const(g[1]))
        elif g[0] == '+': vals.append(add(vals[g[1]], vals[g[2]]))
        elif g[0] == '-': vals.append(sub(vals[g[1]], vals[g[2]]))
        else: vals.append(mul(vals[g[1]], vals[g[2]]))
    return vals[-1]

class Builder:
    def __init__(self, C=None): self.C = list(C or [])
    def g(self, *gate): self.C.append(gate); return len(self.C) - 1

def idx(i, b): return 2 * i + b          # Z_{i+1,b}

def circuit_syn(n, c):
    """Formule directe : sum_x c_x prod_i Z_{i,x_i} (circuit syntaxique, [C] = f_n)."""
    B = Builder(); acc = B.g('k', 0)
    for x in itertools.product((0, 1), repeat=n):
        t = B.g('k', c[x])
        for i in range(n): t = B.g('*', t, B.g('x', idx(i, x[i])))
        acc = B.g('+', acc, t)
    return B.C

def perturb_pattern(C, n):
    """C + (Z_{1,0}^2 - Z_{1,0}) * Z_{2,0} ... Z_{n,0} : témoin C' (n + 3 portes de plus)."""
    B = Builder(C); out = len(C) - 1
    z = B.g('x', idx(0, 0)); s = B.g('-', B.g('*', z, z), z)
    for i in range(1, n): s = B.g('*', s, B.g('x', idx(i, 0)))
    B.g('+', out, s); return B.C

def add_high_order(C, n):
    """C + (Z_{1,0}^2 - Z_{1,0})^(n+1) : élément de I^(n+1), contrôle (l'étape doit tenir)."""
    B = Builder(C); out = len(C) - 1
    z = B.g('x', idx(0, 0)); s = B.g('-', B.g('*', z, z), z); t = s
    for _ in range(n): t = B.g('*', t, s)
    B.g('+', out, t); return B.C

def kill_degree_n(C, n, c):
    """C + sum_x c_x (Z_{1,x1}^2 - Z_{1,x1}) Z_{2,x2}..Z_{n,xn} : témoin additif général,
    composante de degré n annulée (variante de C_0 écrite comme C + élément de I)."""
    B = Builder(C); acc = len(C) - 1
    for x in itertools.product((0, 1), repeat=n):
        if c[x] == 0: continue
        z = B.g('x', idx(0, x[0])); t = B.g('-', B.g('*', z, z), z)
        for i in range(1, n): t = B.g('*', t, B.g('x', idx(i, x[i])))
        acc = B.g('+', acc, B.g('*', B.g('k', c[x]), t))
    return B.C

# ---------- GF(256) pour des points non booléens en caractéristique 2 ----------
def gf_mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        a <<= 1
        if a & 0x100: a ^= 0x11B
        b >>= 1
    return r
def gf_pow(a, e):
    r = 1
    while e:
        if e & 1: r = gf_mul(r, a)
        a = gf_mul(a, a); e >>= 1
    return r

def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 88
    rng = random.Random(seed); N = 2 * n
    c = {x: rng.randint(1, 5) for x in itertools.product((0, 1), repeat=n)}   # table paramètre
    f = {}
    for x, v in c.items():
        m = [0] * N
        for i in range(n): m[idx(i, x[i])] = 1
        f[tuple(m)] = v
    pattern = {x: tuple(1 if j in {idx(i, x[i]) for i in range(n)} else 0 for j in range(N)) for x in c}

    Csyn = circuit_syn(n, c)
    # témoin C_0 construit directement (substitution des carrés), sans recâblage délicat :
    B = Builder(); acc = B.g('k', 0)
    sq = {}
    for b in (0, 1):
        v = B.g('x', idx(0, b)); sq[b] = B.g('*', v, v)
    for x in itertools.product((0, 1), repeat=n):
        t = B.g('k', c[x]); t = B.g('*', t, sq[x[0]])
        for i in range(1, n): t = B.g('*', t, B.g('x', idx(i, x[i])))
        acc = B.g('+', acc, t)
    C0 = B.C
    circuits = [
        ('C_syn  (syntaxique)', Csyn),
        ('C_0    (carrés sur le groupe 1)', C0),
        ("C'     (C_syn + (Z10^2-Z10)Z20..Zn0)", perturb_pattern(Csyn, n)),
        ('C_kill (C_syn + élément de I, [C]_n = 0)', kill_degree_n(Csyn, n, c)),
        ('C_ord  (C_syn + (Z10^2-Z10)^(n+1))', add_high_order(Csyn, n)),
    ]
    P_BIG = 1000003
    a_points = [3, 7, 12345]
    def e(nu): return sum(nu[j] * (n + 1) ** j for j in range(N))
    print(f"n = {n}, graine = {seed}, table c = {c}")
    for name, C in circuits:
        P = formal(C, N)
        print(f"\n== {name} : {len(C)} portes, degré formel {max((sum(m) for m in P), default=0)}")
        for p, label in ((None, 'Z (car. 0)'), (2, 'F_2'), (3, 'F_3')):
            Pp = P if p is None else pmod(P, p)
            fp = f if p is None else pmod(f, p)
            # (V) fonctionnel ?
            ok = True
            for a in itertools.product((0, 1), repeat=N):
                vC = evaluate(C, a, lambda u, v: u + v, lambda u, v: u - v, lambda u, v: u * v, lambda k: k)
                vf = sum(cx for x, cx in c.items() if all(a[idx(i, x[i])] for i in range(n)))
                if (vC - vf) % p if p else vC != vf:
                    ok = False; break
            comp = deg_comp(Pp, n)
            Q1 = {x: comp.get(pattern[x], 0) for x in c}
            target = {x: (c[x] % p if p else c[x]) for x in c}
            Q2 = (comp == deg_comp(fp, n))
            # (V) Möbius : motif de ML([C]) à partir des valeurs sur le cube
            Q4 = {}
            for x in c:
                S = [idx(i, x[i]) for i in range(n)]; tot = 0
                for T in itertools.product((0, 1), repeat=n):
                    pt = [0] * N
                    for j, bit in zip(S, T): pt[j] = bit
                    vC = evaluate(C, pt, lambda u, v: u + v, lambda u, v: u - v, lambda u, v: u * v, lambda k: k)
                    tot += (-1) ** (n - sum(T)) * vC
                Q4[x] = tot % p if p else tot
            print(f"  [{label}] fonctionnel sur le cube : {ok} | Q2 [C]_n = f_n : {Q2} | "
                  f"Q1 motif de [C]_n = c : {Q1 == target} (Q1 = {Q1}) | Q4 motif de ML = c : {Q4 == target}")
        # (E) décalage de Kronecker, car. 0 réduite modulo un grand premier, et car. 2 dans GF(256)
        comp = deg_comp(P, n); compf = deg_comp(f, n)
        offs = [(sum(v * pow(a, e(m), P_BIG) for m, v in comp.items()) % P_BIG,
                 sum(v * pow(a, e(m), P_BIG) for m, v in compf.items()) % P_BIG) for a in a_points]
        comp2 = pmod(comp, 2); compf2 = pmod(compf, 2)
        def off2(cmp, a):
            r = 0
            for m, v in cmp.items():
                if v % 2: r ^= gf_pow(a, e(m))
            return r
        offs2 = [(off2(comp2, a), off2(compf2, a)) for a in (2, 3, 0x53)]
        print(f"  [E] décalages l. 522 (circuit, cible) mod {P_BIG} : {offs}")
        print(f"  [E] décalages l. 522 (circuit, cible) dans GF(256)  : {offs2}")
    # contrôle du constat 1 : tout P homogène de degré n est la composante de degré n d'un élément de I
    allmon = [m for m in itertools.product(range(n + 1), repeat=N) if sum(m) == n]
    bad = 0
    for trial in range(20):
        Ptarget = {m: rng.randint(-3, 3) for m in rng.sample(allmon, min(5, len(allmon)))}
        Ptarget = {m: v for m, v in Ptarget.items() if v}
        Q = {}
        for m, v in Ptarget.items():
            k = next(j for j in range(N) if m[j] > 0)
            rest = list(m); rest[k] -= 1
            zk = [0] * N; zk[k] = 1; zk2 = [0] * N; zk2[k] = 2
            gen = {tuple(zk2): 1, tuple(zk): -1}             # Z_k^2 - Z_k
            Q = padd(Q, pmul(gen, {tuple(rest): -v}))
        if deg_comp(Q, n) != Ptarget: bad += 1
        for a in itertools.product((0, 1), repeat=N):        # Q nul sur le cube
            val = sum(v * all(a[j] or e_ == 0 for j, e_ in enumerate(m)) for m, v in Q.items())
            if val != 0: bad += 1; break
    print(f"\nConstat 1 (m = 1), 20 essais aléatoires : {'vérifié' if bad == 0 else 'ÉCHEC'}")

if __name__ == '__main__':
    main()
