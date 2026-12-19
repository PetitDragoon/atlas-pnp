#!/usr/bin/env python3
"""CYC-0096, C.  Certificat de degré 2d en caractéristique 2, sous forme close.

Si q est une forme quadratique nulle (coefficient par coefficient) sur les
tenseurs de rang un, de forme polaire B, avec B(T, .) = 0 et q(T) = 1, alors
sur F_2 :
        1 = q(T) = sum_b ( sum_a B_ab u_a ) f_b  +  sum_{a<=b} q_ab f_a f_b ,
où u_a = prod_t V^{(t)}_{a_t,1}.  On le vérifie ici en développant.
  I3 : q = somme des trois mineurs principaux 2x2 (sigma_2).
  W  : q = somme des trois mineurs 2x2 « u_{e_s} u_{e_t} - u_0 u_{e_s+e_t} ».
"""
import itertools

def check(dims, T, q):
    d = len(dims)
    var = {}
    for t in range(d):
        for a in range(dims[t]):
            for i in range(2):
                var[(t, a, i)] = len(var)
    idx = list(itertools.product(*[range(n) for n in dims]))
    def u(a, i):
        return tuple(sorted(var[(t, a[t], i)] for t in range(d)))
    f = {}
    for a in idx:
        p = {u(a, 0): 1, u(a, 1): 1}
        if T.get(a, 0) % 2:
            p[()] = 1
        f[a] = p
    def mul(p1, p2):
        out = {}
        for m1, c1 in p1.items():
            for m2, c2 in p2.items():
                m = tuple(sorted(m1 + m2))
                out[m] = (out.get(m, 0) + c1 * c2) % 2
        return {m: c for m, c in out.items() if c}
    def add(p1, p2):
        out = dict(p1)
        for m, c in p2.items():
            out[m] = (out.get(m, 0) + c) % 2
        return {m: c for m, c in out.items() if c}
    # conditions sur q (mod 2)
    B = {}
    for (a, b), c in q.items():
        if a != b:
            B[(a, b)] = B.get((a, b), 0) + c
            B[(b, a)] = B.get((b, a), 0) + c
    qT = sum(c * T.get(a, 0) * T.get(b, 0) for (a, b), c in q.items()) % 2
    grad = all(sum(B.get((a, b), 0) * T.get(b, 0) for b in idx) % 2 == 0 for a in idx)
    tot = {}
    for b in idx:
        g = {}
        for a in idx:
            if B.get((a, b), 0) % 2:
                g = add(g, {u(a, 0): 1})
        tot = add(tot, mul(g, f[b]))
    for (a, b), c in q.items():
        if c % 2:
            tot = add(tot, mul(f[a], f[b]))
    return qT, grad, tot == {(): 1}

I3 = {(0, 0): 1, (1, 1): 1, (2, 2): 1}
qI3 = {}
for a in range(3):
    for b in range(a + 1, 3):
        qI3[((a, a), (b, b))] = 1
        qI3[((a, b), (b, a))] = 1      # -1 = 1 mod 2
print('I3 : q(T), grad q(T)=0, identite =', check([3, 3], I3, qI3))

W = {(0, 0, 1): 1, (0, 1, 0): 1, (1, 0, 0): 1}
qW = {((0, 0, 1), (0, 1, 0)): 1, ((0, 0, 0), (0, 1, 1)): 1,
      ((0, 0, 1), (1, 0, 0)): 1, ((0, 0, 0), (1, 0, 1)): 1,
      ((0, 1, 0), (1, 0, 0)): 1, ((0, 0, 0), (1, 1, 0)): 1}
print('W  : q(T), grad q(T)=0, identite =', check([2, 2, 2], W, qW))
